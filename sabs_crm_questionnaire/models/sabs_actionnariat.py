# -*- coding: utf-8 -*-
from odoo import models, fields


class SabsActionnariat(models.Model):
    _name = 'sabs.actionnariat'
    _description = "Lignes d'Actionnariat du Questionnaire"

    questionnaire_id = fields.Many2one(
        'sabs.questionnaire',
        string='Questionnaire',
        required=True,
        ondelete='cascade'
    )
    name = fields.Char(
        string="Identité des détenteurs du capital",
        required=True
    )
    montant_fcfa = fields.Float(string="Montant en FCFA")
    pourcentage_detention = fields.Float(string="% de détention")
