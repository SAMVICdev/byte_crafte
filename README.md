# 🎓 Ton Master en 90 secondes — ESIG Global Success

<div align="center">
  <img src="logo_esig.jpg" alt="Logo ESIG" width="150" style="border-radius: 16px; background: white; padding: 8px; margin: 20px 0;">
  
  **Application web interactive pour la Foire Togo 2000**
  
  Découvrez le Master ESIG qui vous correspond en 90 secondes.

  [🎮 Jouer en ligne](#installation) · [📖 Documentation](#documentation) · [🛠️ Installation](#installation)
</div>

---

## 📋 Table des matières

- [À propos](#à-propos)
- [Fonctionnalités](#fonctionnalités)
- [Capture d'écran](#capture-décran)
- [Installation](#installation)
- [Configuration](#configuration)
- [Utilisation](#utilisation)
- [Espace Stand (Admin)](#espace-stand-admin)
- [Technologies](#technologies)
- [Structure du projet](#structure-du-projet)
- [Documentation technique](#documentation-technique)
- [Contribution](#contribution)
- [Licence](#licence)

---

## 🎯 À propos

**Ton Master en 90 secondes** est une application web interactive développée pour le stand ESIG Global Success à la Foire Togo 2000. Elle permet aux visiteurs de découvrir, en 90 secondes, quel Master de l'ESIG correspond le mieux à leur profil.

**Objectif :** Attirer les visiteurs sur le stand, collecter des contacts consentis, et recommander l'un des 17 Masters de l'ESIG.

---

## ✨ Fonctionnalités

### 🎮 Pour les visiteurs
- **5 duels interactifs** : « À ça ou à ça ? » pour déterminer les préférences
- **1 question de frein** : Identifier ce qui pourrait empêcher l'inscription
- **Recommandation personnalisée** : Master n°1 + Master n°2
- **Fiche Master imprimable** : Document à emporter avec tous les détails
- **Mode démo automatique** : Animation autonome si personne ne joue pendant 60s
- **Compléments vocaux** : Synthèse vocale pour les messages d'accroche
- **Preuve sociale** : Compteur de visiteurs + Masters les plus demandés

### 📊 Pour le stand
- **Tableau de bord admin** : Stats en temps réel, entonnoir de conversion
- **Gestion des contacts** : Recherche, WhatsApp direct, suppression, export CSV
- **Graphique horaire** : Analyse des pics de fréquentation (8h-21h)
- **Objectif du jour** : Jauge de progression configurable
- **Paramètres configurables** : PIN, WhatsApp du stand, délai de réinitialisation

### 🎨 Design
- **Motion design** : Mascotte animée, personnages ambiants, confettis
- **Fond professionnel** : Filigrane logo ESIG + texture de points
- **Responsive** : Adapté mobile, tablette, TV 1080p
- **100 % hors-ligne** : Fonctionne sans internet (sauf Google Fonts pour Poppins)

---

## 📸 Capture d'écran

| Écran d'accueil | Jeu en cours | Résultat |
|---|---|---|
| *[Logo ESIG + titre + marquee]* | *[Duels A/B + mascotte]* | *[Master conseillé + fiche]* |

---

## 🚀 Installation

### Prérequis
- Aucun prérequis ! Juste un navigateur web moderne
- Pour le serveur local : Python 3 (optionnel)

### Méthode 1 : Double-clic (le plus simple)
1. Téléchargez le dossier `byte_craft`
2. Double-cliquez sur `index.html`
3. L'application s'ouvre dans votre navigateur

### Méthode 2 : Serveur local (recommandé pour le stand)
```bash
cd byte_craft
python -m http.server 8000
```
Ouvrez ensuite `http://localhost:8000` dans votre navigateur.

### Méthode 3 : Avec Node.js
```bash
cd byte_craft
npm install
npm start
```

---

## ⚙️ Configuration

### PIN Espace Stand
Par défaut : `ESIG2026`

Pour modifier :
1. Allez dans **Espace Stand** → PIN
2. Cliquez sur **⚙️ Paramètres**
3. Changez le code PIN → effet immédiat

### WhatsApp du stand
Pour activer les boutons WhatsApp :
1. **Espace Stand** → **⚙️ Paramètres**
2. Entrez le numéro au format international : `228XXXXXXXX`
3. Sauvegardez

Si vide : les messages sont copiés dans le presse-papiers.

### Délai de réinitialisation
Temps (en secondes) avant que l'écran résultat revienne à l'accueil :
- Min : 5s
- Max : 120s
- Défaut : 12s

### QR Code
Le QR code est généré automatiquement via le script `tools/make_qr.py` :

```bash
python tools/make_qr.py
```

Il détecte l'IP locale et crée `qr.png` pointant vers `http://IP:8000`.

---

## 📖 Utilisation

### Pour un visiteur
1. **Écran d'accueil** : Scannez le QR code avec votre téléphone ou cliquez sur « JE JOIE »
2. **Appui long** : Maintenez le bouton « JE JOIE » ~1,4s pour démarrer
3. **5 duels** : Choisissez A ou B pour chaque question
4. **Question de frein** : Sélectionnez ce qui vous retient
5. **Résultat** : Découvrez votre Master conseillé
6. **Contact** : Remplissez le formulaire (optionnel) pour repartir avec votre fiche

### Pour l'équipe du stand
1. **Espace Stand** : Cliquez sur le lien en bas à droite
2. **PIN** : Entrez `ESIG2026` (ou votre PIN personnalisé)
3. **Tableau de bord** : Consultez les stats, gérez les contacts
4. **Paramètres** : Configurez PIN, WhatsApp, objectifs

---

## 🔐 Espace Stand (Admin)

### Indicateurs disponibles
- **Visiteurs ayant joué** : Nombre total de parties
- **Contacts consentis** : Visiteurs ayant rempli le formulaire
- **Taux de conversion** : % de contacts / parties
- **Top 6 Masters** : Les Masters les plus recommandés
- **Graphique horaire** : Répartition par heure (8h-21h)

### Gestion des contacts
- **Recherche** : Filtre par prénom, numéro, Master
- **WhatsApp direct** : Bouton 💬 par contact
- **Suppression** : Bouton ✕ avec confirmation
- **Export CSV** : Téléchargement de tous les contacts
- **Copie des numéros** : Tous les WhatsApp dans le presse-papiers

### Actions rapides
- **⟳ Actualiser** : Recharger les stats
- **🔒 Verrouiller** : Retour à l'écran PIN
- **🗑️ Effacer tout** : Reset des données (avec confirmation)

---

## 🛠️ Technologies

- **HTML5** : Structure sémantique
- **CSS3** : Animations, gradients, responsive design
- **JavaScript (Vanilla)** : Logique de jeu, stockage LocalStorage
- **Canvas API** : Jeu interactif, confettis
- **Web Speech API** : Synthèse vocale
- **LocalStorage** : Persistance des données hors-ligne
- **Google Fonts** : Police Poppins (nécessite internet)

---

## 📁 Structure du projet

```
byte_craft/
├── index.html          # Application complète (HTML + CSS + JS)
├── logo_esig.jpg       # Logo ESIG (640×640)
├── qr.png              # QR code généré (pointe vers IP locale)
├── README.md           # Documentation
├── package-lock.json   # Dépendances Node.js (optionnel)
└── tools/
    └── make_qr.py      # Script de génération du QR code
```

---

## 📝 17 Masters disponibles

| # | Emoji | Master |
|---|---|---|
| 1 | 💻 | Programmation et logiciels sûrs |
| 2 | 🛡️ | Expert cybersécurité |
| 3 | 🛒 | Marketing digital et e-Commerce |
| 4 | ⚙️ | Automatique approfondie |
| 5 | 📡 | Électronique RF et télécom |
| 6 | ⚡ | Électrotechnique |
| 7 | ☀️ | Énergies renouvelables |
| 8 | 🏭 | Conception mécanique |
| 9 | 🏗️ | Gestion de la production |
| 10 | 🚢 | Ingénierie logistique |
| 11 | 👥 | Gestion des RH |
| 12 | 📊 | Comptabilité contrôle audit |
| 13 | 🧾 | Comptabilité - Fiscalité |
| 14 | 📣 | Marketing généraliste |
| 15 | 🏦 | Assurance - Finance - Banque |
| 16 | 🌍 | Management et commerce international |
| 17 | 🌾 | Agrobusiness management |

---

## 🔒 Confidentialité

- **Consentement requis** : Aucune donnée stockée sans consentement explicite
- **LocalStorage** : Données stockées localement dans le navigateur
- **Pas de serveur** : Aucune donnée envoyée vers un serveur externe
- **Export CSV** : L'équipe du stand peut exporter les contacts pour suivi

---

## � Documentation technique

Pour une documentation technique détaillée, consultez :

- **[DOCUMENTATION.md](DOCUMENTATION.md)** : Architecture, structure du code, algorithmes de scoring, animations, personnalisation, dépannage
- **[CONTRIBUTING.md](CONTRIBUTING.md)** : Guide de contribution, conventions de code, tests, sécurité

---

## 🤝 Contribution

Les contributions sont les bienvenues ! Veuillez consulter [CONTRIBUTING.md](CONTRIBUTING.md) pour :

- Signaler des bugs
- Proposer des fonctionnalités
- Soumettre du code
- Comprendre les conventions de code

---

## �📞 Contact

- **ESIG Global Success** : www.esig.tg
- **Foire Togo 2000** : Stand ESIG Global Success

---

## 📄 Licence

Ce projet a été développé pour ESIG Global Success. Tous droits réservés.

---

<div align="center">
  <img src="logo_esig.jpg" alt="Logo ESIG" width="80" style="border-radius: 12px; background: white; padding: 4px; margin-top: 20px;">
  
  **ESIG Global Success · Foire Togo 2000**
</div>
