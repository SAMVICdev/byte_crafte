# 📚 Documentation Technique

## Table des matières

1. [Architecture](#architecture)
2. [Structure du code](#structure-du-code)
3. [Données et stockage](#données-et-stockage)
4. [Algorithmes de scoring](#algorithmes-de-scoring)
5. [Animations et motion design](#animations-et-motion-design)
6. [Personnalisation](#personnalisation)
7. [Dépannage](#dépannage)
8. [Contribution](#contribution)

---

## 🏗️ Architecture

### Vue d'ensemble

L'application est **single-file** : tout le code (HTML, CSS, JS) est dans `index.html`. Cela permet :

- ✅ Déploiement instantané (juste un fichier à copier)
- ✅ Fonctionnement 100 % hors-ligne
- ✅ Aucune dépendance externe (sauf Google Fonts optionnelle)

### Flux utilisateur

```
┌─────────────┐
│  Attract    │ ← Écran d'accueil (logo, titre, marquee, QR)
└──────┬──────┘
       │ (appui long sur "JE JOIE")
       ▼
┌─────────────┐
│   Game      │ ← 5 duels + 1 question frein
└──────┬──────┘
       │ (validation)
       ▼
┌─────────────┐
│   Result    │ ← Master conseillé + formulaire contact
└──────┬──────┘
       │ (soumission ou skip)
       ▼
┌─────────────┐
│  Attract    │ ← Retour à l'accueil
└─────────────┘
```

### Écrans

| ID | Nom | Description |
|---|---|---|
| `#s-attract` | Accueil | Logo, titre, marquee, preuve sociale, QR, bouton "JE JOIE" |
| `#s-game` | Jeu | Duels A/B + question frein + mascotte guide |
| `#s-result` | Résultat | Master conseillé + formulaire contact |
| `#s-stand` | Admin | Tableau de bord + gestion contacts + paramètres |

---

## 📦 Structure du code

### HTML

```html
<body>
  <!-- Fonds animés -->
  <div class="blob b1"></div>
  <div class="blob b2"></div>
  <div class="blob b3"></div>
  <div id="bg-texture"></div>
  <div id="bg-logo"></div>

  <!-- Écrans -->
  <div id="s-attract" class="screen active">...</div>
  <div id="s-game" class="screen">...</div>
  <div id="s-result" class="screen">...</div>
  <div id="s-stand" class="screen">...</div>

  <!-- Canvas pour confettis -->
  <canvas id="confetti"></canvas>

  <!-- Scripts -->
  <script>...</script>
</body>
```

### CSS

Le CSS est organisé en sections :

```css
/* Variables globales */
:root {
  --bg: #0b1019;
  --txt: #f5f7ff;
  --acc: #f59e0b;
  /* ... */
}

/* Écrans */
#s-attract { ... }
#s-game { ... }
#s-result { ... }
#s-stand { ... }

/* Composants */
.card { ... }
.btn { ... }
.choice { ... }

/* Animations */
@keyframes pulse { ... }
@keyframes popIn { ... }

/* Responsive */
@media (max-width: 700px) { ... }
@media (max-height: 820px) { ... }
```

### JavaScript

Le JS est divisé en blocs fonctionnels :

```javascript
// 1. Données (Masters, duels, freins)
const MASTERS = [...];
const DUELS = [...];
const FREINS = [...];

// 2. Stockage LocalStorage
function save(data) { ... }
function load() { ... }

// 3. Logique de jeu
function startGame() { ... }
function answerDuel(pts, side, btn) { ... }
function calcScore() { ... }

// 4. Affichage
function showDuel(idx) { ... }
function showResult() { ... }

// 5. Admin
function checkPin() { ... }
function renderStats() { ... }

// 6. Animations
function spawnAmbient() { ... }
function spawnReact(x, y) { ... }
function fireConfetti() { ... }

// 7. Initialisation
document.addEventListener("DOMContentLoaded", () => { ... });
```

---

## 💾 Données et stockage

### Structure LocalStorage

```javascript
{
  "p": 42,           // Nombre total de parties jouées
  "l": [             // Liste des contacts consentis
    {
      "t": "2024-12-11T10:30:00",  // Timestamp
      "n": "Jean",                 // Prénom
      "w": "22890000000",          // WhatsApp
      "e": "jean@email.com",      // Email
      "d": "Bac",                  // Diplôme
      "m": 1,                      // Master conseillé (index)
      "f": 0,                      // Frein (index)
      "p": "Profil X"              // Profil texte
    }
  ],
  "fr": {           // Scores par frein
    "0": 15,
    "1": 8,
    "2": 12,
    "3": 7
  },
  "ms": {           // Scores par Master
    "0": 25,
    "1": 18,
    // ...
  },
  "dates": {        // Stats par jour
    "2024-12-11": {
      "total": 12,
      "contacts": 5,
      "hours": [0, 0, 0, 0, 0, 0, 0, 2, 4, 3, 2, 1, 0, 0]  // 8h-21h
    }
  },
  "cfg": {           // Configuration du stand
    "pin": "ESIG2026",
    "wa": "22890000000",
    "reset": 12,
    "goal": 20
  }
}
```

### Fonctions de stockage

```javascript
// Sauvegarder
function save(data) {
  localStorage.setItem("bytecraft", JSON.stringify(data));
}

// Charger
function load() {
  const raw = localStorage.getItem("bytecraft");
  return raw ? JSON.parse(raw) : defaultData;
}

// Fusionner (pour compatibilité)
function mergeStats(old, new) {
  // ...
}
```

---

## 🧮 Algorithmes de scoring

### Scoring des duels

Chaque duel attribue des points aux 2 Masters en jeu :

```javascript
// Exemple : Duel 1
{
  "q": "Tu préfères coder ou protéger ?",
  "a": ["💻 Créer des logiciels", 1],   // Choix A → Master 1 gagne +2 pts
  "b": ["🛡️ Sécuriser les systèmes", 2]  // Choix B → Master 2 gagne +2 pts
}
```

**Points attribués :**
- Choix A : Master `a[1]` +2 pts
- Choix B : Master `b[1]` +2 pts

### Scoring des freins

Le frein sélectionné modifie légèrement les scores :

```javascript
// Frein 0 : "L'argent"
if (frein === 0) {
  // Pénalise les Masters les plus chers
  masters[15].score -= 1;  // Finance
  masters[16].score -= 1;  // International
}
```

### Recommandation finale

```javascript
// 1. Trier par score décroissant
const sorted = masters.sort((a, b) => b.score - a.score);

// 2. Master n°1 = le plus haut score
const master1 = sorted[0];

// 3. Master n°2 = 2ème plus haut (ou aléatoire si ex-aequo)
const master2 = sorted[1] || sorted[Math.floor(Math.random() * 3)];
```

### Équilibrage

Les 17 Masters ont tous été équilibrés pour pouvoir être recommandés n°1 :
- Chaque Master apparaît dans **au moins 2 duels**
- Points max par Master : **≥ 4 pts**
- Score ajusté par frein pour éviter les ex-aequo

---

## 🎨 Animations et motion design

### Mascotte animée

La mascotte est un SVG généré dynamiquement avec :

- **Animation de respiration** : `scale(1) → scale(1.02) → scale(1)`
- **Clignement des yeux** : Toutes les ~5 secondes
- **Pointage du doigt** : Rotation continue vers les choix
- **Bulle de dialogue** : Effet machine à écrire

```javascript
function spawnMascotte() {
  const svg = `
    <svg class="mascot" viewBox="0 0 200 200">
      <!-- Corps, tête, yeux, bras... -->
    </svg>
  `;
  // ...
}
```

### Personnages ambiants

6 avatars générés aléatoirement :

```javascript
function spawnAmbient() {
  const skins = ["#f5d0c5", "#e0ac69", "#8d5524", "#c68642"];
  const clothes = ["#3b82f6", "#ef4444", "#10b981", "#f59e0b"];
  // Génère 6 personnages avec skins, clothes, coiffures différents
}
```

**Comportements :**
- **Marcheurs** : Traversent l'écran de gauche à droite
- **Statiques** : Flottement, sauts, rotation, oscillation

### Confettis

Canvas avec particules physiques :

```javascript
function fireConfetti() {
  for (let i = 0; i < 100; i++) {
    particles.push({
      x: centerX,
      y: centerY,
      vx: (Math.random() - 0.5) * 10,
      vy: -Math.random() * 15,
      color: randomColor(),
      decay: 0.98
    });
  }
}
```

### Tilt 3D

Sur desktop, les cartes suivent la souris :

```javascript
card.addEventListener("mousemove", e => {
  const x = (e.clientX - rect.left) / width - 0.5;
  const y = (e.clientY - rect.top) / height - 0.5;
  card.style.transform = `perspective(900px) rotateY(${x * 6}deg) rotateX(${-y * 6}deg)`;
});
```

---

## 🎨 Personnalisation

### Changer les couleurs

Modifiez les variables CSS dans `:root` :

```css
:root {
  --bg: #0b1019;      /* Fond principal */
  --acc: #f59e0b;     /* Accent orange */
  --acc2: #3b82f6;    /* Accent bleu */
  --ok: #10b981;      /* Succès vert */
  --bad: #ef4444;     /* Erreur rouge */
}
```

### Modifier les Masters

Éditez le tableau `MASTERS` dans le JS :

```javascript
const MASTERS = [
  { e: "💻", n: "Programmation et logiciels sûrs", d: "..." },
  { e: "🛡️", n: "Expert cybersécurité", d: "..." },
  // ...
];
```

### Modifier les duels

Éditez le tableau `DUELS` :

```javascript
const DUELS = [
  {
    q: "Question ?",
    a: ["Choix A", indexMasterA],
    b: ["Choix B", indexMasterB]
  },
  // ...
];
```

### Changer le logo

Remplacez `logo_esig.jpg` par votre fichier. Le code détecte automatiquement :

```javascript
<img src="logo_esig.jpg" onerror="this.style.display='none'" />
```

---

## 🔧 Dépannage

### Problème : L'écran reste blanc

**Cause probable** : Erreur JavaScript dans la console.

**Solution :**
1. Ouvrez la console (F12)
2. Cherchez les erreurs rouges
3. Vérifiez que `MASTERS`, `DUELS`, `FREINS` sont bien définis

### Problème : Le QR code ne pointe pas vers la bonne IP

**Solution :**
```bash
cd byte_craft
python tools/make_qr.py
```

Le script détecte automatiquement l'IP locale.

### Problème : Les données ne persistent pas

**Cause** : Le navigateur a vidé le LocalStorage.

**Solution :**
- Utilisez l'export CSV pour sauvegarder les contacts
- Le LocalStorage est vidé si le visiteur utilise le mode privé

### Problème : La mascotte ne s'affiche pas

**Cause** : Écran trop petit (≤ 700px de largeur).

**Solution :** La mascotte est masquée sur mobile pour économiser de la place. C'est normal.

### Problème : Le formulaire crash au 2ème jeu

**Cause** : Ancien bug (corrigé dans la version actuelle).

**Solution :** Assurez-vous d'avoir la dernière version avec `FORM_HTML` sauvegardé.

---

## 🤝 Contribution

### Pour ajouter un nouveau Master

1. Ajoutez dans `MASTERS` :
```javascript
{ e: "🎨", n: "Nouveau Master", d: "Description..." }
```

2. Ajoutez dans au moins 2 duels :
```javascript
{ a: ["Choix A", newIndex], b: ["Choix B", existingIndex] }
```

3. Vérifiez que le nouveau Master peut gagner n°1 :
```javascript
// Exécutez le script de vérification
```

### Pour changer le PIN par défaut

Modifiez dans le JS :
```javascript
const DEFAULT_PIN = "ESIG2026";
```

### Pour désactiver la synthèse vocale

Modifiez :
```javascript
const VO = { on: false, ok: false, k: 0 };
```

---

## 📞 Support

Pour toute question technique ou problème, contactez l'équipe ESIG Global Success.

---

**ESIG Global Success · Foire Togo 2000**
