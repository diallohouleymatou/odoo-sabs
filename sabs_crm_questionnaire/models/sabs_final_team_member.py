# -*- coding: utf-8 -*-
from odoo import models, fields, api

class SabsFinalTeamMember(models.Model):
    _name = 'sabs.final.team.member'
    _description = 'Membre de l\'équipe d\'audit finale'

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
