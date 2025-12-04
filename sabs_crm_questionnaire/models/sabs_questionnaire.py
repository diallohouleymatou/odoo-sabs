# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class SabsQuestionnaire(models.Model):
    _name = 'sabs.questionnaire'
    _description = "Questionnaire d'Acceptation de Mandat"
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # ========== Champs de base ==========
    name = fields.Char(
        string='Référence Questionnaire',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('Nouveau')
    )
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('in_review', 'En Révision'),
        ('validated', 'Validé'),
        ('refused', 'Refusé'),
    ], string='Statut', default='draft', tracking=True)
    lead_id = fields.Many2one(
        'crm.lead',
        string='Opportunité CRM',
        required=True,
        ondelete='restrict'
    )
    partner_id = fields.Many2one(
        related='lead_id.partner_id',
        string='Client',
        readonly=True,
        store=True
    )
    date_creation = fields.Date(
        string='Date de Rédaction',
        default=fields.Date.context_today,
        readonly=True
    )
    redacteur_id = fields.Many2one(
        'res.users',
        string='Rédacteur',
        default=lambda self: self.env.user
    )
    redacteur_function = fields.Char(
        string='Fonction Rédacteur'
    )
    redacteur_date = fields.Datetime(
        string='Date Rédacteur',
        default=fields.Datetime.now,
        readonly=True
    )
    redacteur_visa = fields.Char(
        string='Visa Rédacteur'
    )
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Devise',
        related='lead_id.company_currency',
        readonly=True
    )

    # ========== 0. Traçabilité & Révisions (Champs étendus) ==========
    verification_user_id = fields.Many2one(
        'res.users',
        string='Vérificateur'
    )
    verification_function = fields.Char(
        string='Fonction Vérificateur'
    )
    verification_date = fields.Datetime(
        string='Date Vérification'
    )
    verification_visa = fields.Char(
        string='Visa Vérificateur'
    )

    approbation_user_id = fields.Many2one(
        'res.users',
        string='Approbateur'
    )
    approbation_function = fields.Char(
        string='Fonction Approbateur'
    )
    approbation_date = fields.Datetime(
        string='Date Approbation'
    )
    approbation_visa = fields.Char(
        string='Visa Approbateur'
    )
    revision_ids = fields.One2many(
        'sabs.questionnaire.revision',
        'questionnaire_id',
        string='Historique des Révisions'
    )

    # ========== 1. Informations relatives à l'entité ==========
    entity_address = fields.Text(string='Adresse')
    legal_form = fields.Char(string='Forme juridique')
    activity_sector = fields.Char(string="Secteur d'activité")
    direction_structure = fields.Text(
        string="Structure de direction, d'administration et de surveillance"
    )
    dirigeants_list = fields.Text(
        string='Dirigeants (lister nominativement)'
    )
    has_international_ops = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="L'entité a-t-elle des opérations internationales ?"
    )
    is_listed = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='Société cotée'
    )
    cotation_market = fields.Char(string='Marché de cotation')
    is_group_member = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='Appartenance à un groupe'
    )
    group_name = fields.Char(string='Nom du groupe')
    is_parent_company = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="L'entité est-elle la société-mère du groupe ?"
    )
    group_components_org_chart = fields.Text(
        string='Composants du groupe ou Organigramme'
    )
    group_audit_info = fields.Text(
        string='Informations sur l\'auditeur des composants'
    )
    has_group_audit_access = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non'), ('n_a', 'N/A Non')],
        string="Accès à toute l'information nécessaire à l'audit du groupe (ISA 600) ?"
    )
    is_subsidiary = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="L'entité est-elle une filiale ?"
    )
    group_auditor_name = fields.Char(
        string='Nom de l\'auditeur du groupe'
    )
    actionnariat_ids = fields.One2many(
        'sabs.actionnariat',
        'questionnaire_id',
        string='Actionnariat'
    )

    # ========== 4. Données Financières ==========
    financial_data_ids = fields.One2many(
        'sabs.questionnaire.financial.data',
        'questionnaire_id',
        string='Données Financières'
    )


    # ========== 2. Informations relatives au commissariat aux comptes ==========
    has_statutory_auditor = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="L'entité a-t-elle un commissaire aux comptes ?"
    )
    cac_name = fields.Char(
        string='Nom du commissaire aux comptes en fonction',
        help="Saisir le nom ou indiquer: L'entité n'avait pas de commissaire de compte. Il s'agit d'un premier mandat"
    )
    has_coca = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='La société est-elle dotée de plusieurs commissaires aux comptes ?'
    )
    coca_legal_obligation = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='En application d\'une obligation légale ?'
    )
    coca_voluntary = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='Sur une base volontaire ?'
    )
    coca_name = fields.Char(
        string='Nom du co-commissaire aux comptes en fonction',
        help="Indiquer 'Non applicable' si pas de co-commissaire"
    )

    # ========== 3. Recherche d'informations sur les dirigeants et actionnaires ==========
    check_dirigeants = fields.Boolean(
        string='Les personnes physiques ayant la qualité de dirigeants sociaux ?'
    )
    check_key_officers = fields.Boolean(
        string='Les personnes physiques occupant les principales fonctions de direction ?'
    )
    check_actionnaires_gt_20 = fields.Boolean(
        string='Les actionnaires détenant plus de 20 % du capital ?'
    )
    background_check_moteur = fields.Char(string='Moteur de recherche utilisé')
    background_check_date = fields.Date(string='Date de la recherche')
    background_check_keywords = fields.Text(string='Mots-clés utilisés')
    background_check_summary = fields.Text(
        string='Résumé du résultat des recherches (Joindre un résumé)'
    )
    background_check_issues = fields.Text(
        string='Décrire les sujets éventuellement identifiés et leur traitement'
    )

    # ========== 4. Facteurs de risques généraux ==========
    # Intégrité & Gouvernance
    risk_integrity = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="a. L'intégrité et la réputation des principaux actionnaires, des dirigeants, des parties liées ainsi que des personnes constituant le gouvernement d'entreprise ?"
    )
    risk_illegal_acts = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="b. L'implication des principaux actionnaires, des dirigeants et des personnes constituant le gouvernement d'entreprise dans des actes illégaux ou des activités criminelles ?"
    )
    risk_governance_attitude = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="c. L'attitude des principaux actionnaires, des dirigeants et des personnes constituant le gouvernement d'entreprise en matière de gouvernance ?"
    )

    # Environnement de Contrôle
    risk_control_env = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="d. L'environnement de contrôle (comportement des membres des organes de direction, d'administration et de surveillance, leur degré de sensibilité et leurs actions en matière de contrôle interne) ?"
    )
    risk_identify_risks = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="e. La qualité des moyens mis en place pour identifier les risques liés à l'activité de l'entité et leur incidence sur les comptes ?"
    )
    risk_internal_control_quality = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string='f. La qualité des procédures de contrôle interne ?'
    )
    risk_si_quality = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="g. La qualité du système d'information relatif à l'élaboration de l'information financière ?"
    )

    # Opérationnel & Financier
    risk_fraud = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string='h. La possibilité de survenance de fraudes ?'
    )
    risk_complexity = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="i. La complexité des sujets comptables et de l'information financière publiée ?"
    )
    risk_pressure_results = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string='j. L\'incitation des dirigeants à l\'atteinte de résultats (« pression sur les résultats ») ?'
    )
    risk_unusual_policies = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string='k. Des politiques comptables inhabituelles, agressives ou controversées ?'
    )
    risk_competence = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string='l. La compétence de la direction et du personnel en matière comptable et financière ?'
    )

    # Légal & Continuité
    risk_tax_issues = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string='m. Des sujets fiscaux ?'
    )
    risk_non_compliance = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string='n. Le non-respect des textes légaux ou réglementaires ?'
    )
    risk_compliance_investigations = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string='o. Des enquêtes sur le respect de la règlementation ?'
    )
    risk_related_parties = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="p. Les parties liées résultant de l'existence de transactions significatives avec celles-ci ?"
    )
    risk_going_concern = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="q. La continuité d'exploitation ?"
    )
    risk_sector_economic = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="La situation économique du secteur d'activité est-elle un facteur de risque ?"
    )
    risk_going_concern_elements = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Avons-nous identifié des éléments indiquant que la continuité de l'exploitation de l'entité risque d'être compromise dans un avenir prévisible ?"
    )
    risk_market_authority = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="r. Les relations de l'entité avec l'autorité de marché/les autorités de tutelle (par exemple : relations difficiles, existence de sanctions prononcées à l'encontre de l'entité et/ou de ses dirigeants) ?"
    )
    risk_shareholder_conflicts = fields.Selection(
        [('pas_de_risque', 'Pas de risque particulier'), 
         ('un_peu_sup', 'Risque un peu supérieur à la moyenne'),
         ('assez_sup', 'Risque assez supérieur à la moyenne'), 
         ('eleve', 'Risque élevé')],
        string="s. L'existence de conflits entre les actionnaires et/ou les dirigeants ?"
    )

    # ========== Commissariat aux comptes (suite section risques) ==========
    cac_previous_non_renewal_reason = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Non-renouvellement motivé ?",
        help="Le commissaire aux comptes précédent nous a-t-il informés, que le non-renouvellement de son mandat était motivé par une volonté de l'entité de contourner les obligations légales de nature à faire obstacle à l'acceptation du mandat ?"
    )
    cac_previous_non_renewal_reason_observation = fields.Text(string="Observation (Non-renouvellement)")

    cac_previous_reports_reserves = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Réserves/Refus précédents ?",
        help="Les rapports sur les comptes annuels et consolidés (le cas échéant) des trois derniers exercices présentent-ils des réserves ou refus de certifier ?"
    )
    cac_previous_reports_reserves_observation = fields.Text(string="Observation (Réserves/Refus)")

    cac_pressure_fees = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Pression sur honoraires ?",
        help="Les dirigeants mettent-ils sur le commissaire aux comptes une pression excessive sur les honoraires ?"
    )
    cac_pressure_fees_observation = fields.Text(string="Observation (Pression Honoraires)")

    cac_pressure_deadlines = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Pression sur délais ?",
        help="Les dirigeants mettent-ils sur le commissaire aux comptes une pression excessive en termes de délais pour la délivrance des rapports ?"
    )
    cac_pressure_deadlines_observation = fields.Text(string="Observation (Pression Délais)")

    cac_co_commissariat = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Co-commissariat ?",
        help="Sommes-nous en co-commissariat aux comptes ?"
    )
    cac_co_commissariat_observation = fields.Text(string="Observation (Co-commissariat)")

    cac_other_refusals = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Refus d'autres cabinets ?",
        help="Avons-nous connaissance du refus d'autres cabinets de rendre des services professionnels à l'entité ?"
    )
    cac_other_refusals_observation = fields.Text(string="Observation (Refus autres cabinets)")

    cac_frequent_changes = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Changements fréquents de conseils ?",
        help="Au cours des 5 dernières années, l'entité a-t-elle fréquemment changé ses conseils ?"
    )
    cac_frequent_changes_observation = fields.Text(string="Observation (Changements fréquents)")

    cac_observations = fields.Text(
        string="Autres Observations Générales"
    )

    # ========== 5. LBC/FT ==========
    lbc_ft_risk_general = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Nos recherches d'informations ont-elles mis en exergue des risques concernant le blanchiment et le financement du terrorisme ?"
    )
    lbc_ft_beneficiaire_identification = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non'), ('non_applicable', 'Non applicable')],
        string="En cas de réponse positive à la question précédente, procéder à l'identification de l'entité et du (des) bénéficiaire(s) effectif(s) et répondre aux questions sur l'identification de l'entité et du (des) bénéficiaire(s) effectif(s)."
    )

    # ========== Identification de l'entité ==========
    identification_date_entretien = fields.Date(
        string="Date d'entretien avec le représentant de l'entité"
    )
    identification_representant_name = fields.Char(
        string="Nom du représentant de l'entité"
    )
    identification_documents_obtained = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Avons-nous obtenu la communication de tout acte ou extrait de registre officiel datant de moins de 3 mois constatant la dénomination, la forme juridique, l'adresse du siège social et l'identité des associés et dirigeants sociaux ?"
    )
    identification_documents_comment = fields.Text(
        string="Commentaire"
    )
    identification_commercial_docs = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Pour les sociétés commerciales : statuts, RCCM et NINEA."
    )
    identification_commercial_docs_comment = fields.Text(
        string="Commentaire"
    )
    identification_id_dirigeants = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Avons-nous obtenu la communication d'un document d'identité officiel (avec photographie) en cours de validité permettant d'identifier les dirigeantes sociales personnes physiques listées dans la partie 1. du présent questionnaire (carte nationale d'identité ou passeport) ?"
    )
    identification_id_dirigeants_comment = fields.Text(
        string="Commentaire"
    )
    identification_vigilance_complementaire = fields.Text(
        string="Si nous n'avons pas pu rencontrer le représentant de l'entité, quelles mesures de vigilance complémentaires avons-nous mises en œuvre ?"
    )
    identification_entite_ok = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Estimons-nous que nous avons pu identifier l'entité ?"
    )
    identification_conclusion = fields.Text(
        string="Si nous estimons que nous n'avons pas pu identifier l'entité à l'issue des travaux effectués à cet effet, nous ne pouvons pas accepter le mandat"
    )

    # ========== Appréciation du risque de blanchiment ==========
    appreciation_risque_activite = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'), ('eleve', 'Elevé')],
        string="Quelle est notre appréciation du risque de blanchiment et/ou de financement du terrorisme par rapport à l'activité de l'entité ?"
    )
    appreciation_risque_sectoriel = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'), ('eleve', 'Elevé')],
        string="Quelle est notre appréciation du risque de blanchiment et/ou de financement du terrorisme par rapport au risque sectoriel de fraude fiscale ?"
    )
    appreciation_risque_localisation = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'), ('eleve', 'Elevé')],
        string="Quelle est notre appréciation du risque de blanchiment et/ou de financement du terrorisme par rapport à la localisation de l'activité exercée par l'entité ?"
    )
    appreciation_risque_actionnariat = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'), ('eleve', 'Elevé')],
        string="Quelle est notre appréciation du risque de blanchiment et/ou de financement du terrorisme par rapport à la composition de l'actionnariat (incluant par exemple des trusts), à l'absence de contacts directs avec l'entité, à l'absence de contacts directs avec les dirigeants, à l'incertitude éventuelle sur les bénéficiaires effectifs ?"
    )
    appreciation_risque_implication = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'), ('eleve', 'Elevé')],
        string="Quelle est notre appréciation du risque de blanchiment et/ou de financement du terrorisme par rapport à l'implication des principaux actionnaires, des dirigeants et des personnes constituant le gouvernement d'entreprise dans des opérations de blanchiment des capitaux ou de financement du terrorisme ?"
    )

    # ========== 6. Honoraires ==========
    # Comptes annuels
    budget_annual_hours = fields.Char(string='En heures')
    budget_annual_kfcfa = fields.Char(string='En KFCFA')
    
    # Comptes consolidés
    budget_consolidated_hours = fields.Char(string='En heures')
    budget_consolidated_kfcfa = fields.Char(string='En KFCFA')
    
    # Autres
    budget_autres_hours = fields.Char(string='En heures')
    budget_autres_kfcfa = fields.Char(string='En KFCFA')
    
    # Total (calculé automatiquement)
    budget_total_hours = fields.Char(
        string='En heures',
        compute='_compute_budget_total',
        store=True
    )
    budget_total_kfcfa = fields.Char(
        string='En KFCFA',
        compute='_compute_budget_total',
        store=True
    )

    @api.depends('budget_annual_hours', 'budget_consolidated_hours', 'budget_autres_hours',
                 'budget_annual_kfcfa', 'budget_consolidated_kfcfa', 'budget_autres_kfcfa')
    def _compute_budget_total(self):
        for record in self:
            # Calcul pour les heures
            total_hours = 0
            for value in [record.budget_annual_hours, record.budget_consolidated_hours, record.budget_autres_hours]:
                if value and value.replace('.', '').replace(',', '').isdigit():
                    # Convertir en nombre (gérer les virgules et points)
                    total_hours += float(value.replace(',', '.'))
            record.budget_total_hours = str(int(total_hours)) if total_hours else '0'
            
            # Calcul pour les KFCFA
            total_kfcfa = 0
            for value in [record.budget_annual_kfcfa, record.budget_consolidated_kfcfa, record.budget_autres_kfcfa]:
                if value and value.replace('.', '').replace(',', '').replace(' ', '').isdigit():
                    # Convertir en nombre (gérer les virgules, points et espaces)
                    total_kfcfa += float(value.replace(',', '.').replace(' ', ''))
            record.budget_total_kfcfa = str(int(total_kfcfa)) if total_kfcfa else '0'

    # Montant total des honoraires du commissaire aux comptes précédent
    previous_auditor_fees_annual = fields.Char(
        string='Comptes annuels'
    )
    previous_auditor_fees_consolidated = fields.Char(
        string='Comptes consolidés'
    )

    # Questions sur les honoraires et dépendance
    fees_tender = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non'), ('non_applicable', 'Non applicable')],
        string="Le mandat du commissaire aux comptes fait-il l'objet d'un appel d'offres ?"
    )
    fees_tender_observation = fields.Text(
        string="Observation"
    )
    fees_gt_10_percent = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non'), ('non_applicable', 'Non applicable')],
        string="Les honoraires envisagés représentent-ils plus de 10 % du total du chiffre d'affaires du cabinet ?"
    )
    fees_gt_10_percent_observation = fields.Text(
        string="Observation"
    )
    fees_gt_25_percent = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non'), ('non_applicable', 'Non applicable')],
        string="Les honoraires envisagés représentent-ils plus de 25 % du total du chiffre d'affaires du signataire ?"
    )
    fees_gt_25_percent_observation = fields.Text(
        string="Observation"
    )

    # Barème indicatif (champs informatifs uniquement)
    billing_scale_info = fields.Text(
        string="Barème indicatif",
        default="""Montant total du bilan et des produits d'exploitation et des produits financiers, hors taxes - Nombre normal d'heures de travail:
        
• Jusqu'à 200 066 885 FCFA → 20 à 35 heures
• De 200 066 885 à 498 527 360 FCFA → 30 à 50 heures
• De 498 527 360 à 819 946 250 FCFA → 40 à 60 heures
• De 819 946 250 à 2 000 668 850 FCFA → 50 à 80 heures
• De 2 000 668 850 à 4 999 704 254 FCFA → 70 à 120 heures
• De 4 999 704 254 à 10 000 064 465 FCFA → 100 à 200 heures
• De 10 000 064 465 à 30 000 193 395 FCFA → 180 à 360 heures
• De 30 000 193 393 à 80 026 754 000 FCFA → 300 à 700 heures""",
        readonly=True
    )

    # ========== 7. Équipe d'audit & Compétence ==========
    associe_signataire = fields.Char(
        string='Associé signataire'
    )
    associe_eqcr = fields.Char(
        string='Associé, EQCR'
    )
    senior_manager = fields.Char(
        string='Sénior Manager / Manager'
    )
    
    # Autres membres de l'équipe
    team_member_ids = fields.One2many(
        'sabs.team.member',
        'questionnaire_id',
        string='Autres membres de l\'équipe'
    )
    
    competence_ok = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='Possédons-nous la compétence requise pour effectuer la mission ?'
    )
    competence_observation = fields.Text(
        string='Observations'
    )

    # ========== 12. Équipe d'audit finale ==========
    final_associe_signataire = fields.Char(
        string='Associé signataire'
    )
    final_associe_eqcr = fields.Char(
        string='Associé, EQCR'
    )
    final_senior_manager = fields.Char(
        string='Sénior Manager / Manager'
    )
    
    # Autres membres de l'équipe finale
    final_team_member_ids = fields.One2many(
        'sabs.final.team.member',
        'questionnaire_id',
        string='Autres membres de l\'équipe finale'
    )

    # ========== 13. Indépendance, conflits d'intérêt, impartialité ==========
    indep_has_breach = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Avons-nous identifié des éléments susceptibles de porter atteinte à l'indépendance de l'équipe d'audit ou du cabinet ?"
    )
    indep_has_breach_observation = fields.Text(
        string="Observation"
    )
    indep_auto_revision = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Avons-nous identifié des éléments susceptibles de créer des situations d'auto-révision ?"
    )
    indep_auto_revision_analysis = fields.Text(
        string="Joindre l'analyse qui a été effectuée des situations d'auto-révision."
    )
    indep_family_links = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='a. Des liens familiaux'
    )
    indep_family_links_observation = fields.Text(
        string="Observation"
    )
    indep_personal_links = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="b. D'autres liens personnels"
    )
    indep_personal_links_observation = fields.Text(
        string="Observation"
    )
    indep_financial_links = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='c. Des liens financiers'
    )
    indep_financial_links_observation = fields.Text(
        string="Observation"
    )
    indep_links_obstacle = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Susceptibles de faire obstacle à l'acceptation du mandat ?"
    )
    indep_links_obstacle_observation = fields.Text(
        string="Observation"
    )
    indep_incompatibility = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Avons-nous identifié des éléments susceptibles de créer une situation d'incompatibilité ?"
    )
    indep_incompatibility_observation = fields.Text(
        string="Observation"
    )
    indep_financial_dependence = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Dépendance financière du cabinet ou du signataire"
    )
    indep_financial_dependence_observation = fields.Text(
        string="Observation"
    )

    # ========== Décision Finale & Signature ==========
    decision_finale = fields.Selection([
        ('accepted', 'Acceptation du mandat'),
        ('refused', 'Refus'),
    ], string='Décision Finale', tracking=True)

    vigilance_level = fields.Selection([
        ('standard', 'Sans vigilance renforcée LBC/FT'),
        ('enhanced', 'Avec vigilance renforcée LBC/FT'),
    ], string='Niveau de Vigilance')

    signature_image = fields.Binary(
        string="Signature de l'Associé signataire",
        help="Signature électronique de l'associé signataire."
    )

    # ========== Wizard / Multi-Steps Management ==========
    current_step = fields.Selection([
        ('step_1', 'I. Identification Légale'),
        ('step_2', 'II. Gouvernance & Structure'),
        ('step_3', 'III. Documents & Conformité'),
        ('step_4', 'IV. Conditions Opérationnelles'),
        ('step_final', 'Décision Finale'),
    ], string='Étape Courante', default='step_1', tracking=False)

    def action_next_step(self):
        """Passe à l'étape suivante du formulaire"""
        steps = ['step_1', 'step_2', 'step_3', 'step_4', 'step_final']
        for i, step in enumerate(steps):
            if self.current_step == step and i < len(steps) - 1:
                self.current_step = steps[i + 1]
                return

    def action_previous_step(self):
        """Retourne à l'étape précédente du formulaire"""
        steps = ['step_1', 'step_2', 'step_3', 'step_4', 'step_final']
        for i, step in enumerate(steps):
            if self.current_step == step and i > 0:
                self.current_step = steps[i - 1]
                return

    # ========== Méthodes ==========
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('Nouveau')) == _('Nouveau'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sabs.questionnaire'
                ) or _('Nouveau')
        return super().create(vals_list)

    def action_validate_questionnaire(self):
        """Valide le questionnaire et met à jour le statut en fonction de la décision finale"""
        self.ensure_one()

        # Validation des champs obligatoires pour la décision finale
        if not self.decision_finale:
            raise UserError(_(
                "Vous devez sélectionner une décision finale avant de valider."
            ))

        if not self.vigilance_level:
            raise UserError(_(
                "Vous devez sélectionner un niveau de vigilance avant de valider."
            ))

        if not self.signature_image:
            raise UserError(_(
                "La signature de l'Associé signataire est obligatoire "
                "pour valider la décision."
            ))

        if self.decision_finale == 'refused':
            self.write({'state': 'refused'})
        elif self.decision_finale == 'accepted':
            self.write({'state': 'validated'})

        return True


class SabsQuestionnaireFinancialData(models.Model):
    _name = 'sabs.questionnaire.financial.data'
    _description = "Données Financières du Questionnaire"

    questionnaire_id = fields.Many2one(
        'sabs.questionnaire',
        string='Questionnaire',
        required=True,
        ondelete='cascade'
    )
    report_type = fields.Char(
        string='Type de Compte',
        required=True
    )
    total_bilan = fields.Float(
        string='Total Bilan'
    )
    chiffre_affaires = fields.Float(
        string='Chiffre d\'affaires'
    )
    resultat = fields.Float(
        string='Résultat'
    )
