# Restructuration du Formulaire d'Onboarding/KYC en Multi-Étapes

## 📋 Résumé des Modifications

Le formulaire d'acceptation de mandat KYC a été transformé d'un formulaire monolithique vertical (859 lignes) en un formulaire multi-étapes intuitif (446 lignes) avec navigation séquentielle.

---

## 🎯 Objectif Atteint

✅ **Réduction du défilement vertical** : Chaque écran affiche uniquement les champs de la catégorie courante
✅ **Navigation séquentielle** : Boutons "Précédent" et "Continuer" pour naviguer entre les étapes
✅ **Indicateur de progression** : Badges visuels montrant l'étape courante (1/5, 2/5, etc.)
✅ **Organisation thématique** : 4 catégories logiques + décision finale

---

## 📂 Structure des Étapes

### **Étape 1/5 : I. IDENTIFICATION LÉGALE**
🟢 Couleur : Vert
📝 Objectif : Recueillir les données d'identité officielles de l'entité

**Champs inclus :**
- Adresse du Siège Social
- Type Juridique (Forme juridique)
- Secteur d'Activité
- Opérations internationales
- Société cotée / Marché de cotation

---

### **Étape 2/5 : II. GOUVERNANCE & STRUCTURE**
🔵 Couleur : Bleu
📝 Objectif : Identifier les personnes physiques de contrôle et les dirigeants

**Champs inclus :**
- Structure de direction, d'administration et de surveillance
- Dirigeants Sociaux (liste nominative)
- Appartenance à un groupe
- Organigramme du groupe
- **Actionnariat** (One2many : Participation > 20%)
- **Données Financières** (One2many : Total bilan, CA, Résultat)

---

### **Étape 3/5 : III. DOCUMENTS & CONFORMITÉ**
🟠 Couleur : Orange
📝 Objectif : Téléversement des pièces justificatives et état de la vérification interne

**Sections incluses :**
1. **Commissariat aux Comptes**
   - CAC actuel, Co-CAC
   - Réserves dans les rapports
   - Pressions (honoraires, délais)

2. **Background Checks (INTERNE)**
   - Recherches sur dirigeants, cadres, actionnaires
   - Moteur de recherche, date, résumé
   - Sujets identifiés

3. **Évaluation des Risques**
   - Intégrité & Gouvernance
   - Opérationnel & Financier
   - Continuité d'exploitation

4. **LBC/FT (Lutte contre le Blanchiment)**
   - Risques identifiés
   - Appréciation par activité/actionnariat

5. **Identification de l'Entité**
   - Date d'entretien, représentant
   - Documents officiels obtenus
   - Statuts, RCCM, NINEA
   - Pièces d'identité des dirigeants

---

### **Étape 4/5 : IV. CONDITIONS OPÉRATIONNELLES**
🟣 Couleur : Violet
📝 Objectif : Paramétrer les interactions financières et logistiques

**Sections incluses :**
1. **Budget d'Honoraires Envisagé**
   - Comptes annuels (heures + KFCFA)
   - Comptes consolidés
   - Total calculé automatiquement

2. **Honoraires du Commissaire Précédent**
   - Comptes annuels / consolidés

3. **Questions sur les Honoraires**
   - Appel d'offres ?
   - > 10% CA cabinet ?
   - > 25% CA signataire ?

4. **Équipe d'Audit Proposée**
   - Associé signataire
   - Associé EQCR
   - Senior Manager / Manager
   - Autres membres (One2many)

5. **Compétence**
   - Compétence requise ?
   - Observations

6. **Indépendance & Conflits d'Intérêt**
   - Atteinte à l'indépendance ?
   - Auto-révision ?
   - Liens familiaux, financiers ?
   - Dépendance financière ?

---

### **Étape 5/5 : DÉCISION FINALE**
🟢 Couleur : Vert
📝 Objectif : Validation finale et signature

**Sections incluses :**
1. **Traçabilité & Révisions**
   - Rédaction (rédacteur, fonction, date)
   - Vérification (vérificateur, date)
   - Approbation (approbateur, date)
   - Historique des révisions (One2many)

2. **Décision Finale**
   - Acceptation / Refus du mandat
   - Niveau de vigilance (Standard / Renforcée LBC/FT)

3. **Signature**
   - Signature électronique de l'associé signataire
   - Obligatoire pour valider

---

## 🔧 Modifications Techniques

### **1. Modèle Python** (`sabs_questionnaire.py`)

#### **Nouveau champ ajouté :**
```python
current_step = fields.Selection([
    ('step_1', 'I. Identification Légale'),
    ('step_2', 'II. Gouvernance & Structure'),
    ('step_3', 'III. Documents & Conformité'),
    ('step_4', 'IV. Conditions Opérationnelles'),
    ('step_final', 'Décision Finale'),
], string='Étape Courante', default='step_1', tracking=True)
```

#### **Nouvelles méthodes de navigation :**
```python
def action_next_step(self):
    """Passe à l'étape suivante du formulaire"""
    # Incrémente current_step

def action_previous_step(self):
    """Retourne à l'étape précédente du formulaire"""
    # Décrémente current_step
```

---

### **2. Vue XML** (`sabs_questionnaire_view.xml`)

#### **Structure globale :**
```xml
<form>
    <header>
        <!-- Bouton "Valider Décision" visible uniquement à step_final -->
    </header>
    <sheet>
        <!-- Indicateur de progression (badges) -->
        <div class="alert alert-info">
            ▶ I. Identification Légale | ✓ II. Gouvernance...
        </div>

        <!-- Titre et infos de base -->
        <h1>Référence Questionnaire</h1>
        <group>Lead, Partner, Date, Rédacteur</group>

        <!-- ÉTAPE 1 : visible uniquement si current_step == 'step_1' -->
        <div invisible="current_step != 'step_1'">...</div>

        <!-- ÉTAPE 2 : visible uniquement si current_step == 'step_2' -->
        <div invisible="current_step != 'step_2'">...</div>

        <!-- ÉTAPE 3 : visible uniquement si current_step == 'step_3' -->
        <div invisible="current_step != 'step_3'">...</div>

        <!-- ÉTAPE 4 : visible uniquement si current_step == 'step_4' -->
        <div invisible="current_step != 'step_4'">...</div>

        <!-- ÉTAPE FINALE : visible uniquement si current_step == 'step_final' -->
        <div invisible="current_step != 'step_final'">...</div>

        <!-- Boutons de navigation -->
        <div>
            <button name="action_previous_step"
                    string="◀ Précédent"
                    invisible="current_step == 'step_1'"/>
            <span>Étape X/5</span>
            <button name="action_next_step"
                    string="Continuer ▶"
                    invisible="current_step == 'step_final'"/>
        </div>
    </sheet>
    <div class="oe_chatter">...</div>
</form>
```

---

## 🎨 Expérience Utilisateur (UX)

### **Indicateur de Progression Visuel**
- **Étape courante** : Badge bleu avec flèche ▶
- **Étapes complétées** : Badge gris avec ✓
- **Étapes futures** : Badge gris atténué (opacité réduite)

### **Boutons de Navigation**
- **"◀ Précédent"** :
  - Bouton secondaire (gris)
  - Invisible à l'étape 1
  - Min-width: 150px

- **"Continuer ▶"** :
  - Bouton primaire (bleu)
  - Invisible à l'étape finale
  - Min-width: 150px

- **Compteur central** :
  - Badge affichant "Étape 1/5", "Étape 2/5", etc.
  - Centre de la barre de navigation

### **Couleurs Thématiques par Étape**
- Étape 1 : 🟢 Vert (#4CAF50)
- Étape 2 : 🔵 Bleu (#2196F3)
- Étape 3 : 🟠 Orange (#FF9800)
- Étape 4 : 🟣 Violet (#9C27B0)
- Étape 5 : 🟢 Vert (#4CAF50)

---

## 📊 Statistiques de Réduction

| Métrique | Avant | Après | Amélioration |
|----------|-------|-------|--------------|
| **Lignes de code XML** | 859 | 446 | -48% |
| **Sections visibles simultanément** | 15 | 1 | -93% |
| **Défilement vertical moyen** | Très élevé | Minimal | ✅ |
| **Clarté de navigation** | Faible | Élevée | ✅ |

---

## 🚀 Prochaines Étapes (Optionnel)

### **Améliorations possibles :**
1. **Validation par étape** :
   - Empêcher de passer à l'étape suivante si des champs requis sont vides
   - Ajouter des messages d'avertissement

2. **Sauvegarde automatique** :
   - Auto-save à chaque changement d'étape

3. **Barre de progression horizontale** :
   - Remplacer/compléter les badges par une progress bar

4. **Raccourcis clavier** :
   - Ctrl + → : Étape suivante
   - Ctrl + ← : Étape précédente

5. **Tooltip d'aide** :
   - Ajouter des info-bulles sur les champs complexes

---

## 📝 Notes Importantes

### **Champs Manquants (Mentionnés dans la Requête)**
Certains champs mentionnés dans la requête originale n'existent pas dans le modèle actuel :
- ❌ **Numéro d'Identification Fiscale / RCCM** : Devrait être ajouté au modèle
- ❌ **Informations Bancaires (IBAN/RIB)** : Non présentes dans le modèle
- ❌ **Devise de Transaction Préférée** : Non présente
- ❌ **Conditions de Paiement/Facturation** : Non présentes
- ❌ **Conditions de Livraison** : Non pertinent pour un cabinet d'audit

### **Recommandation**
Si ces champs sont nécessaires, ils doivent être ajoutés au modèle `SabsQuestionnaire` dans `sabs_questionnaire.py`.

---

## ✅ Test de Fonctionnement

### **Pour tester :**
1. Redémarrer le service Odoo :
   ```bash
   sudo systemctl restart odoo
   ```

2. Mettre à jour le module :
   - Aller dans Apps
   - Rechercher "Questionnaire d'Acceptation"
   - Cliquer sur "Upgrade"

3. Créer un nouveau questionnaire :
   - Aller dans CRM > Opportunité > Créer un questionnaire
   - Naviguer entre les étapes avec les boutons

4. Vérifier :
   - ✅ L'indicateur de progression se met à jour
   - ✅ Seuls les champs de l'étape courante sont visibles
   - ✅ Le bouton "Précédent" est invisible à l'étape 1
   - ✅ Le bouton "Continuer" est invisible à l'étape finale
   - ✅ Le bouton "Valider Décision" n'apparaît qu'à l'étape finale

---

## 📞 Support

Pour toute question ou amélioration, contactez l'équipe de développement.

**Date de création** : 2025-12-04
**Version Odoo** : 18.0
**Module** : sabs_crm_questionnaire
