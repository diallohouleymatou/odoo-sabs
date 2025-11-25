from odoo import models, fields, api, _
from odoo.exceptions import UserError

class SabsQuestionnaire(models.Model):
    _name = 'sabs.questionnaire'
    _description = "Questionnaire d'Acceptation de Mandat"

    # Champs de base
    name = fields.Char(string='Référence Questionnaire', required=True, copy=False, readonly=True, default=lambda self: _('Nouveau'))
    lead_id = fields.Many2one('crm.lead', string='Opportunité CRM', required=True, ondelete='restrict')
    partner_id = fields.Many2one(related='lead_id.partner_id', string='Client', readonly=True)
    date_creation = fields.Date(string='Date de Rédaction', default=fields.Date.context_today, readonly=True)
    redacteur_id = fields.Many2one('res.users', string='Rédacteur', default=lambda self: self.env.user)

    # Champs de traçabilité (ajoutés pour la complétude)
    verification_name = fields.Char(string='Vérification (Nom)')
    approbation_name = fields.Char(string='Approbation (Nom)')
    revision_ids = fields.One2many('sabs.revision.history', 'questionnaire_id', string='Historique des Révisions')

    # --- ATTENTION: Ces champs sont maintenus dans le modèle mais ne sont plus affichés dans la vue XML ---
    check_connaissance_entreprise = fields.Boolean(string='Connaissance de l’entreprise')
    check_consultation_bases = fields.Boolean(string='Consultation des bases de données')
    check_respect_independance = fields.Boolean(string='Respect de l’indépendance')
    check_absence_conflits = fields.Boolean(string='Absence de conflits d’intérêt')
    check_nature_mission = fields.Boolean(string='Nature de la mission clairement définie')
    check_montant_honoraires = fields.Boolean(string='Montant des honoraires prévu')
    check_intervention_confreres = fields.Boolean(string='Intervention de confrères')
    check_capacite_service = fields.Boolean(string='Capacité à offrir le service')
    check_echanges_tiers = fields.Boolean(string='Échanges avec le CAC précédent')
    check_renseignements_personnel = fields.Boolean(string='Renseignements obtenus auprès du personnel')
    # ------------------------------------------------------------------------------------------------------

    # --- 1. Informations relatives à l'entité ---
    entity_address = fields.Text(string='Adresse')
    legal_form = fields.Char(string='Forme juridique')
    activity_sector = fields.Char(string='Secteur d'activité')
    direction_structure = fields.Text(string='Structure de direction, d'administration et de surveillance')
    dirigeants_list = fields.Text(string='Dirigeants (lister nominativement)')
    has_international_ops = fields.Selection([('oui', 'Oui'), ('non', 'Non')], string="L'entité a-t-elle des opérations internationales ?")
    is_listed = fields.Selection([('oui', 'Oui'), ('non', 'Non')], string='Société cotée')
    cotation_market = fields.Char(string='Marché de cotation', invisible='is_listed != "oui"')
    is_group_member = fields.Selection([('oui', 'Oui'), ('non', 'Non')], string='Appartenance à un groupe')
    group_name = fields.Char(string='Nom du groupe', invisible='is_group_member != "oui"')
    is_parent_company = fields.Selection([('oui', 'Oui'), ('non', 'Non')], string="L'entité est-elle la société-mère du groupe ?")
    actionnariat_ids = fields.One2many('sabs.actionnariat', 'questionnaire_id', string='Actionnariat')

    # --- 4. Données Financières ---
    bilan_2023 = fields.Float(string='Total Bilan 2023')
    ca_2023 = fields.Float(string='Chiffre d'affaires 2023')
    resultat_2023 = fields.Float(string='Résultat 2023')
    company_currency_id = fields.Many2one('res.currency', related='lead_id.company_id.currency_id', readonly=True)

    # --- 5. Infos CAC ---
    has_statutory_auditor = fields.Selection([('oui', 'Oui'), ('non', 'Non')], string="L'entité a-t-elle un commissaire aux comptes ?")
    is_first_mandate = fields.Selection([('oui', 'Oui'), ('non', 'Non')], string="S'agit-il d'un premier mandat ?")
    cac_previous_name = fields.Char(string='Nom du CAC précédent')
    has_coca = fields.Selection([('oui', 'Oui'), ('non', 'Non')], string='La société est-elle dotée de plusieurs commissaires aux comptes ?')
    coca_name = fields.Char(string='Nom du co-commissaire aux comptes')

    # --- 6. Background Checks ---
    check_dirigeants = fields.Boolean(string='Recherche dirigeants sociaux')
    check_key_officers = fields.Boolean(string='Recherche principales fonctions de direction')
    check_actionnaires_gt_20 = fields.Boolean(string='Recherche actionnaires > 20%')
    background_check_moteur = fields.Char(string='Moteur de recherche utilisé')
    background_check_date = fields.Date(string='Date de la recherche')
    background_check_keywords = fields.Char(string='Mots-clés utilisés')
    background_check_summary = fields.Text(string='Résumé du résultat des recherches')
    background_check_issues = fields.Text(string='Décrire les sujets éventuellement identifiés et leur traitement')

    # --- Risques (Sélections Oui/Non/N/A ou Faible/Normal/Élevé) ---
    risk_integrity = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string='Intégrité et réputation')
    risk_illegal_acts = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string='Implication dans des actes illégaux')
    risk_governance_attitude = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string="Attitude en matière de gouvernance")
    risk_control_env = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string="Environnement de contrôle")
    risk_identify_risks = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string="Qualité des moyens pour identifier les risques")
    risk_internal_control_quality = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string="Qualité des procédures de contrôle interne")
    risk_si_quality = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string="Qualité du système d’information")
    risk_fraud = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string="Possibilité de survenance de fraudes")
    risk_complexity = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string="Complexité des sujets comptables")
    risk_pressure_results = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string="Incitation à l’atteinte de résultats (pression)")
    risk_unusual_policies = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string="Politiques comptables inhabituelles")
    risk_competence = fields.Selection([('faible', 'Faible'), ('normal', 'Normal'), ('moyen_sup', 'Moyen Sup'), ('eleve', 'Élevé')], string="Comp