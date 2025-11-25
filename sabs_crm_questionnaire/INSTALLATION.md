# Guide d'Installation Rapide

## Méthode 1 : Installation Standard Odoo

### Étape 1 : Copier le module
```bash
# Copier le module dans le dossier addons de votre installation Odoo
sudo cp -r sabs_crm_questionnaire /chemin/vers/odoo/addons/

# OU si vous utilisez Docker, copier dans le volume des addons
docker cp sabs_crm_questionnaire nom_du_container:/mnt/extra-addons/
```

### Étape 2 : Modifier le fichier de configuration Odoo (si nécessaire)
```bash
# Éditer odoo.conf
sudo nano /etc/odoo/odoo.conf

# Ajouter le chemin vers les addons si ce n'est pas déjà fait
[options]
addons_path = /usr/lib/python3/dist-packages/odoo/addons,/chemin/vers/vos/addons
```

### Étape 3 : Redémarrer Odoo
```bash
# Pour une installation standard
sudo systemctl restart odoo

# Pour Docker
docker-compose restart

# OU redémarrer un container spécifique
docker restart nom_du_container_odoo
```

### Étape 4 : Activer le mode développeur
1. Connectez-vous à Odoo avec un compte administrateur
2. Allez dans **Settings** (Paramètres)
3. Cliquez sur **Activate the developer mode** en bas de page

### Étape 5 : Mettre à jour la liste des applications
1. Allez dans **Apps** (Applications)
2. Cliquez sur le menu (☰) en haut à gauche
3. Sélectionnez **Update Apps List**
4. Confirmez

### Étape 6 : Installer le module
1. Dans la page **Apps**, recherchez "SABS" ou "Questionnaire"
2. Trouvez le module **Questionnaire d'Acceptation de Mandat SABS**
3. Cliquez sur **Install** (Installer)
4. Attendez la fin de l'installation

## Méthode 2 : Installation via ligne de commande

```bash
# Se connecter au serveur Odoo et installer le module directement
odoo-bin -c /etc/odoo/odoo.conf -d nom_de_votre_base -i sabs_crm_questionnaire --stop-after-init

# Pour Docker
docker exec nom_du_container odoo -d nom_de_votre_base -i sabs_crm_questionnaire --stop-after-init
```

## Vérification de l'installation

### 1. Vérifier que le module est installé
1. Allez dans **Apps**
2. Recherchez "SABS"
3. Le module devrait afficher le statut "Installed"

### 2. Vérifier le menu
1. Un nouveau menu **Questionnaires SABS** devrait apparaître dans le menu principal
2. Sous-menu : **Questionnaires d'Acceptation**

### 3. Vérifier l'intégration CRM
1. Allez dans **CRM** > **Opportunities** (Pipeline)
2. Ouvrez une opportunité existante ou créez-en une nouvelle
3. Un bouton **Questionnaire d'Acceptation** devrait apparaître en haut du formulaire
4. Un bouton statistique avec le nombre de questionnaires devrait être visible dans la button box

## Test rapide du module

### Créer votre premier questionnaire
1. Ouvrez une opportunité CRM
2. Cliquez sur **Questionnaire d'Acceptation**
3. Un nouveau questionnaire est créé avec la référence **SABS-0001**
4. Remplissez quelques champs dans différents onglets
5. Allez à l'onglet **15. Décision Finale & Approbation**
6. Sélectionnez une décision et un niveau de vigilance
7. Signez électroniquement (cliquez dans la zone de signature)
8. Cliquez sur **Valider Décision**

### Générer le PDF
1. Cliquez sur le bouton **Imprimer le Questionnaire**
2. Le PDF devrait se télécharger avec le nom **Questionnaire_Acceptation_SABS-0001.pdf**

## Dépannage

### Le module n'apparaît pas dans la liste des applications
- Vérifiez que le dossier est bien dans le chemin `addons_path` configuré
- Redémarrez Odoo
- Mettez à jour la liste des applications

### Erreur lors de l'installation
- Consultez les logs Odoo : `tail -f /var/log/odoo/odoo.log`
- Vérifiez que les modules dépendants (CRM, Mail) sont installés
- Vérifiez les permissions du dossier : `sudo chown -R odoo:odoo sabs_crm_questionnaire`

### Le bouton n'apparaît pas sur CRM Lead
- Vérifiez que le module est bien installé (pas juste téléchargé)
- Actualisez la page (Ctrl+F5)
- Vérifiez les logs pour des erreurs de vue XML

### Erreur de droits d'accès
- Allez dans **Settings** > **Users & Companies** > **Groups**
- Vérifiez que votre utilisateur a les droits **Sales / User** au minimum
- Pour la suppression, il faut les droits **Sales / Administrator**

### Le rapport PDF ne se génère pas
- Vérifiez que wkhtmltopdf est installé : `which wkhtmltopdf`
- Vérifiez les logs Odoo pour les erreurs QWeb
- Testez avec un autre rapport Odoo pour isoler le problème

## Configuration post-installation

### Personnaliser la séquence
Pour changer le préfixe de numérotation (par défaut SABS-) :
1. Activez le mode développeur
2. Allez dans **Settings** > **Technical** > **Sequences & Identifiers** > **Sequences**
3. Recherchez "Séquence Questionnaire SABS"
4. Modifiez le champ **Prefix** selon vos besoins

### Configurer les équipes d'audit
Créez ou identifiez les utilisateurs qui joueront les rôles :
- **Rédacteurs** : Utilisateurs du groupe Sales/User
- **Vérificateurs** : Managers
- **Associés signataires** : Managers ou groupe personnalisé

## Désinstallation (si nécessaire)

```bash
# Via interface Odoo
# Apps > Rechercher "SABS" > Uninstall

# Via ligne de commande
odoo-bin -c /etc/odoo/odoo.conf -d nom_de_votre_base -u sabs_crm_questionnaire --stop-after-init
```

**ATTENTION** : La désinstallation supprimera toutes les données des questionnaires !

## Support

Pour toute assistance :
1. Consultez le fichier README.md
2. Vérifiez les logs Odoo
3. Contactez votre administrateur système
4. Consultez la documentation Odoo : https://www.odoo.com/documentation/18.0/

---

**Bonne utilisation du module Questionnaire d'Acceptation de Mandat SABS !**
