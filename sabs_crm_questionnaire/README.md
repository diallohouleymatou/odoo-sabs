# Module Questionnaire d'Acceptation de Mandat SABS

## Description

Ce module Odoo 18 ajoute un questionnaire d'acceptation de mandat complet au module CRM. Il permet aux cabinets d'audit de documenter et de valider le processus d'acceptation de nouveaux mandats clients selon les normes professionnelles.

## Fonctionnalités principales

### 1. Questionnaire multi-pages (15 onglets)
- **Traçabilité & Révisions** : Suivi des rédacteurs, vérificateurs et approbateurs
- **Objectifs & Usage** : Documentation des politiques d'acceptation
- **Travaux Préalables** : Liste de contrôle des vérifications préalables
- **Entité & Actionnariat** : Informations détaillées sur le client et sa structure
- **Données Financières** : Indicateurs financiers clés (Bilan, CA, Résultat)
- **Commissariat aux Comptes** : Informations sur les CAC existants
- **Background Checks** : Recherches sur les dirigeants et actionnaires
- **Risques (Intégrité, Contrôle, Opérationnel, Légal)** : Évaluation des risques sur 4 pages
- **LBC/FT** : Évaluation des risques de blanchiment et financement du terrorisme
- **Honoraires** : Budget et analyse de dépendance économique
- **Équipe & Compétence** : Composition de l'équipe d'audit
- **Indépendance** : Vérification de l'absence de conflits d'intérêts
- **Décision Finale & Signature** : Validation avec signature électronique obligatoire

### 2. Workflow de validation
- **Brouillon** : Questionnaire en cours de rédaction
- **En Revue** : Soumis pour vérification
- **À Approbation Associé** : En attente de validation finale
- **Mandat Accepté** : Mission validée
- **Mandat Refusé** : Mission rejetée

### 3. Intégration CRM
- Bouton "Questionnaire d'Acceptation" sur les opportunités CRM
- Compteur de questionnaires associés
- Création automatique de nouveau questionnaire si nécessaire

### 4. Rapport PDF professionnel
- Mise en forme fidèle au document Word original
- Couleurs de fond personnalisées (gris, jaune/orange)
- Affichage de la signature électronique
- Tableaux structurés pour l'actionnariat et les données financières

### 5. Signature électronique
- Champ de signature obligatoire pour valider la décision
- Widget de signature intégré à Odoo

## Installation

### Prérequis
- Odoo 18.0
- Module CRM installé
- Module Mail installé

### Étapes d'installation

1. **Copier le module dans le dossier addons**
   ```bash
   cp -r sabs_crm_questionnaire /chemin/vers/odoo/addons/
   ```

2. **Redémarrer le serveur Odoo**
   ```bash
   sudo systemctl restart odoo
   # OU si vous utilisez Docker
   docker-compose restart
   ```

3. **Mettre à jour la liste des applications**
   - Connectez-vous à Odoo en tant qu'administrateur
   - Allez dans Apps > Mettre à jour la liste des Apps
   - Activez le mode développeur si nécessaire

4. **Installer le module**
   - Recherchez "Questionnaire d'Acceptation de Mandat SABS"
   - Cliquez sur "Installer"

## Utilisation

### Créer un questionnaire depuis une opportunité CRM

1. Ouvrez une opportunité dans le module CRM
2. Cliquez sur le bouton "Questionnaire d'Acceptation" dans la button box (en haut à droite)
   OU cliquez sur le bouton statistique montrant le nombre de questionnaires
3. Le système créera automatiquement un nouveau questionnaire ou ouvrira le questionnaire en cours

### Remplir le questionnaire

1. Parcourez les 15 onglets du questionnaire
2. Remplissez les informations requises pour chaque section
3. Ajoutez des lignes d'actionnariat dans l'onglet "Entité & Actionnariat"
4. Évaluez les différents risques dans les onglets 7 à 10

### Valider le questionnaire

1. Allez à l'onglet "15. Décision Finale & Approbation"
2. Sélectionnez la décision finale (Acceptation/Refus)
3. Sélectionnez le niveau de vigilance LBC/FT
4. **IMPORTANT** : Signez électroniquement le questionnaire (obligatoire)
5. Cliquez sur le bouton "Valider Décision"

### Imprimer le rapport PDF

- Cliquez sur le bouton "Imprimer le Questionnaire" dans la button box
- Le PDF sera généré avec toutes les informations et la signature

### Accéder à tous les questionnaires

- Menu principal : Questionnaires SABS > Questionnaires d'Acceptation
- Vue liste avec filtres et recherche

## Structure technique

```
sabs_crm_questionnaire/
├── __init__.py
├── __manifest__.py
├── README.md
├── models/
│   ├── __init__.py
│   ├── sabs_questionnaire.py          # Modèle principal
│   ├── sabs_actionnariat.py           # Lignes d'actionnariat
│   ├── sabs_revision_history.py       # Historique des révisions
│   └── crm_lead_inherit.py            # Héritage CRM Lead
├── views/
│   ├── sabs_questionnaire_view.xml    # Vues formulaire et liste
│   └── crm_lead_button.xml            # Bouton sur CRM Lead
├── report/
│   ├── questionnaire_report.xml       # Définition du rapport
│   └── questionnaire_report_template.xml  # Template QWeb
├── security/
│   └── ir.model.access.csv            # Droits d'accès
└── data/
    └── sabs_questionnaire_sequence.xml # Séquence de numérotation
```

## Modèles de données

### sabs.questionnaire
Modèle principal contenant tous les champs du questionnaire et la logique métier.

### sabs.actionnariat
Lignes de détail pour l'actionnariat (One2many).

### sabs.revision.history
Historique des modifications du questionnaire.

### crm.lead (hérité)
Ajout des champs `questionnaire_ids` et `questionnaire_count`.

## Sécurité

- **Utilisateurs standard** : Lecture, écriture, création (pas de suppression)
- **Responsables des ventes** : Tous les droits incluant la suppression

## Numérotation automatique

Les questionnaires sont automatiquement numérotés avec le format : **SABS-0001**, **SABS-0002**, etc.

## Suivi et communication

Le module utilise le système de chatter d'Odoo pour :
- Suivre les modifications (tracking sur les champs state, decision_finale)
- Ajouter des notes et commentaires
- Créer des activités de suivi
- Gérer les abonnés

## Personnalisation

### Ajouter des champs
Modifiez `models/sabs_questionnaire.py` et `views/sabs_questionnaire_view.xml`

### Modifier le rapport PDF
Éditez `report/questionnaire_report_template.xml` pour personnaliser la mise en page

### Changer la séquence
Modifiez `data/sabs_questionnaire_sequence.xml` pour changer le préfixe ou le format

## Support et développement

Pour toute question ou problème :
1. Vérifiez les logs Odoo : `tail -f /var/log/odoo/odoo.log`
2. Activez le mode développeur : Settings > Activate Developer Mode
3. Consultez la documentation Odoo 18 : https://www.odoo.com/documentation/18.0/

## Licence

LGPL-3

## Auteur

SABS - Cabinet d'Audit et de Conseil

---

**Version** : 18.0.1.0.0
**Date de création** : 2024
