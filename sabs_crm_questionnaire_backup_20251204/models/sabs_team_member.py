# -*- coding: utf-8 -*-
from odoo import models, fields, api

class SabsTeamMember(models.Model):
    _name = 'sabs.team.member'
    _description = 'Membre de l\'équipe d\'audit'

    questionnaire_id = fields.Many2one(
        'sabs.questionnaire',
        string='Questionnaire',
        required=True,
        ondelete='cascade'
    )
    function = fields.Char(
        string='Fonction',
        required=True
    )
    name = fields.Char(
        string='Nom',
        required=True
    )
