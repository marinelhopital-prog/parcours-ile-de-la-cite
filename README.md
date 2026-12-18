# Parcours de l'île de la Cité — Livret pédagogique cycle 4

Livret PDF d'une visite guidée de l'île de la Cité à Paris, du Pont-Neuf à Notre-Dame,
conçu pour des élèves de cycle 4 (5e – 4e – 3e). Durée : 2 h 30, environ 2,5 km à pied.

## Contenu du livret (13 pages A4)

- **Couverture** avec plan du parcours
- **Informations pratiques** et itinéraire résumé
- **Plan du parcours** illustré (9 arrêts numérotés)
- **Les 9 étapes** détaillées, avec illustrations vectorielles et liens avec les programmes
  (Pont-Neuf, Vert-Galant, Conciergerie, quais, Hôtel-de-Ville, parvis, Notre-Dame,
  square Jean XXIII, Mémorial des Martyrs de la Déportation)
- **Frise chronologique** de l'île (250 apr. J.-C. → 2024)
- **Livret élève** : avant (vrai/faux, lexique, carte), pendant (fiche d'enquête, croquis),
  après (rédaction, mini-débat EMC, synthèse)
- **Fiche professeur** : différenciation, évaluation sur 20 points, compétences, conseils

## Structure du dépôt

```
illustrations/        Illustrations SVG (plan, Notre-Dame, Pont-Neuf, Conciergerie, Mémorial)
scripts/
  generate_livret.py  Script Python de génération du PDF (reportlab + svglib)
livret/
  parcours-ile-de-la-cite-cycle4.pdf   Livret généré (13 pages)
```

## Régénérer le PDF

```bash
pip install reportlab svglib
python3 scripts/generate_livret.py
```

Le PDF est réécrit dans `livret/parcours-ile-de-la-cite-cycle4.pdf`.

## Discipline et compétences

Histoire-géographie, EMC, français, arts plastiques et EMI. Compétences travaillées :
raisonner, coopérer, pratiquer différents langages, se situer.
