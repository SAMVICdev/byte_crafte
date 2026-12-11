# 🤝 Guide de Contribution

Merci de votre intérêt pour contribuer à **Ton Master en 90 secondes** !

---

## 📋 Avant de contribuer

### Prérequis

- Connaissance de HTML, CSS, JavaScript (Vanilla)
- Compréhension du LocalStorage
- Respect des règles du concours ByteCraft

### Règles importantes

1. **Respecter le règlement du concours** : Pas de frais, dates ou débouchés inventés
2. **Consentement obligatoire** : Aucune donnée stockée sans consentement explicite
3. **100 % hors-ligne** : Évitez les dépendances externes (sauf Google Fonts optionnelle)
4. **Performance** : Le code doit rester léger et rapide
5. **Accessibilité** : Respectez les contrastes et tailles de police minimales

---

## 🚀 Comment contribuer

### Signaler un bug

1. Vérifiez que le bug n'est pas déjà documenté dans [DOCUMENTATION.md](DOCUMENTATION.md#dépannage)
2. Ouvrez une issue avec :
   - Titre descriptif
   - Étapes pour reproduire
   - Capture d'écran (si possible)
   - Navigateur et version

### Proposer une fonctionnalité

1. Vérifiez que la fonctionnalité n'existe pas déjà
2. Ouvrez une issue pour discuter avant de coder
3. Décrivez :
   - Le problème à résoudre
   - La solution proposée
   - L'impact sur l'expérience utilisateur

### Soumettre un code

1. Fork le projet
2. Créez une branche : `git checkout -b ma-fonctionnalite`
3. Faites vos modifications
4. Testez sur desktop et mobile
5. Commit : `git commit -m "Description claire"`
6. Push : `git push origin ma-fonctionnalite`
7. Ouvrez une Pull Request

---

## 📝 Convention de commit

Utilisez des messages de commit clairs :

```
feat: ajouter la fiche Master imprimable
fix: corriger le crash au 2ème jeu
docs: mettre à jour la README
style: améliorer la responsive mobile
refactor: simplifier la fonction de scoring
test: ajouter des tests de vérification
chore: mettre à jour les dépendances
```

---

## 🎨 Guidelines de code

### HTML

- Utilisez des balises sémantiques (`<main>`, `<section>`, `<button>`)
- Ajoutez des `aria-label` pour l'accessibilité
- Gardez le code indenté (2 espaces)

### CSS

- Utilisez les variables CSS (`:root`)
- Préférez `clamp()` pour les tailles responsives
- Évitez les `!important`
- Commentez les sections complexes

### JavaScript

- Utilisez `const` et `let` (pas de `var`)
- Fonctions courtes et nommées clairement
- Commentez la logique complexe
- Évitez les fonctions anonymes dans les boucles

### Exemple

```javascript
// ✅ Bon
function calculateScore(masters, choices) {
  return masters.map(m => ({
    ...m,
    score: choices.reduce((sum, c) => sum + (c.master === m.id ? 2 : 0), 0)
  }));
}

// ❌ Éviter
const s = m.map(x => x.reduce((a,b) => a + (b === x.id ? 2 : 0), 0));
```

---

## 🧪 Tests

### Manuel

Avant de soumettre :
1. Testez sur Chrome, Firefox, Safari
2. Testez sur mobile (360px - 430px)
3. Testez sur tablette (768px - 1024px)
4. Testez sur TV (1920x1080)
5. Vérifiez le mode hors-ligne (déconnectez internet)

### Automatisé (optionnel)

```bash
# Vérifier la syntaxe JS
node --check index.html

# Linter (si configuré)
npm run lint
```

---

## 📦 Structure des fichiers

```
byte_craft/
├── index.html          # Application principale (à modifier avec précaution)
├── logo_esig.jpg       # Logo (ne pas modifier sans accord)
├── qr.png              # QR code (régénéré par make_qr.py)
├── README.md           # Documentation utilisateur
├── DOCUMENTATION.md    # Documentation technique
├── CONTRIBUTING.md     # Ce fichier
└── tools/
    └── make_qr.py      # Script QR code (Python)
```

---

## 🎯 Zones à modifier avec précaution

### ⚠️ index.html

C'est le fichier principal. Avant de modifier :

1. Faites une sauvegarde
2. Modifiez une section à la fois
3. Testez immédiatement
4. Commentez vos changements

**Sections critiques :**
- `MASTERS` : Structure des données
- `DUELS` : Logique de scoring
- `calcScore()` : Algorithme de recommandation

### ✅ Zones sûres à modifier

- CSS (variables, animations)
- Textes et labels
- Couleurs
- Paramètres par défaut

---

## 🔒 Sécurité

### XSS

Toujours échapper les entrées utilisateur :

```javascript
function esc(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}
```

### LocalStorage

- Ne stockez jamais de mots de passe
- Ne stockez que des données consenties
- Offrez un export CSV pour la portabilité

---

## 📸 Capture d'écran pour PR

Pour une Pull Request, incluez :
- Avant / Après (si applicable)
- Explication du changement
- Impact sur l'UX

---

## 🎓 Ressources

- [DOCUMENTATION.md](DOCUMENTATION.md) - Documentation technique
- [README.md](README.md) - Documentation utilisateur
- [Règlement ByteCraft](https://...) - Règles du concours

---

## 📞 Contact

Pour toute question sur la contribution, contactez l'équipe ESIG Global Success.

---

**Merci de contribuer ! 🎉**
