# 04 — Fiche de suivi d'assemblage

> 🇬🇧 **EN translation pending** — for the English context, see [`../README.md`](../README.md). The ASCII template below is language-agnostic.



> Document qui accompagne chaque unit pendant son cycle assemblage → test → expédition. Permet la traçabilité fournisseur / SN de chaque composant, et la résolution rapide en cas de panne client.

## Pourquoi

Un unit est composé de **~50 sous-ensembles** (fauteuil, tabouret, garniture, bras, instruments moteurs, cordons, pédales, kits détartreur, etc.), chacun pouvant être de générations / révisions différentes selon la commande client.

Sans fiche de suivi :
- Si un instrument tombe en panne 6 mois après chez le client → personne ne sait quelle révision exacte a été montée → diagnostic à l'aveugle.
- Si un fournisseur retire un lot pour défaut → impossible de retrouver les units affectés.
- Si un client conteste une configuration → pas de trace de ce qui a été assemblé.

Avec fiche de suivi : **30 secondes** pour retrouver toute l'historique d'un unit, par numéro de série.

## Structure de la fiche (anonymisée)

```
RAPPORT D'ASSEMBLAGE — FICHE D'IDENTIFICATION DU PRODUIT
─────────────────────────────────────────────────────────
Date : ../../2020       Type d'unit : ………………
N° série : ………………………………………
Nom du client : ………………………………
Nom du Dr : …………………………………
Commande N° : ………………………

┌─────┬─────────────────────┬─────┬─────┬─────────────────────┬─────┐
│ REF │ DESIGNATION         │ Qte │ REF │ DESIGNATION         │ Qte │
├─────┼─────────────────────┼─────┼─────┼─────────────────────┼─────┤
│ A.. │ Fauteuil variant A  │     │ G.. │ Garniture A         │     │
│ B.. │ Fauteuil variant B  │     │ G.. │ Garniture B         │     │
│ C.. │ Fauteuil variant C  │     │ G.. │ Garniture C         │     │
│ T.. │ Tabouret type 1     │     │ J.. │ Bras de jonction 1  │     │
│ T.. │ Tabouret type 2     │     │ J.. │ Bras de jonction 2  │     │
│ T.. │ Tabouret type 3     │     │ Z.. │ Pied adapt. variant │     │
│ T.. │ Tabouret type 4     │     │ S.. │ Bras support sat.   │     │
│ S.. │ Module satellite A  │     │ A.. │ Aspirateur var.1    │     │
│ S.. │ Module satellite B  │     │ A.. │ Aspirateur var.2    │     │
│ I.. │ Porte instr. type A │     │ A.. │ Aspirateur var.3    │     │
│ I.. │ Porte instr. type B │     │ E.. │ Eclairage type A    │     │
│ I.. │ Porte instr. type C │     │ E.. │ Eclairage plafond   │     │
│ I.. │ Porte instr. type D │     │ E.. │ Colonne éclair.     │     │
│ P.. │ Pédale électrique   │     │ R.. │ Relais alim         │     │
│ P.. │ Pédale levier       │     │ V.. │ Vanne fermeture     │     │
│ T.. │ Transfo 300W        │     │ R.. │ Raccord robinet     │     │
│ U.. │ Unit type 1         │     │ U.. │ Unit type 2         │     │
│ U.. │ Unit type 3         │     │ U.. │ Unit type 4         │     │
│ K.. │ Kit instr. suppl.   │     │ K.. │ Kit instr. suppl.   │     │
│ M.. │ Moteur var.1 + cord.│     │ M.. │ Moteur var.2 + cord.│     │
│ M.. │ Moteur var.3 + cord.│     │ M.. │ Moteur var.4 + cord.│     │
│ Pl..│ Platine var.1       │     │ Pl..│ Platine var.2       │     │
│ Pl..│ Platine var.3       │     │ C.. │ Cordon turbine std  │     │
│ Kd..│ Kit détartreur A    │     │ Kd..│ Kit détartreur B    │     │
│ Kd..│ Kit détartreur C    │     │ Kl..│ Kit lampe polym.    │     │
└─────┴─────────────────────┴─────┴─────┴─────────────────────┴─────┘

Numéros de série (renseignés à l'assemblage) :
SN Moteur 1 : ……………………  PN Kit Détar : ……………………
SN Moteur 2 : ……………………  SN PAM Détar : ……………………
SN CM 2.2   : ……………………  PN Lampe     : ……………………
SN Turbine  : ……………………  SN PAM Lampe : ……………………

Fait par : ………………………  Contrôlé par : ………………………
Position de l'unit lors du test : ☐1  ☐2  ☐3  ☐4

Signature : ………………………
```

## Comment ça s'utilise

1. Technicien sort le bon de commande → coche les composants nécessaires sur la fiche.
2. Au fur et à mesure de l'assemblage, il **renseigne les SN** des composants critiques (moteurs, détartreur, lampe, etc.).
3. Le contrôleur vérifie et signe.
4. La fiche est **archivée avec le rapport de test** (papier + fichier PC).
5. En cas de SAV : retrouver la fiche → on sait exactement quelle révision a été montée → réparation ciblée.

## Le lien avec ENYOLAB 2026

Cette fiche est l'**ADN** de l'inventaire `pieces.csv` que je tiens aujourd'hui dans mon home lab :

```csv
id,type,source,marque,reference,etat,test,emplacement,date,notes
BRD-003,moteur_dc,Brandt RK 813 S,Brandt (rebadge JP),T-13000 801127 025U,A_TESTER,non,sachet-003,2026-05-11,Moteur cassette vintage 1980
MOD-001,microcontroleur_kit,Achat Amazon,LAFVIN,Raspberry Pi Pico Starter Kit,OK,blink LED OK 2026-05-24,zone-modules,2026-05-20,Kit demarrage
```

Même esprit : **chaque pièce a un ID, une provenance, un état, une date, un emplacement, un test**. La fiche papier de 2020 est devenue un CSV versionné Git en 2026, mais le réflexe est identique : *si une pièce n'est pas tracée, elle n'existe pas pour la prochaine itération*.

Voir aussi [`05-lessons-2026.md`](05-lessons-2026.md).
