# 00 — Le problème : deux bancs séparés

## L'atelier en 2020

L'atelier de prémontage de l'entreprise commanditaire assemble des **équipements professionnels lourds** (~250 kg pour la partie principale, ~50 kg pour le module satellite) qui arrivent en pièces détachées depuis l'usine du fabricant (importation containerisée).

Chaque équipement assemblé doit passer **deux validations obligatoires** avant expédition au client final :

1. **Validation pneumatique + eau** — vérifier l'absence de fuites d'air et d'eau, le fonctionnement de chaque instrument moteur, la réponse du circuit de spray, la purge propre.
2. **Validation électrique** — mesurer les courants de fuite (avec un instrument type Fluke), vérifier l'isolation, valider le fonctionnement du clavier de commande et de la pédale.

## Pourquoi c'était lent : la friction physique

Les **deux bancs étaient physiquement séparés** :

- Banc 1 pneumatique : un côté de l'atelier (besoin du compresseur, des bouteilles d'eau, des raccords spécifiques).
- Banc 2 électrique : autre côté (besoin du Fluke, du PC, de la prise 230 V dédiée).

Pour un test complet, le technicien devait :

1. Brancher l'équipement au banc 1, dérouler la procédure pneumatique.
2. **Débrancher**, déplacer l'équipement (250 kg + 50 kg = pas léger), rebrancher au banc 2.
3. Dérouler la procédure électrique.

Coût : **3 h 50 par unit** (mesure de référence). Et surtout : à chaque changement de banc, **perte de contexte mental** → oublis d'étapes → reprises → frustration.

## Les chiffres

- Temps moyen par test complet : **3 h 50**
- Nombre d'units traités par an : **~450** (chiffre interne — anonymisé)
- Temps total annuel mobilisé sur les tests : **~1 700 h**
- Manipulations entre bancs par test : **2** (déplacement + 2 séries de branchements/débranchements)

## La frustration côté technicien

Verbatim recueilli pendant l'analyse de l'existant :

> *« Quand on passe du pneumatique à l'électrique, on est plus dedans. On rate des étapes. On revient dessus. Et le client à l'autre bout n'a rien à voir avec ça. »*

C'est exactement le genre de signal qu'une bonne analyse fonctionnelle (méthode **APTE**) traduit en **fonctions services** mesurables. Voir [`01-apte.md`](01-apte.md).
