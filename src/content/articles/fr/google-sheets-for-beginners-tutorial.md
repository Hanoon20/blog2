---
title: "Google Sheets pour débutants : tutoriel complet pas à pas"
description: "Premier contact avec Google Sheets ? Apprenez l’essentiel dans un seul guide : saisie, formules, mise en forme, tri, filtres, partage et raccourcis qui font gagner du temps."
category: google-sheets
image: /images/google-sheets-for-beginners-tutorial.png
imageAlt: "Illustration de couverture d’un tutoriel Google Sheets pour débutants avec un tableur, une formule de somme et une barre de mise en forme."
tags: ["tutoriel Google Sheets", "débutants", "tableur", "étudiants"]
publishedDate: 2026-11-30
seoTitle: "Google Sheets pour débutants : tutoriel pas à pas"
seoDescription: "Apprenez Google Sheets de zéro : saisie, SOMME et MOYENNE, mise en forme, tri, filtres, partage et raccourcis. Un guide clair pour étudiants et salariés."
featured: true
status: published
---
Google Sheets est un tableur gratuit qui fonctionne dans votre navigateur. Vous pouvez l’utiliser pour suivre un budget, noter les résultats d’une classe, gérer une petite entreprise ou partager une liste de tâches avec votre équipe. Il enregistre automatiquement et reste en ligne : le même fichier s’ouvre sur un téléphone, un ordinateur portable ou le poste de travail.

Ce tutoriel vous mène d’une feuille vierge à un tableau utile et partageable. Aucune expérience n’est nécessaire.

## Étape 1 : créez votre première feuille de calcul

1. Rendez-vous sur **sheets.google.com** et connectez-vous avec un compte Google.
2. Cliquez sur **Feuille de calcul vierge**.
3. Cliquez sur « Feuille de calcul sans titre », en haut à gauche, et donnez-lui un nom clair, par exemple `Notes de la classe`.

Un tableur est une grille. Chaque case est une **cellule**, chaque ligne horizontale est une **ligne** (1, 2, 3) et chaque ligne verticale est une **colonne** (A, B, C). L’adresse d’une cellule est sa colonne suivie de sa ligne, par exemple `B2`.

## Étape 2 : saisissez des données

Cliquez sur une cellule et tapez. Appuyez sur **Entrée** pour descendre ou sur **Tab** pour aller à droite. Saisissez ce tableau à partir de **A1** :

| Nom | Maths | Sciences | Total | Moyenne |
|---|---|---|---|---|
| Asha | 78 | 85 | | |
| Ben | 64 | 72 | | |
| Chen | 91 | 88 | | |

Mettez les en-têtes sur la première ligne, une seule information par cellule, et ne laissez aucune ligne vide dans le tableau. Le tri, les filtres et les formules fonctionneront ainsi correctement.

## Étape 3 : vos premières formules

Toute formule commence par `=`. Cliquez sur **D2** et tapez :

```text
=SOMME(B2:C2)
```

Appuyez sur Entrée. Vous obtenez **163** (78 + 85). Cliquez maintenant sur **E2** et tapez :

```text
=MOYENNE(B2:C2)
```

Vous obtenez **81,5**. Pour copier la formule vers le bas, sélectionnez D2:E2 et faites glisser le petit carré en bas à droite jusqu’à la ligne 4. Sheets adapte les références de chaque ligne automatiquement. Vous devez voir :

| Nom | Total | Moyenne |
|---|---|---|
| Asha | 163 | 81,5 |
| Ben | 136 | 68 |
| Chen | 179 | 89,5 |

Essayez-en quelques autres :

```text
=MAX(B2:B4)      → 91, la meilleure note en maths
=MIN(B2:B4)      → 64, la plus basse note en maths
=ARRONDI(MOYENNE(B2:B4); 1)   → 77,7, la moyenne de la classe en maths
```

<div class="callout">

**Important :** les noms des fonctions et le séparateur d’arguments dépendent de la langue et des paramètres régionaux de votre feuille. En français, le séparateur est généralement le point-virgule (`;`). Si une formule renvoie une erreur d’analyse, essayez de remplacer `;` par `,`.

</div>

## Étape 4 : mettez en forme pour faciliter la lecture

- Sélectionnez la ligne d’en-tête et cliquez sur **Gras** (ou Ctrl + B).
- Utilisez **Format → Nombre** pour afficher une devise, un pourcentage ou une date.
- Utilisez le bouton **couleur de remplissage** pour colorer l’en-tête.
- Double-cliquez sur la limite entre deux lettres de colonne pour ajuster la largeur automatiquement.

## Étape 5 : figez la ligne d’en-tête

Quand le tableau s’allonge, les en-têtes disparaissent au défilement. Cliquez sur **Afficher → Figer → 1 ligne** pour les garder visibles.

## Étape 6 : triez et filtrez

- **Trier :** sélectionnez le tableau, puis choisissez **Données → Trier la plage → Options avancées de tri de la plage**. Cochez « Les données comportent une ligne d’en-tête » et triez par Total de Z à A pour voir d’abord le meilleur résultat.
- **Filtrer :** sélectionnez le tableau et cliquez sur **Données → Créer un filtre**. De petites flèches apparaissent dans les en-têtes pour n’afficher que certaines lignes.

## Étape 7 : mettez en évidence avec la mise en forme conditionnelle

Pour colorer en rouge les totaux inférieurs à 140, sélectionnez **D2:D4**, choisissez **Format → Mise en forme conditionnelle**, définissez la règle **Est inférieur à** `140`, choisissez un remplissage rouge et cliquez sur **OK**. Le 136 de Ben est mis en évidence.

## Étape 8 : partagez votre feuille

Cliquez sur le bouton vert **Partager**, saisissez une adresse e-mail et choisissez un rôle :

| Rôle | Peut modifier ? |
|---|---|
| Lecteur | Non, lecture seule |
| Commentateur | Peut commenter, sans modifier les données |
| Éditeur | Oui, modification complète |

En cas d’erreur, utilisez **Fichier → Historique des versions → Afficher l’historique des versions** pour revenir à une copie antérieure.

## Raccourcis utiles

| Windows | Mac | Action |
|---|---|---|
| Ctrl + Z | Cmd + Z | Annuler |
| Ctrl + C / V | Cmd + C / V | Copier et coller |
| Ctrl + Maj + V | Cmd + Maj + V | Coller uniquement les valeurs |
| Ctrl + ; | Cmd + ; | Insérer la date du jour |
| Ctrl + Espace | Ctrl + Espace | Sélectionner la colonne |
| Maj + Espace | Maj + Espace | Sélectionner la ligne |

## Erreurs fréquentes des débutants

- **Saisir des nombres avec des symboles** (comme `50 €`). Tapez 50 et mettez la cellule en forme.
- **Fusionner des cellules** dans un tableau de données. Cela perturbe le tri et les formules.
- **Laisser des lignes vides** dans le tableau.
- **Saisir le résultat au lieu de la formule.** Le nombre ne se mettra pas à jour quand les données changeront.

## Et ensuite ?

Quand vous serez à l’aise, découvrez les [10 fonctions que tout gérant de petite entreprise devrait connaître](/google-sheets/google-sheets-functions-small-business/) et les [12 formules Excel pour les nouveaux employés](/excel/excel-basic-formulas-for-beginners/) (en anglais).
