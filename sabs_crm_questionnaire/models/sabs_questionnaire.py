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
    is_first_mandate = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="S'agit-il d'un premier mandat ?"
    )
    cac_previous_name = fields.Char(string='Nom du CAC précédent')
    has_coca = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='La société est-elle dotée de plusieurs commissaires aux comptes ?'
    )
    coca_name = fields.Char(string='Nom du co-commissaire aux comptes')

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
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Intégrité et réputation des principaux actionnaires/dirigeants ?'
    )
    risk_illegal_acts = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Implication dans des actes illégaux ou activités criminelles ?'
    )
    risk_governance_attitude = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Attitude en matière de gouvernance ?'
    )

    # Environnement de Contrôle
    risk_control_env = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Environnement de contrôle ?'
    )
    risk_identify_risks = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Qualité des moyens pour identifier les risques ?'
    )
    risk_internal_control_quality = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Qualité des procédures de contrôle interne ?'
    )
    risk_si_quality = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string="Qualité du système d'information (élaboration de l'info financière) ?"
    )

    # Opérationnel & Financier
    risk_fraud = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Possibilité de survenance de fraudes ?'
    )
    risk_complexity = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string="Complexité des sujets comptables et de l'information financière publiée ?"
    )
    risk_pressure_results = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string="Incitation des dirigeants à l'atteinte de résultats (pression) ?"
    )
    risk_unusual_policies = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Politiques comptables inhabituelles, agressives ou controversées ?'
    )
    risk_competence = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Compétence de la direction et du personnel en matière comptable et financière ?'
    )

    # Légal & Continuité
    risk_tax_issues = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Des sujets fiscaux ?'
    )
    risk_non_compliance = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Le non-respect des textes légaux ou réglementaires ?'
    )
    risk_related_parties = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string='Les parties liées résultant de l\'existence de transactions significatives ?'
    )
    risk_going_concern = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string="La continuité d'exploitation ?"
    )
    risk_sector_economic = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'),
         ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')],
        string="La situation économique du secteur d'activité est-elle un facteur de risque ?"
    )
    observation_going_concern = fields.Text(
        string="Observations continuité d'exploitation"
    )

    # ========== 5. LBC/FT ==========
    lbc_ft_risk_general = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='Nos recherches ont-elles mis en exergue des risques LBC/FT ?'
    )
    lbc_ft_date_entretien = fields.Date(string="Date d'entretien avec le représentant")
    lbc_ft_representant_name = fields.Char(string="Nom du représentant de l'entité")
    lbc_ft_documents_ok = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='Documents légaux (moins de 3 mois) obtenus ?'
    )
    lbc_ft_appreciation_activite = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'), ('eleve', 'Élevé')],
        string="Appréciation du risque LBC/FT (Activité)"
    )
    lbc_ft_appreciation_sectoriel = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'), ('eleve', 'Élevé')],
        string='... par rapport au risque sectoriel de fraude fiscale ?'
    )
    lbc_ft_appreciation_localisation = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'), ('eleve', 'Élevé')],
        string="... par rapport à la localisation de l'activité ?"
    )
    lbc_ft_appreciation_actionnariat = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'), ('eleve', 'Élevé')],
        string="... par rapport à la composition de l'actionnariat ?"
    )
    lbc_ft_appreciation_implication = fields.Selection(
        [('faible', 'Faible'), ('normal', 'Normal'), ('eleve', 'Élevé')],
        string="... par rapport à l'implication des principaux actionnaires/dirigeants ?"
    )

    # ========== 6. Honoraires ==========
    budget_annual_hours = fields.Integer(string='Budget Annuel (Heures)')
    budget_annual_fcfa = fields.Float(string='Budget Annuel (FCFA)')
    is_fee_tender = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Mandat fait-il l'objet d'un appel d'offres ?"
    )
    is_fee_gt_10_percent_cabinet = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='Honoraires > 10 % CA cabinet ?'
    )
    is_fee_gt_25_percent_signataire = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='Honoraires > 25 % CA signataire ?'
    )
    fee_safeguards_description = fields.Text(
        string='Mesures de sauvegarde envisagées (si risque de dépendance)'
    )

    # ========== 7. Équipe d'audit & Compétence ==========
    associe_signataire_id = fields.Many2one(
        'res.users',
        string='Associé signataire'
    )
    senior_manager_id = fields.Many2one(
        'res.users',
        string='Sénior Manager / Manager'
    )
    competence_ok = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='Possédons-nous la compétence requise pour effectuer la mission ?'
    )

    # ========== 13. Indépendance, conflits d'intérêt, impartialité ==========
    indep_has_breach = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Éléments portant atteinte à l'indépendance ?"
    )
    indep_auto_revision = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Éléments créant une situation d'auto-révision ?"
    )
    indep_family_links = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='Liens familiaux ?'
    )
    indep_financial_links = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string='Liens financiers ?'
    )
    indep_incompatibility = fields.Selection(
        [('oui', 'Oui'), ('non', 'Non')],
        string="Éléments susceptibles de créer une situation d'incompatibilité ?"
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

        if not self.signature_image:
            raise UserError(_(
                "La signature de l'Associé signataire est obligatoire "
                "pour valider la décision."
            ))

        if not self.decision_finale:
            raise UserError(_(
                "Vous devez sélectionner une décision finale avant de valider."
            ))

        if not self.vigilance_level:
            raise UserError(_(
                "Vous devez sélectionner un niveau de vigilance avant de valider."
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
