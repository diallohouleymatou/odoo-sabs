# Changelog - Questionnaire d'Acceptation de Mandat SABS

Tous les changements notables de ce module seront documentés dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/),
et ce projet adhère au [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [18.0.1.0.0] - 2024-11-24

### Ajouté - Version initiale

#### Modèles
- ✨ Modèle principal `sabs.questionnaire` avec plus de 100 champs
- ✨ Modèle `sabs.actionnariat` pour les lignes d'actionnariat
- ✨ Modèle `sabs.revision.history` pour l'historique des révisions
- ✨ Héritage du modèle `crm.lead` avec champs et méthodes personnalisés

#### Interface utilisateur
- ✨ Vue formulaire avec 15 onglets organisés logiquement :
  - 0. Traçabilité & Révisions
  - 1. Objectifs & Usage
  - 2. Travaux Préalables
  - 3. Entité & Actionnariat
  - 4. Données Financières
  - 5. Infos Commissariat aux Comptes
  - 6. Background Checks
  - 7-10. Risques (Intégrité, Contrôle, Opérationnel, Légal)
  - 11. LBC/FT
  - 12. Honoraires
  - 13. Équipe & Compétence
  - 14. Indépendance
  - 15. Décision Finale & Approbation
- ✨ Vue liste (tree) avec filtres et décorations visuelles
- ✨ Bouton intelligent sur CRM Lead avec compteur de questionnaires
- ✨ Widget de signature électronique obligatoire

#### Workflow
- ✨ 5 états de workflow : Brouillon, En Revue, À Approbation, Validé, Refusé
- ✨ Bouton de validation avec vérifications (signature, décision, vigilance)
- ✨ Tracking automatique des changements d'état

#### Rapports
- ✨ Rapport PDF professionnel via QWeb
- ✨ CSS personnalisé pour fidélité visuelle (gris, jaune/orange)
- ✨ Affichage de la signature électronique dans le PDF
- ✨ Tableaux structurés (actionnariat, données financières)
- ✨ Section décision finale mise en évidence (fond rose/rouge)

#### Fonctionnalités métier
- ✨ Évaluation des risques sur 4 dimensions (20 critères)
- ✨ Analyse LBC/FT avec 5 critères d'appréciation
- ✨ Gestion de l'actionnariat avec montants et pourcentages
- ✨ Analyse de dépendance économique (honoraires)
- ✨ Vérifications d'indépendance (5 critères)
- ✨ Background checks sur dirigeants et actionnaires

#### Intégration CRM
- ✨ Création automatique de questionnaire depuis une opportunité
- ✨ Lien bidirectionnel CRM Lead ↔ Questionnaire
- ✨ Compteur de questionnaires sur l'opportunité
- ✨ Réutilisation des questionnaires en brouillon

#### Sécurité
- ✨ Droits d'accès par groupe (Users, Sales Managers)
- ✨ Protection contre la suppression pour les utilisateurs standard
- ✨ Validation des champs obligatoires avant finalisation

#### Automatisations
- ✨ Numérotation automatique (SABS-0001, SABS-0002, etc.)
- ✨ Remplissage automatique du rédacteur (utilisateur connecté)
- ✨ Date de création automatique
- ✨ Récupération automatique de la devise de la société

#### Communication et suivi
- ✨ Intégration du chatter (notes, commentaires)
- ✨ Système d'activités de suivi
- ✨ Gestion des abonnés
- ✨ Historique des modifications

#### Documentation
- ✨ README.md complet avec guide d'utilisation
- ✨ INSTALLATION.md avec procédures d'installation et dépannage
- ✨ STRUCTURE_QUESTIONNAIRE.md détaillant les 15 pages
- ✨ MODULE_INFO.md avec statistiques et métadonnées
- ✨ CHANGELOG.md (ce fichier)

#### Données
- ✨ Séquence de numérotation configurée (SABS-XXXX)

### Technique

#### Compatibilité
- 🔧 Odoo 18.0
- 🔧 Python 3.10+
- 🔧 PostgreSQL 13+

#### Dépendances
- 🔧 Module CRM (`crm`)
- 🔧 Module Mail (`mail`)
- 🔧 Module Base Setup (`base_setup`)

#### Code
- 📊 522 lignes de code Python
- 📊 706 lignes de code XML
- 📊 1228 lignes au total
- 📊 12 fichiers (7 Python, 5 XML)

---

## Versions futures planifiées

### [18.0.1.1.0] - À venir
#### Améliorations prévues
- Ajout d'un score de risque global calculé automatiquement
- Tableau de bord avec statistiques
- Export Excel des questionnaires
- Templates de questionnaire pré-remplis

### [18.0.2.0.0] - À venir
#### Nouvelles fonctionnalités
- Workflow d'approbation multi-niveaux
- Génération d'alertes automatiques si risque élevé
- Mode assistant (wizard) pour guide pas à pas
- Indicateur de complétion par onglet

---

## Notes de version

### Conventions de numérotation
Le module suit le format de version Odoo : `ODOO.MAJEUR.MINEUR.PATCH.BUILD`

- **ODOO** : Version d'Odoo (18)
- **MAJEUR** : Changements majeurs incompatibles
- **MINEUR** : Ajout de fonctionnalités compatibles
- **PATCH** : Corrections de bugs
- **BUILD** : Numéro de build

### Types de changements
- ✨ **Ajouté** : Nouvelles fonctionnalités
- 🔧 **Modifié** : Changements de fonctionnalités existantes
- ⚠️ **Déprécié** : Fonctionnalités qui seront supprimées
- 🗑️ **Supprimé** : Fonctionnalités supprimées
- 🐛 **Corrigé** : Corrections de bugs
- 🔒 **Sécurité** : Correctifs de sécurité
- 📊 **Performance** : Améliorations de performance
- 📚 **Documentation** : Modifications de documentation

---

**Module développé par SABS**
**Première version : 24 novembre 2024**
