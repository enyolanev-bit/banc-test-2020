# 05 — Ce que je ferais différemment 6 ans plus tard

> Ce document fait le pont entre le banc de 2020 (qui tourne toujours en production chez le commanditaire) et ce que je construis dans mon home lab AI hardware en 2026 ([ENYOLAB](https://github.com/enyolanev-bit)). Il est honnête sur les **3 lacunes structurelles** de 2020 que je vois maintenant — et qui ne sont pas des défauts du jeune ingénieur de 20 ans, mais des questions qu'on n'apprend à se poser qu'avec quelques années de terrain.

---

## Gap #1 — Je n'ai jamais mesuré le gain

**Ce qui s'est passé en 2020 :** la spec disait *« réduire le temps de test »*. Référence : **3 h 50 par unit**. Une fois le banc en service, **je n'ai pas mesuré le temps réel post-déploiement**. La conclusion de mon rapport dit *« solution durable et efficace »* — affirmation **non chiffrée**.

**Pourquoi c'est un vrai problème :**
- Sans before/after measuré, le ROI du projet est anecdotique.
- Impossible de défendre l'investissement (~500 € + 2 semaines de mes heures) avec des chiffres.
- Impossible d'itérer (qu'est-ce qu'on optimise si on ne sait pas où on en est ?).

**Ce que je ferais en 2026 :**
- Instrumenter le banc **dès le jour 1** : capteurs de temps par étape (un simple Pico/ESP32 qui timestamp le passage de l'inverseur 0→1, 1→2, 2→0).
- Stocker dans une base interrogeable (SQLite local, suffisant).
- Calculer durée moyenne par étape × N units → publier le delta toutes les semaines.
- Sans mesure, la spec « réduire le temps » est juste une intention. Avec mesure, c'est un **engagement traçable**.

---

## Gap #2 — La donnée était inerte

**Ce qui s'est passé en 2020 :** le Fluke générait un **rapport PDF** par unit testé. On le sauvait dans **un dossier sur le PC poste de travail**. On **imprimait juste la première page** (le résumé pass/fail), qu'on glissait dans le classeur d'archives.

Cette donnée était donc :
- ❌ Non interrogeable (chercher "tous les units du fournisseur X testés entre janvier et mars" = impossible sans ouvrir chaque PDF).
- ❌ Non agrégée (impossible de voir une dérive : "les moteurs de telle série montrent plus de fuite que d'autres ?").
- ❌ Non corrélée (pas de lien entre rapport élec et rapport pneumatique, ni avec la fiche d'assemblage).
- ❌ Non utilisable pour de la **maintenance prédictive** ou du **SAV proactif**.

**Pourquoi je ne l'ai pas vu à 20 ans :** parce qu'**en BTS on apprend à faire fonctionner un système**, pas à se demander *« qu'est-ce que je fais de la donnée que ce système produit ? »*. Cette question arrive après plusieurs années d'expérience SAV / data, et après avoir vu de vrais cas où la maintenance prédictive aurait sauvé des semaines de diagnostic.

**Ce que je ferais en 2026 :**
- Le rapport Fluke ne va pas dans un dossier PC, il va dans une **base structurée** : `(date, n° série unit, technicien, type test, courant_fuite_max, durée_test, résultat, anomalies)`.
- Un **file watcher** (Python, 50 lignes) surveille le dossier de sortie du Fluke, parse le PDF dès qu'il apparaît, INSERT en base.
- Un **dashboard léger** (Streamlit ou Grafana) affiche : taux de pass/fail par lot fournisseur, dérive du courant de fuite dans le temps, MTBF par variante.
- En cas de réclamation client : *« quel test a été passé sur le SN 124567 ? »* → **3 secondes de requête SQL** au lieu d'une heure d'archéologie de classeur.

C'est exactement ce que je construis dans le home lab actuel : **multimètre SCPI** (OWON XDM1041), **oscilloscope USB scriptable** (Hantek 6022BE), **analyseur logique sigrok**, **caméra micro USB**, et un **agent IA** qui lit tout ça en temps réel et écrit en structuré. La différence avec 2020 : la donnée n'est **plus jamais morte**.

---

## Gap #3 — La spec n'était pas versionnée

**Ce qui s'est passé en 2020 :** le cahier des charges APTE existait dans un **fichier Word** (qui a probablement été perdu depuis). La procédure de test existait sur **papier**. La fiche d'assemblage idem. Aucun versionnement, aucun historique, aucune trace d'évolution.

**Conséquences :**
- Si quelqu'un veut faire un banc similaire dans une autre boîte → il doit tout réinventer.
- Si la procédure évolue (nouveau type d'unit) → impossible de savoir qui a modifié quoi et quand.
- Si quelqu'un veut critiquer la spec → pas de base partagée.

**Ce que je fais en 2026 :**
- **Tout en Git** : spec APTE, procédure de test, schéma du banc, fiche d'assemblage, BOM. Chaque modification = un commit avec une raison.
- **Templates réutilisables** : la méthode APTE elle-même est extraite dans [`apte-toolkit`](https://github.com/enyolanev-bit/apte-toolkit), publique, MIT.
- **Études de cas** : ce repo `banc-test-2020` est exactement ça — la spec rétro-documentée et versionnée, anonymisée, partagée publiquement.

---

## Le fil rouge : 2020 → 2026

| 2020 | 2026 |
|---|---|
| Banc qui **mesure** | Banc qui **mesure ET enregistre en structuré** |
| Rapport PDF dans un dossier PC | Données dans une base interrogeable + dashboard |
| Procédure papier en classeur | Procédure Git, versionnée, exécutée step-by-step par script |
| Fiche d'assemblage manuscrite | `pieces.csv` versionné + scan code-barre auto (en cours) |
| Spec Word perdue | Spec en repo public (`apte-toolkit` + `banc-test-2020`) |
| Banc fixe en atelier | Banc instrumenté + caméra + agent IA qui le pilote |
| Test = action humaine isolée | Test = boucle données → insights → décisions amont (fournisseurs, lots, dérives) |

C'est la **même démarche** — valider un système physique avec rigueur — mais avec la **couche data + IA** qui transforme un outil en système apprenant.

---

## Ce que 20-ans-moi rêvait sans le savoir

Quand je relis le rapport de 2020 avec les yeux de 2026, je vois un jeune qui a fait **80 % du travail correctement** (analyse fonctionnelle solide, conception astucieuse avec l'inverseur 3 positions, intégration récup propre, livraison en prod) et qui **n'avait pas encore les outils mentaux** pour imaginer les 20 % restants (instrumentation data, dashboard, version control, agents IA).

Ces 20 % restants, c'est **exactement le périmètre d'ENYOLAB** aujourd'hui. Ce n'est pas un nouveau projet — c'est la suite naturelle.

> **Le banc de 2020 est encore en production. Le banc de 2026 sera son frère intelligent.**

---

## Ressources

- Repo méthodologie : [`apte-toolkit`](https://github.com/enyolanev-bit/apte-toolkit)
- Repo home lab (ENYOLAB) : *à venir public — en incubation privée pour l'instant*
- Repo agent code-resident `nestor` : *à venir public*
- Repo vision fault detection `argos` : *à venir public*

Si tu lis ça et que tu travailles sur un banc de test atelier (médical, industriel, hardware), j'aimerais bien échanger. Twitter / mail bientôt.
