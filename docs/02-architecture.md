# 02 — Architecture de la solution

> 🇬🇧 **EN translation pending** — for the English context, see [`../README.md`](../README.md). The ASCII schema below is language-agnostic.



## Vue d'ensemble

Un **seul banc** combinant les 3 circuits (pneumatique, eau, électrique), piloté par un **inverseur 3 positions** au centre de la façade.

```
                        ┌─────────────────────────┐
   Compresseur atelier ─┤                         │
                        │                         ├── Sortie air vers unit (bleu, vert)
   Bouteille eau ──────►┤                         │
                        │                         ├── Sortie eau vers unit (vert)
   Bouteille purge ────►┤    BANC UNIFIÉ         │
                        │  (inverseur 3 pos)      │
   230 V mains ────────►┤                         │
                        │  ┌──────────────────┐   │
                        │  │  Transfo 230→24V │   ├── Sortie 24V clavier unit
                        │  └──────────────────┘   │
                        │                         │
                        │                         ├── Sortie sécurité Fluke
                        └─────────────────────────┘
                                  │
                                  ▼
                          Unit en test (sur câbles)
```

## L'inverseur Lovato 3 positions

Choix central de la conception. Un seul sélecteur, 3 positions, déterministe :

| Position | Mode | Ce qui est actif |
|---|---|---|
| **0** | OFF | Tout coupé. Banc complètement inactif. |
| **1** | Test **pneumatique + électrique simultanés** | Air comprimé + eau circulent. Le 24 V alimente le clavier de l'unit en même temps (nécessaire pour piloter les instruments). |
| **2** | Test **fuite électrique** | Sortie dédiée pour brancher le Fluke. Le pneumatique est coupé. |

L'inverseur Lovato est un composant industriel **éprouvé, durable, à action rapide**, choisi pour sa fiabilité dans un environnement atelier (poussière, contacts répétés, contraintes mécaniques).

## Le transformateur 230 → 24 V

Intégré dans le boîtier. Permet d'alimenter le clavier de commande des units (24 V DC) directement depuis la sortie banc, sans passer par une alim externe additionnelle. Simplifie le câblage côté technicien.

## Le réservoir d'eau autonome

Deux bouteilles :

- **Bouteille 1** : eau de fonctionnement, alimente le circuit de spray des instruments pendant le test pneumatique.
- **Bouteille 2** : eau + pastille nettoyante, utilisée pour le **cycle de purge** entre deux tests (évite la stagnation et la contamination croisée du circuit).

Choix d'avoir l'eau **embarquée dans le banc** (et non venant du robinet) : autonomie, pas de plomberie atelier à toucher, déplacement possible.

## Codage couleur des tubes

Convention européenne (qui diffère de la convention US utilisée par certains OEM — à connaître pour les techniciens qui passent d'un standard à l'autre) :

| Couleur | Fonction |
|---|---|
| **Bleu** | Air spray (alimentation spray instrument) |
| **Vert** | Eau (alimentation spray + refroidissement) |
| **Transparent** | Air drive (alimentation moteur pneumatique) |
| **Jaune / orange** | Air général (alimentation banc depuis compresseur) |
| **Gris / brun** | Masse / commun pneumatique |
| **Vert / jaune** (bicolore) | Terre électrique |
| **Bleu (élec)** | Neutre 230 V |
| **Marron (élec)** | Phase 230 V |
| **Rouge (24 V)** | + 24 V DC |

## Châssis

**2 tables récupérées** (à l'origine destinées à un autre usage), percées et assemblées pour former le caisson. Décision motivée par :

- Le budget (récup = 0 €).
- La taille standard adaptée à l'encombrement atelier (FC interaction sol).
- La possibilité de modifier le perçage selon les besoins (intégration des presse-étoupes, du sélecteur, des sorties).

C'est l'esprit **récup + intégration** que je continue 6 ans plus tard dans mon home lab ([ENYOLAB](https://github.com/enyolanev-bit)) : on ne re-fabrique pas ce qu'on peut **détourner**.

## Interfaces

- **Façade avant** : sélecteur 3 positions + sorties pneumatiques colorées + sortie 24 V + sortie sécurité Fluke. Une seule face = tout sous les yeux du technicien.
- **Face arrière** : entrée 230 V (cordon secteur), entrée air comprimé (raccord pneumatique standard), bouteilles eau accessibles pour remplacement.

## Schéma de câblage

À ajouter (à venir : schéma vecteur dans QElectroTech ou croquis crayon scanné, anonymisé).

## Bill of materials (BOM) approximatif

| Composant | Quantité | Prix indicatif |
|---|---|---|
| Inverseur Lovato 3 positions | 1 | ~30 € |
| Transformateur 230→24 V (≥10 W) | 1 | ~25 € |
| Tubes pneumatiques (5 couleurs, ~20 m total) | 1 lot | ~40 € |
| Raccords T laiton + presse-étoupes | ~10 | ~30 € |
| Bouteilles eau + bouchons percés | 2 | ~10 € |
| Câbles électriques + cosses | 1 lot | ~25 € |
| Boîtier (récup) | — | 0 € |
| Petite visserie, gaines | — | ~10 € |
| Marge / consommables | — | ~30 € |
| **Total** | | **~200 €** |

Budget cible : ~500 €. Réalisé : nettement en-dessous (~200 € de matière, le reste réservé pour pièces de rechange et imprévus).
