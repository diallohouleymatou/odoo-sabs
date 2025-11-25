# -*- coding: utf-8 -*-
{
    'name': "Questionnaire d'Acceptation de Mandat SABS",
    'version': '18.0.1.0.0',
    'summary': "Ajoute un questionnaire d'acceptation de mandat au module CRM.",
    'category': 'Sales/CRM',
    'author': 'SABS',
    'website': 'https://www.sabs.com',
    'depends': ['crm', 'mail', 'base_setup'],
    'data': [
        'security/ir.model.access.csv',
        'data/sabs_questionnaire_sequence.xml',
        'report/questionnaire_report_template.xml',
        'report/questionnaire_report.xml',
        'views/sabs_questionnaire_view.xml',
        'views/crm_lead_button.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
    'auto_install': False,
}
