# Informations du Module - Questionnaire d'Acceptation de Mandat SABS

## Métadonnées du module

| Propriété | Valeur |
|-----------|--------|
| **Nom du module** | sabs_crm_questionnaire |
| **Nom complet** | Questionnaire d'Acceptation de Mandat SABS |
| **Version** | 18.0.1.0.0 |
| **Version Odoo** | 18.0 |
| **Catégorie** | Sales/CRM |
| **Licence** | LGPL-3 |
| **Auteur** | SABS |

## Dépendances

- `crm` : Module CRM Odoo
- `mail` : Système de messagerie et suivi
- `base_setup` : Configuration de base

## Statistiques du code

### Fichiers Python
| Fichier | Lignes de code | Description |
|---------|---------------|-------------|
| `__init__.py` | 2 | Initialisation du module |
| `__manifest__.py` | 22 | Manifest du module |
| `models/__init__.py` | 5 | Initialisation des modèles |
| `models/sabs_questionnaire.py` | 408 | **Modèle principal** |
| `models/crm_lead_inherit.py` | 46 | Héritage CRM Lead |
| `models/sabs_actionnariat.py` | 20 | Modèle actionnariat |
| `models/sabs_revision_history.py` | 19 | Modèle historique |
| **TOTAL PYTHON** | **522 lignes** | |

### Fichiers XML
| Fichier | Lignes de code | Description |
|---------|---------------|-------------|
| `views/sabs_questionnaire_view.xml` | 374 | **Vue principale (15 onglets)** |
| `report/questionnaire_report_template.xml` | 278 | **Template PDF** |
| `views/crm_lead_button.xml` | 25 | Vue CRM Lead |
| `data/sabs_questionnaire_sequence.xml` | 15 | Séquence |
| `report/questionnaire_report.xml` | 14 | Définition rapport |
| **TOTAL XML** | **706 lignes** | |

### Total général
- **1228 lignes de code** (Python + XML)
- **12 fichiers** au total (7 Python + 5 XML)

## Structure du module

```
sabs_crm_questionnaire/
├── __init__.py                         # Initialisation principale
├── __manifest__.py                     # Manifest du module
├── README.md                           # Documentation utilisateur
├── INSTALLATION.md                     # Guide d'installation
├── STRUCTURE_QUESTIONNAIRE.md          # Structure détaillée du questionnaire
├── MODULE_INFO.md                      # Ce fichier
│
├── data/
│   └── sabs_questionnaire_sequence.xml # Séquence SABS-XXXX
│
├── models/
│   ├── __init__.py                     # Initialisation des modèles
│   ├── sabs_questionnaire.py           # Modèle principal (408 lignes)
│   ├── sabs_actionnariat.py            # Modèle actionnariat
│   ├── sabs_revision_history.py        # Modèle historique révisions
│   └── crm_lead_inherit.py             # Héritage CRM Lead
│
├── views/
│   ├── sabs_questionnaire_view.xml     # Vue formulaire 15 onglets
│   └── crm_lead_button.xml             # Bouton CRM
│
├── report/
│   ├── questionnaire_report.xml        # Définition rapport PDF
│   └── questionnaire_report_template.xml # Template QWeb PDF
│
└── security/
    └── ir.model.access.csv             # Droits d'accès
```

## Modèles de données

### 1. sabs.questionnaire (Principal)
- **408 lignes de code**
- **100+ champs** environ
- Héritage : `mail.thread`, `mail.activity.mixin`
- Tracking : Oui (state, decision_finale)

#### Sections principales :
1. Champs de base (name, lead_id, partner_id, date_creation, etc.)
2. Workflow (state)
3. Traçabilité (verification_name, approbation_name, revision_ids)
4. Travaux préalables (10 cases à cocher)
5. Entité & Actionnariat (15 champs)
6. Données financières (3 champs)
7. Commissariat aux comptes (5 champs)
8. Background checks (10 champs)
9. Risques - Intégrité (3 champs)
10. Risques - Contrôle (4 champs)
11. Risques - Opérationnel (5 champs)
12. Risques - Légal (6 champs)
13. LBC/FT (10 champs)
14. Honoraires (6 champs)
15. Équipe & Compétence (3 champs)
16. Indépendance (5 champs)
17. Décision finale & Signature (3 champs)

### 2. sabs.actionnariat
- **20 lignes de code**
- Relation : Many2one vers sabs.questionnaire
- Champs : name, montant_fcfa, pourcentage_detention

### 3. sabs.revision.history
- **19 lignes de code**
- Relation : Many2one vers sabs.questionnaire
- Champs : revision, date, objet, auteur_id

### 4. crm.lead (hérité)
- **46 lignes de code**
- Ajouts :
  - questionnaire_ids (One2many)
  - questionnaire_count (computed)
  - action_open_questionnaire() (méthode)

## Vues et interfaces

### Vue formulaire principale
- **374 lignes XML**
- **15 onglets (pages)**
- Widgets utilisés :
  - `statusbar` : Workflow
  - `badge` : État dans la liste
  - `radio` : Choix oui/non
  - `boolean_toggle` : Cases à cocher
  - `signature` : Signature électronique
  - `percentage` : Affichage pourcentage
  - `mail_thread`, `mail_followers`, `mail_activity` : Chatter

### Vue tree (liste)
- Champs affichés : name, lead_id, partner_id, date_creation, decision_finale, state
- Décorations visuelles selon l'état

### Bouton CRM Lead
- Smart button avec compteur
- Icône : `fa-check-square-o`

## Rapport PDF

### Template QWeb
- **278 lignes XML**
- CSS personnalisé pour fidélité visuelle
- Sections principales :
  1. En-tête avec tableau de traçabilité
  2. Informations entité
  3. Tableau actionnariat
  4. Commissariat aux comptes
  5. Données financières
  6. LBC/FT
  7. Honoraires
  8. Équipe d'audit
  9. Indépendance
  10. Décision finale (encadré rouge)
  11. Signature électronique
  12. Pied de page

### Styles CSS appliqués
- Tableaux avec bordures (#ccc)
- En-têtes gris clair (#f2f2f2)
- Sections jaune/orange (#ffebcd, #ffa500)
- Décision finale : fond rose (#ffe6e6, #ff9999)
- Boîte de signature : bordure noire, centrée

## Fonctionnalités clés

### 1. Création automatique de questionnaire
Depuis une opportunité CRM, création d'un nouveau questionnaire ou réutilisation d'un brouillon existant.

### 2. Numérotation automatique
Séquence : **SABS-0001**, **SABS-0002**, etc.

### 3. Workflow de validation
5 états : draft → in_review → to_approve → validated/refused

### 4. Signature obligatoire
Vérification avant validation : signature + décision + vigilance

### 5. Rapport PDF professionnel
Génération via QWeb avec mise en forme fidèle au document Word original

### 6. Suivi et traçabilité
- Chatter intégré
- Tracking des modifications
- Historique des révisions
- Activités de suivi

## Sécurité et droits d'accès

| Modèle | Groupe | Lecture | Écriture | Création | Suppression |
|--------|--------|---------|----------|----------|-------------|
| sabs.questionnaire | base.group_user | ✓ | ✓ | ✓ | ✗ |
| sabs.questionnaire | sales_team.group_sale_manager | ✓ | ✓ | ✓ | ✓ |
| sabs.actionnariat | base.group_user | ✓ | ✓ | ✓ | ✓ |
| sabs.revision.history | base.group_user | ✓ | ✓ | ✓ | ✓ |

## Bonnes pratiques de développement appliquées

✅ **Code structure** : Séparation claire des modèles, vues, rapports, sécurité
✅ **Conventions Odoo** : Noms de champs, structure de fichiers, héritage
✅ **Documentation** : README, INSTALLATION, STRUCTURE_QUESTIONNAIRE
✅ **Traçabilité** : Tracking, chatter, historique des révisions
✅ **Validation** : Vérification des champs obligatoires avant validation
✅ **Sécurité** : Droits d'accès configurés, validation des permissions
✅ **UX/UI** : 15 onglets logiques, widgets appropriés, workflow clair
✅ **Rapport** : Template QWeb professionnel avec CSS personnalisé

## Évolutions futures possibles

### Fonctionnalités
- [ ] Ajout d'un score de risque global automatique
- [ ] Génération d'alertes si risque élevé détecté
- [ ] Workflow d'approbation multi-niveaux
- [ ] Tableau de bord avec statistiques (mandats acceptés/refusés)
- [ ] Export Excel des questionnaires

### Technique
- [ ] Tests unitaires (pytest-odoo)
- [ ] Tests d'intégration
- [ ] Documentation API (docstrings)
- [ ] Migration vers Odoo 19+ (si nécessaire)
- [ ] Optimisation des requêtes SQL

### UX/UI
- [ ] Mode lecture amélioré
- [ ] Wizards pour guide pas à pas
- [ ] Validation progressive par onglet
- [ ] Indicateur de complétion (%)
- [ ] Templates de questionnaire pré-remplis

## Contact et support

Pour toute question, amélioration ou bug :
1. Consulter la documentation (README.md)
2. Vérifier les logs Odoo
3. Contacter l'équipe de développement SABS

---

**Module créé avec ❤️ pour SABS**
**Conforme aux standards Odoo 18.0**
