---
title: "Mener une transformation DevOps"
description: "Pourquoi DevOps se pilote comme une transformation : ce qu'elle coûte et rapporte, ses étapes, ses rituels, et comment on la mesure."
tags:
  - bit
  - devops
difficulty: beginner
duration: 12
requires: "0.8.0"
contract:
  goal: "Expliquer pourquoi DevOps se pilote comme une transformation : ce qu'elle coûte et rapporte, ses étapes, ses rituels, et comment on la mesure."
  level: discovery
  profile: [newcomer, professional]
  knows: ["ce qu'est DevOps (devops-culture)"]
  subject: [transformation DevOps, coût de la qualité, coût de la non-qualité, maturité, rituel, SAFe, DORA]
  delivery: platform
  validated_by: boris
  validated_on: 2026-12-07
---

Adopter DevOps change les habitudes de plusieurs équipes à la fois : cela ne se décrète pas, cela se **pilote**. Ce bit montre ce qu'une transformation DevOps coûte et rapporte, par quelles étapes elle passe, quels rendez-vous la font durer, et comment on la mesure.

**Pour qui** : toute personne qui participe à une transformation ou la décide, technicienne ou non. Elle sait ce qu'est DevOps, ce qu'explique [DevOps : une culture avant des outils](https://byte-layers.com/fr/bits/devops-culture).

> 📅 **Sources vérifiées le 7 décembre 2026** : dora.dev, framework.scaledagile.com, devops.games.

# Mener une transformation DevOps

## 1 - Pourquoi une transformation se pilote

Prenons une entreprise de vente en ligne d'une quarantaine de personnes, que nous suivrons tout au long du bit. Comme dans beaucoup d'entreprises, le travail y passe d'équipe en équipe comme un relais : un ticket, une attente, un autre ticket.

```scene
lesson: assets/devops-transformation.scene.json
step: pilotage
```

Rapprocher ces équipes autour d'un **objectif commun** touche à leur organisation, à leurs outils et à leurs habitudes. Personne ne le fait seul, ni en une semaine. C'est pourquoi on parle de **transformation** : un changement qu'on prépare, qu'on découpe en étapes et qu'on mesure, comme un projet.

## 2 - Coût de la qualité, coût de la non-qualité

Pour décider d'une transformation, les chiffres pèsent lourd. Deux coûts s'opposent : le **coût de la qualité**, payé avant (former, automatiser les tests, contrôler), et le **coût de la non-qualité**, payé après (reprises, incidents, clients perdus).

```scene
lesson: assets/devops-transformation.scene.json
step: couts
```

Un défaut trouvé tôt coûte moins cher qu'un défaut trouvé en production.

Pour convaincre la direction de notre entreprise, on chiffre des situations concrètes : la **dépendance à une seule personne**, le temps qu'il faut à un nouvel arrivant pour être autonome (le coût du **turnover**, les départs et arrivées), la **traçabilité** des changements, le partage du savoir avant le passage en exploitation, le nombre de bugs par version.

## 3 - Les phases d'une transformation

Une transformation avance par **paliers**, chacun posé sur le précédent ; chaque palier marque un niveau de **maturité**.

```scene
lesson: assets/devops-transformation.scene.json
step: phases
```

Un niveau de maturité, c'est ce que l'organisation sait faire de façon fiable et répétée. On commence par **évaluer l'existant** : comment livre-t-on, en combien de temps, qu'est-ce qui casse ? Ce point de départ sert ensuite à mesurer ce que la transformation rapporte. Notre entreprise découvre ainsi qu'une livraison prend deux jours de travail manuel. Puis viennent les **premiers automatismes**, là où ils rapportent vite. On élargit ensuite le périmètre, avec des itérations plus nombreuses. Le dernier palier ne se termine pas : on **améliore en continu**, chaque itération corrigeant ce que la précédente a montré.

> ⚖️ **Remarque.** Une transformation commence par **ralentir** : il faut former, écrire les premiers tests, changer des habitudes, et certains résistent au changement. Les gains arrivent après ; il faut l'annoncer pour ne pas tout arrêter au premier palier.

## 4 - Les tests, le filet de la transformation

Notre entreprise de vente en ligne a une application de dix ans, sans aucun test. La changer fait peur : rien ne dit qu'on n'a rien cassé.

```scene
lesson: assets/devops-transformation.scene.json
step: tests
```

Un **test de bout en bout** (*end-to-end*, E2E) joue un parcours complet comme un client, sans connaître le code. Un **test unitaire** vérifie une petite partie du code, isolée ; il s'écrit plus difficilement après coup.

> ⚖️ **Remarque.** Les tests de bout en bout sont lents et parfois fragiles : un changement d'écran peut les casser sans que l'application soit en faute. On en garde peu, sur les parcours qui comptent.

Les tests rendent abordable la **dette technique**, ce code ancien devenu difficile à modifier faute de temps pour l'entretenir : on le change sous leur protection, à l'occasion d'un changement ou par petite part régulière.

Plus loin, le **TDD** (*test-driven development*) écrit le test avant le code, et le **BDD** (*behaviour-driven development*) part d'un scénario décrit avec le métier.

Pour l'application de notre entreprise, quel test écririez-vous en premier ?

```quiz
title: "Par quoi commencer ?"
tracksProgress: false
showNotice: false
place: stage
questions:
  - prompt: "Une application de dix ans n'a aucun test. Par quoi commencer ?"
    answers:
      - "Des tests unitaires sur chaque fonction, avant tout changement"
      - "Des tests de bout en bout sur les parcours qui comptent le plus"
      - "Attendre une réécriture complète"
    correct: 2
    explanation: "Sans existant, les tests de bout en bout couvrent vite ce qui compte pour les clients, sans connaître le code. Les tests unitaires viennent ensuite, au fil des changements."
  - prompt: "Vous devez modifier une partie du code ancien et fragile. Que faire d'abord ?"
    answers:
      - "Modifier vite, puis tester à la main"
      - "Poser des tests sur le comportement actuel, puis modifier"
    correct: 2
    explanation: "Les tests posés avant décrivent ce qui marche aujourd'hui : ils signalent tout de suite ce que la modification casse."
  - prompt: "Écrire d'abord un test qui échoue, puis le code qui le fait passer, c'est…"
    answers:
      - "Le TDD"
      - "Le BDD"
      - "Un test de bout en bout"
    correct: 1
    explanation: "Le TDD (test-driven development) écrit d'abord un test qui échoue, puis le code qui le fait passer. Le BDD écrit lui aussi ses scénarios avant le code, mais il part d'un comportement décrit avec le métier."
```

## 5 - Les rituels qui font durer le changement

Une nouvelle pratique s'oublie vite si rien ne la rappelle. Les **rituels** sont des rendez-vous réguliers qui la font vivre.

```scene
lesson: assets/devops-transformation.scene.json
step: rituels
```

Dans notre entreprise, un point hebdomadaire suit l'avancement, une revue mensuelle regarde les mesures et décide. La **formation** donne à chacun les nouvelles pratiques, et le **retour d'expérience** après un incident cherche la cause, sans coupable. S'ils n'existent pas encore, ces rituels se posent dès le premier palier.

## 6 - S'appuyer sur un cadre ou sur un jeu

Des cadres existent pour organiser le changement. **SAFe** (*Scaled Agile Framework*) applique à l'échelle d'une grande organisation les pratiques agiles et **Lean** (réduire les attentes et les gaspillages), avec plusieurs équipes coordonnées.

```scene
lesson: assets/devops-transformation.scene.json
step: appuis
```

SAFe est lourd quand on n'a que quelques équipes.

Pour faire vivre une transformation sans risque, il existe aussi des **jeux sérieux** (*serious games*) : DevOps Dream, sur devops.games, met un dirigeant aux commandes d'une organisation qui doit livrer mieux.

Cadre ou jeu : que choisiriez-vous ?

```quiz
title: "Quel appui choisir ?"
tracksProgress: false
showNotice: false
place: stage
questions:
  - prompt: "Notre entreprise de vente en ligne, quarante personnes et trois équipes, veut adopter DevOps. SAFe est-il le bon point de départ ?"
    answers:
      - "Oui, c'est le cadre de référence"
      - "Non, il vise la coordination de nombreuses équipes"
    correct: 2
    explanation: "SAFe sert à coordonner beaucoup d'équipes dans une grande organisation. Avec trois équipes, notre entreprise commence par les paliers et les rituels, sans ce cadre."
  - prompt: "Le chiffrage est fait, mais le comité de direction n'a jamais vécu de transformation. Que lui proposer pour qu'il en comprenne les effets ?"
    answers:
      - "Acheter un outil d'automatisation"
      - "Un jeu sérieux, pour vivre les effets d'une transformation"
      - "Recruter une équipe plateforme"
    correct: 2
    explanation: "Le chiffrage convainc ; un jeu sérieux fait vivre les choix et leurs conséquences en quelques heures, sans risque. Les outils et l'organisation viennent après la décision."
```

## 7 - Mesurer la transformation

Notre entreprise veut savoir si ses efforts paient : une transformation se pilote avec des mesures. La référence est **DORA**, un programme de recherche mené aujourd'hui par Google Cloud, qui suit la performance de la livraison logicielle depuis 2014.

```scene
lesson: assets/devops-transformation.scene.json
step: dora
```

DORA propose cinq indicateurs : la **fréquence de déploiement**, le **délai de mise en production** d'un changement (pour notre entreprise, ses deux jours de livraison manuelle en font partie), le **temps de rétablissement après un déploiement raté**, le **taux d'échec des changements** et le **taux de retravail**, la part des déploiements faits en urgence pour corriger un problème visible. Ils servent à suivre une même équipe dans le temps, pas à comparer les équipes entre elles. Ce qu'ils mesurent et comment les lire est expliqué dans [Au-delà de la CI/CD : DORA, DevSecOps, IaC et GitOps](https://byte-layers.com/fr/bits/beyond-ci-cd).

## Récap

- DevOps change les habitudes de plusieurs équipes : il se **pilote** comme une transformation.
- On compare le **coût de la qualité**, payé avant, au **coût de la non-qualité**, payé après, et on chiffre des situations concrètes.
- La transformation avance par **paliers** : évaluer, automatiser ce qui rapporte, élargir, améliorer en continu.
- Les **tests** sont le filet : de bout en bout d'abord sur l'existant, unitaires ensuite.
- Les **rituels** font durer le changement ; un cadre comme SAFe ou un jeu sérieux peuvent aider.
- On mesure avec les indicateurs **DORA**.

Quels outils pour automatiser : [Forges et outils de CI/CD : se repérer et choisir](https://byte-layers.com/fr/bits/ci-cd-tools-landscape).

> 📖 [DORA, les indicateurs de livraison](https://dora.dev/guides/dora-metrics/) · [SAFe](https://framework.scaledagile.com/) · [DevOps Dream, jeu sérieux](https://devops.games/) · [Livre blanc Culture DevOps, vol. 3 : la qualité, OCTO](https://publication.octo.com/fr/telechargement-livre-blanc-culture-devops-vol-3)

```ack
J'ai compris
```
