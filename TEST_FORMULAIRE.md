# 🧪 Guide de Test du Formulaire Multi-Étapes

## 📋 Instructions de Test

### **1. Redémarrer Odoo**
```bash
cd ~/odoo
sudo systemctl restart odoo
# OU si vous utilisez docker :
# docker-compose restart
```

### **2. Mettre à jour le module**
1. Connectez-vous à Odoo
2. Allez dans **Apps** (Applications)
3. Activez le mode développeur (Paramètres > Activer le mode développeur)
4. Retournez dans **Apps**
5. Recherchez "Questionnaire d'Acceptation"
6. Cliquez sur **"Mettre à niveau"** (Upgrade)

### **3. Tester la Navigation**

#### **A. Créer un nouveau questionnaire**
1. Allez dans **CRM > Opportunités**
2. Créez ou ouvrez une opportunité
3. Cliquez sur le bouton **"Créer un Questionnaire"**

#### **B. Vérifier l'Étape 1 (Identification Légale)**
- [ ] Le titre "I. IDENTIFICATION LÉGALE" s'affiche en vert
- [ ] L'indicateur montre "Étape 1/5"
- [ ] Les champs suivants sont visibles :
  - Adresse du Siège Social
  - Type Juridique
  - Secteur d'Activité
  - Opérations internationales
  - Société cotée
- [ ] Le bouton "Précédent" est invisible
- [ ] Le bouton "Continuer ▶" est visible

#### **C. Naviguer vers l'Étape 2**
1. Cliquez sur **"Continuer ▶"**
- [ ] Le titre "II. GOUVERNANCE & STRUCTURE" s'affiche en bleu
- [ ] L'indicateur montre "Étape 2/5"
- [ ] Les champs de l'Étape 1 ont disparu
- [ ] Les nouveaux champs sont visibles :
  - Structure de direction
  - Dirigeants Sociaux
  - Appartenance à un groupe
  - Actionnariat (tableau)
  - Données Financières (tableau)
- [ ] Le bouton "◀ Précédent" est maintenant visible
- [ ] Le bouton "Continuer ▶" est toujours visible

#### **D. Tester le Retour Arrière**
1. Cliquez sur **"◀ Précédent"**
- [ ] Vous retournez à l'Étape 1
- [ ] Les champs de l'Étape 1 réapparaissent
- [ ] Les champs de l'Étape 2 ont disparu

#### **E. Naviguer jusqu'à l'Étape Finale**
1. Cliquez plusieurs fois sur **"Continuer ▶"** jusqu'à atteindre l'Étape 5
- [ ] Étape 3 (orange) : Documents & Conformité
- [ ] Étape 4 (violet) : Conditions Opérationnelles
- [ ] Étape 5 (vert) : Décision Finale
- [ ] À l'Étape 5, le bouton "Continuer ▶" disparaît
- [ ] Le bouton **"Valider Décision"** apparaît dans le header

#### **F. Valider le Questionnaire**
1. À l'Étape 5, remplissez :
   - Décision Finale : Acceptation / Refus
   - Niveau de Vigilance : Standard / Renforcée
   - Signature électronique
2. Cliquez sur **"Valider Décision"**
- [ ] Le statut passe à "Validé" ou "Refusé"

---

## 🎨 Éléments Visuels à Vérifier

### **Indicateur de Progression (Badges)**
```
À l'Étape 1 :
▶ I. Identification Légale | ✓ II. Gouvernance & Structure | ✓ III. Documents...

À l'Étape 2 :
✓ I. Identification Légale | ▶ II. Gouvernance & Structure | ✓ III. Documents...

À l'Étape 3 :
✓ I. Identification Légale | ✓ II. Gouvernance & Structure | ▶ III. Documents...
```

### **Couleurs des Titres**
- Étape 1 : 🟢 Fond vert (#4CAF50), texte blanc
- Étape 2 : 🔵 Fond bleu (#2196F3), texte blanc
- Étape 3 : 🟠 Fond orange (#FF9800), texte blanc
- Étape 4 : 🟣 Fond violet (#9C27B0), texte blanc
- Étape 5 : 🟢 Fond vert (#4CAF50), texte blanc

### **Boutons de Navigation**
```
┌─────────────────────────────────────────────────────────────┐
│  [◀ Précédent]        Étape 3/5          [Continuer ▶]      │
└─────────────────────────────────────────────────────────────┘
```

---

## ⚠️ Problèmes Potentiels et Solutions

### **Problème 1 : Erreur "Field 'current_step' does not exist"**
**Solution :**
```bash
# Mettre à jour la base de données
cd ~/odoo
./odoo-bin -u sabs_crm_questionnaire -d votre_base --stop-after-init
```

### **Problème 2 : Les boutons ne fonctionnent pas**
**Vérification :**
- Vérifiez que les méthodes `action_next_step` et `action_previous_step` existent dans le modèle
- Vérifiez les logs Odoo : `/var/log/odoo/odoo.log`

### **Problème 3 : Tous les champs sont visibles en même temps**
**Solution :**
- Le champ `current_step` n'est pas correctement défini
- Vérifiez que la valeur par défaut est `'step_1'`

---

## 📊 Checklist de Test Complet

### **Fonctionnalités de Base**
- [ ] Navigation vers l'étape suivante fonctionne
- [ ] Navigation vers l'étape précédente fonctionne
- [ ] L'indicateur de progression se met à jour correctement
- [ ] Seuls les champs de l'étape courante sont visibles
- [ ] Les couleurs des titres sont correctes

### **Boutons Conditionnels**
- [ ] "Précédent" invisible à l'Étape 1
- [ ] "Continuer" invisible à l'Étape 5
- [ ] "Valider Décision" visible uniquement à l'Étape 5

### **Sauvegarde des Données**
- [ ] Les données saisies dans une étape sont conservées quand on navigue
- [ ] Les tableaux One2many fonctionnent (Actionnariat, Données financières, etc.)

### **Workflow Complet**
- [ ] Créer un questionnaire depuis une opportunité CRM
- [ ] Remplir toutes les étapes
- [ ] Valider la décision finale
- [ ] Vérifier que le statut change

---

## 🐛 En Cas d'Erreur

### **Logs à vérifier**
```bash
# Logs Odoo
tail -f /var/log/odoo/odoo.log

# OU pour Docker
docker-compose logs -f odoo
```

### **Commandes de Debug**
```bash
# Se connecter à la base de données
psql -U odoo -d votre_base

# Vérifier la colonne current_step
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'sabs_questionnaire'
AND column_name = 'current_step';

# Vérifier les valeurs
SELECT id, name, current_step, state
FROM sabs_questionnaire
LIMIT 10;
```

---

## ✅ Résultat Attendu

Après avoir complété tous les tests, vous devriez avoir :
1. ✅ Un formulaire divisé en 5 étapes claires
2. ✅ Une navigation fluide sans défilement vertical excessif
3. ✅ Des indicateurs visuels de progression
4. ✅ Une expérience utilisateur améliorée

---

## 📞 Support

Si vous rencontrez des problèmes, vérifiez :
1. Les logs Odoo
2. La console du navigateur (F12)
3. Le README principal : `FORMULAIRE_MULTI_ETAPES_README.md`

**Bonne chance ! 🚀**
