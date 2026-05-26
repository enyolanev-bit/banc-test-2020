# Banc de test pneumatique + électrique unifié — étude de cas (2020)

> Conception et fabrication d'un banc de test atelier qui **fusionne** les circuits pneumatique, eau et électrique en un seul poste, piloté par un inverseur 3 positions. **Toujours en production chez le commanditaire 6 ans plus tard.**
> Stage BTS ATI, 2019-2020. Étude de cas anonymisée.

---

## TL;DR

| | Avant | Après |
|---|---|---|
| **Postes de test** | 2 bancs séparés (pneumatique d'un côté, électrique de l'autre) | **1 banc unifié** |
| **Temps de test / unit** | 3 h 50 | (gain non mesuré à l'époque — voir [lessons 2026](docs/05-lessons-2026.md)) |
| **Erreurs de procédure** | Oublis d'étapes (changement de poste = perte de focus) | Procédure linéaire, fiche imposée |
| **Coût** | — | ~500 € |
| **Statut** | — | **En production continue depuis 2020** (6 ans) |

---

## Le projet en bref

**Contexte** : un distributeur français d'équipements médicaux importait des units (équipements professionnels) en pièces détachées, les pré-montait, les testait et les expédiait au client final. Chaque unit nécessitait **deux tests** :

1. Test pneumatique (air + eau, vérification du fonctionnement des instruments)
2. Test électrique (mesure des courants de fuite avec Fluke, validation isolation)

Ces deux tests se faisaient sur **deux bancs physiquement éloignés**. Le technicien devait débrancher / rebrancher / se déplacer / changer de cahier de procédure entre les deux. Résultat : **3 h 50 par unit**, oublis d'étapes, frustration.

**Mission donnée à moi (stagiaire BTS, 20 ans)** : redessiner le processus pour réduire le temps et les erreurs. Budget : ~500 €.

**Solution livrée** : un seul banc qui combine les deux, avec un **inverseur Lovato 3 positions** (0 = off / 1 = pneumatique + électrique simultanés / 2 = test fuite électrique). Transformateur 230 V → 24 V intégré, réservoir d'eau autonome (2 bouteilles dont une de purge), tubes en code couleur. Châssis construit sur **deux tables récupérées** (perçage, intégration, presse-étoupes).

---

## Documentation

| Doc | Contenu |
|---|---|
| [`docs/00-problem.md`](docs/00-problem.md) | Analyse de l'existant : les 2 bancs, les frictions, les chiffres. |
| [`docs/01-apte.md`](docs/01-apte.md) | Cahier des charges fonctionnel APTE (FP/FC, classes F0-F3). Méthodo détaillée → [apte-toolkit](https://github.com/enyolanev-bit/apte-toolkit). |
| [`docs/02-architecture.md`](docs/02-architecture.md) | Architecture de la solution : schéma fonctionnel, choix de l'inverseur, intégration eau/élec. |
| [`docs/03-test-protocol.md`](docs/03-test-protocol.md) | Procédure de test en une fiche A4 (étape par étape, anti-oubli). |
| [`docs/04-assembly-tracking.md`](docs/04-assembly-tracking.md) | Fiche de suivi d'assemblage : traçabilité SN par instrument. |
| [`docs/05-lessons-2026.md`](docs/05-lessons-2026.md) | **Ce que je ferais différemment 6 ans plus tard** — le bridge vers ENYOLAB. |
| [`photos/`](photos/) | Photos anonymisées du banc (intérieur, façade, plomberie). À venir. |

---

## Méthodologie

Le cadre **APTE** (cahier des charges fonctionnel français) utilisé ici est codifié dans le toolkit réutilisable [`apte-toolkit`](https://github.com/enyolanev-bit/apte-toolkit). Ce repo-ci est l'**exemple appliqué** (anonymisé) du toolkit.

---

## Le bridge avec ENYOLAB (2026)

Ce banc 2020 est la **racine** d'une démarche que je continue dans mon home lab AI hardware aujourd'hui (**[ENYOLAB](https://github.com/enyolanev-bit) — repos publics à venir**) :

- En 2020 : un banc qui **mesure** (Fluke, oscillo, pression).
- En 2026 : un banc qui **mesure ET enregistre les données en structuré** (oscilloscope USB scriptable, multimètre SCPI, analyseur logique sigrok, caméra micro pour vision), où un **agent IA lit le banc en temps réel** et écrit les résultats dans un store interrogeable.

L'idée de fond est la même : **valider un système physique avec rigueur**. La différence : 2020 produisait des PDF morts archivés dans un dossier PC. 2026 produit de la **donnée vivante** qui alimente la maintenance prédictive, la traçabilité, et potentiellement de l'AI SAV.

Voir [`docs/05-lessons-2026.md`](docs/05-lessons-2026.md) pour le détail honnête.

---

## Anonymisation

Conformément à mes obligations de confidentialité (stage, données entreprise, RGPD) :

- Le nom de l'entreprise commanditaire n'apparaît pas.
- Le nom du fabricant des équipements testés n'apparaît pas.
- Les noms des personnes (collègues, direction) ne sont pas mentionnés.
- Les adresses, données financières, références clients sont retirées.
- Les références de pièces propriétaires sont remplacées par des descriptions génériques.
- Les photos publiées sont recadrées / floutées pour retirer logos et étiquettes identifiantes.

La **méthodologie** et la **conception** sont à moi et restent librement publiables.

---

## License

CC BY 4.0 — Nevil Bofumbo, 2026. Réutilisation libre avec attribution.
