# 01 — Cahier des charges fonctionnel (APTE)

> 🇬🇧 **EN translation pending** — for the English context, see [`../README.md`](../README.md) (English).
> If you can't read French and need this doc translated, open an issue and I'll prioritize it.



> Méthode complète et template réutilisable : [`apte-toolkit`](https://github.com/enyolanev-bit/apte-toolkit). Ce document est l'application APTE au banc 2020.

## Bête à cornes

| Question | Réponse |
|---|---|
| **À qui rend service le produit ?** | Aux techniciens d'atelier et à l'entreprise (vitesse + fiabilité des tests). |
| **Sur quoi agit le système ?** | Sur les équipements assemblés, avant expédition. |
| **Dans quel but ?** | Valider en une procédure continue le fonctionnement pneumatique, eau et électrique de chaque unit, sans changement de poste. |

## Diagramme d'interactions (résumé)

Le banc interagit avec :

- **Techniciens** (utilisateurs principaux)
- **Air comprimé** (compresseur atelier, ~6 bar)
- **Eau** (bouteilles autonomes, 2 dont 1 de purge)
- **Réseau électrique** (230 V atelier)
- **Équipement testé** (toutes configurations supportées)
- **Instrument de mesure** (testeur de fuites électriques classe Fluke)
- **PC poste de travail** (archivage des rapports)
- **Sol / surface atelier** (encombrement contraint)
- **Planning production** (toute installation doit éviter d'arrêter la prod)

## Fonctions services

**Fonction principale** :

- **FP1** — *Permettre à l'utilisateur de valider en une procédure continue le bon fonctionnement complet de chaque équipement.*

**Fonctions contraintes** :

- **FC1** — Adapter aux 4 familles d'unit en scope (2 groupes × 2 types).
- **FC2** — Utiliser les énergies disponibles : 230 V mains, compresseur atelier, eau en bouteille.
- **FC3** — Respecter le budget : ~500 €.
- **FC4** — Intégrer une procédure de test pour chaque variante (anti-oubli).
- **FC5** — Prévoir une 2ᵉ bouteille pour purge / nettoyage circuit.
- **FC6** — Intégrer une fiche de suivi d'assemblage (traçabilité SN par instrument).

## Tableau critères + flexibilité

| Fonction | Critère | Niveau / valeur | Flex |
|---|---|---|---|
| FP1 — élec | Test fonctionnel + fuites + isolement | Pass per procédure Fluke | **F0** |
| FP1 — pneu | Instruments OK, circuit étanche | Visuel + auditif + pression | **F0** |
| FP1 — durée | Cycle complet 1 unit | ≤ 1 h | **F0** |
| FC1 | Familles supportées | 4 (G500 : ×3 variantes ; G300 : ×2 variantes) | **F0** |
| FC2 élec | Entrée secteur | 230 V | **F0** |
| FC2 pneu | Source air | Compresseur atelier | **F0** |
| FC2 eau | Source | Bouteille autonome | **F0** |
| FC3 | Coût total | ~500 € | **F0** |
| FC4 | Support procédure | Fiche A4 par variante | **F0** |
| FC5 | Cycle purge | 2ᵉ bouteille + pastille nettoyante | **F0** |
| FC6 | Suivi traçabilité | Fiche + fichier PC | **F0** |

Toutes les fonctions de ce banc sont classées **F0** (impératives). Pas de marge de négociation — c'est un test de sécurité de produit médical, on ne tolère pas le « à peu près ».

## Hors scope (volontairement écarté)

- Le banc **ne teste pas** la résistance mécanique (validée en amont par l'usine OEM).
- Le banc **ne remplace pas** la QA post-installation chez le client.
- Le banc **n'automatise pas** la génération de rapport (impression manuelle de la 1ère page — voir [`05-lessons-2026.md`](05-lessons-2026.md) pour la critique 2026).

## Test d'acceptation

> *« Le banc complète un cycle de test (pneumatique + électrique + fuite + procédure validée étape par étape) pour n'importe laquelle des 4 familles supportées, en moins d'1 h, sans que le technicien ait à changer de poste physique. »*

## Architecture résultante

Voir [`02-architecture.md`](02-architecture.md).
