# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class CrmLead(models.Model):
    _inherit = 'crm.lead'

    questionnaire_ids = fields.One2many(
        'sabs.questionnaire',
        'lead_id',
        string="Questionnaires d'Acceptation"
    )
    questionnaire_count = fields.Integer(
        compute='_compute_questionnaire_count',
        string='Nombre de Questionnaires'
    )

    @api.depends('questionnaire_ids')
    def _compute_questionnaire_count(self):
        for lead in self:
            lead.questionnaire_count = len(lead.questionnaire_ids)

    def action_open_questionnaire(self):
        """Ouvre ou crée un questionnaire d'acceptation pour cette opportunité"""
        self.ensure_one()

        # Chercher le questionnaire en cours (brouillon ou en revue)
        questionnaire = self.env['sabs.questionnaire'].search([
            ('lead_id', '=', self.id),
            ('state', 'in', ['draft', 'in_review'])
        ], limit=1)

        # Si aucun questionnaire n'existe en brouillon/revue, en créer un nouveau
        if not questionnaire:
            questionnaire = self.env['sabs.questionnaire'].create({
                'lead_id': self.id,
            })

        return {
            'name': _("Questionnaire d'Acceptation de Mandat"),
            'type': 'ir.actions.act_window',
            'res_model': 'sabs.questionnaire',
            'view_mode': 'form',
            'res_id': questionnaire.id,
            'target': 'current',
        }
