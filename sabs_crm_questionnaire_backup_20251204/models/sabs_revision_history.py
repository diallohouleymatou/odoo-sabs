# -*- coding: utf-8 -*-
from odoo import models, fields


class SabsRevisionHistory(models.Model):
    _name = 'sabs.questionnaire.revision'
    _description = 'Historique des Révisions du Questionnaire'
    _order = 'date desc'

    questionnaire_id = fields.Many2one(
        'sabs.questionnaire',
        string='Questionnaire',
        required=True,
        ondelete='cascade'
    )
    revision = fields.Char(string='Révision')
    date = fields.Date(string='Date', default=fields.Date.context_today)
    objet = fields.Char(string='Objet')
    auteur_id = fields.Many2one('res.users', string='Auteur')
