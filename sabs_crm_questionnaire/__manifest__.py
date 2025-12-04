{
    'name': "Questionnaire d'Acceptation de Mandat SABS",
    'version': '18.0.1.1.0',
    'summary': "Ajoute un questionnaire d'acceptation de mandat au module CRM.",
    'category': 'Sales/CRM',
    'depends': ['crm', 'mail', 'base_setup'],
    'data': [
        'security/ir.model.access.csv',
        'data/ir_sequence.xml',
        'views/sabs_questionnaire_view.xml',
        'views/crm_lead_button.xml',
        'report/questionnaire_report.xml',
        'report/questionnaire_report_template.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}