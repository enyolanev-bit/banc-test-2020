# 03 — Procédure de test (fiche A4)

> 🇬🇧 **EN translation pending** — for the English context, see [`../README.md`](../README.md).



> Fiche pensée pour tenir sur **une A4**, lisible d'un coup d'œil, à cocher au fur et à mesure. Objectif : éliminer les oublis d'étapes vécus avec les 2 bancs séparés.

## Forme

- Format **A4 portrait**, 1 page recto.
- Une **case à cocher** par action.
- Ordre **strictement séquentiel** (pas de retour arrière sauf en cas d'échec).
- Espace en haut pour : date, n° unit, n° client, technicien, signature.
- Espace en bas pour : pass / fail global + note libre.

## Séquence (générique, anonymisée)

### Préparation (position 0)

- [ ] L'unit à tester est physiquement positionné sur le banc.
- [ ] Sélecteur banc en position **0** (OFF).
- [ ] Brancher les tuyaux pneumatiques de l'unit aux sorties banc (couleurs respectées).
- [ ] Brancher le câble électrique du clavier de l'unit à la sortie 24 V banc.
- [ ] Connecter le compresseur atelier à l'entrée banc.
- [ ] Bouteille d'eau de fonctionnement remplie + bouchon en place.
- [ ] Bouteille de purge remplie + pastille nettoyante dissoute.

### Test pneumatique + électrique simultané (position 1)

- [ ] Sélecteur en position **1**.
- [ ] Vérifier la rotation de la tête de l'unit (mouvements smooth, pas de blocage).
- [ ] Vérifier le frein pneumatique (immobilisation correcte).
- [ ] Fixer le clavier de commande (vérifier l'alimentation du clavier).
- [ ] Programmer l'unit (entrer dans le menu, vérifier la séquence d'initialisation).
- [ ] Tester les 4 positions d'instruments (1, 2, 3, 4) — chacun doit s'allumer / répondre correctement.
- [ ] Programmer la durée d'éclairage de l'instrument (10 s).
- [ ] Vérifier le code couleur du détartreur (selon variante).
- [ ] Tester chaque instrument en utilisation :
  - [ ] Variation de la vitesse du détartreur.
  - [ ] Variation de la vitesse du micromoteur.
  - [ ] Inversion du sens de rotation (micromoteur).
  - [ ] Présence d'éclairage sur l'instrument.
  - [ ] Pression de l'air drive (au manomètre).
  - [ ] Présence d'eau dans le spray.
  - [ ] Présence d'air dans le spray.
  - [ ] L'instrument **ne goutte pas** en sortie (étanchéité).
- [ ] Tester la purge (basculer brièvement sur bouteille de purge).
- [ ] Sélecteur en position **0** (avant changement de mode).

### Test fuite électrique (position 2)

- [ ] Sélecteur en position **2**.
- [ ] Brancher la sonde du Fluke sur les parties métalliques accessibles de l'unit (pièces à main, surfaces conductrices).
- [ ] Démarrer la procédure Fluke (mesure ~7 min en automatique).
- [ ] Pendant la mesure, débrancher / rebrancher selon protocole Fluke (mise à la terre, allumage, extinction).
- [ ] Récupérer le rapport Fluke (PDF généré sur PC poste de travail).
- [ ] Imprimer la 1ère page du rapport (résumé + pass/fail).
- [ ] Sélecteur en position **0**.

### Fin

- [ ] Débrancher l'unit (élec puis pneu).
- [ ] Vidanger l'eau résiduelle (purge bouteille 2 si nécessaire).
- [ ] Remplir la fiche de suivi d'assemblage ([`04-assembly-tracking.md`](04-assembly-tracking.md)).
- [ ] Pass / fail global :  ☐ PASS    ☐ FAIL (raison : ……………)
- [ ] Technicien : ……………………  Date : ………………  Signature : ………………

## Pourquoi ce format marche

- **Une seule page** = le technicien la lit / coche sans détourner les yeux du banc.
- **Cases à cocher** = pas d'ambiguïté "fait / pas fait".
- **Ordre fixe** = pas de réinventer la séquence à chaque test (anti-oubli).
- **Pass/fail explicite en fin** = trace claire pour QA / SAV ultérieur.

## Limites identifiées dès 2020

- **Pas de timestamp par étape** → pas de mesure du gain de temps réel.
- **Pas de capture digitale** → la fiche est papier, archivée en classeur (= morte une fois archivée).

Ces deux limites sont **précisément ce que je corrige dans ENYOLAB 2026**. Voir [`05-lessons-2026.md`](05-lessons-2026.md).
