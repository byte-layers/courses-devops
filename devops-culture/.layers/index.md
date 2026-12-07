---
title: "DevOps : une culture avant des outils"
description: "Ce qu'est DevOps, ce qu'il n'est pas, et comment une organisation répartit le travail entre développement et exploitation."
tags:
  - bit
  - devops
difficulty: beginner
duration: 12
requires: "0.8.0"
contract:
  goal: "Expliquer ce qu'est DevOps, ce qu'il n'est pas, et comment une organisation répartit le travail entre développement et exploitation."
  level: discovery
  profile: [newcomer, professional]
  knows: []
  subject: [DevOps, dev, ops, culture, automatisation, boucle DevOps, équipe transverse, équipe plateforme]
  delivery: platform
  validated_by: boris
  validated_on: 2026-12-07
---

Dans beaucoup d'entreprises, ceux qui écrivent une application et ceux qui la font tourner travaillent chacun de leur côté. **DevOps** est la démarche qui les fait travailler ensemble, du code jusqu'aux clients. Ce bit explique ce qu'elle change, qui elle concerne, comment on organise les équipes, et ce qu'elle n'est pas.

**Pour qui** : toute personne qui travaille autour d'une application, technicienne ou non. Aucun prérequis.

> 📅 **Définitions vérifiées le 7 décembre 2026** sur les sites de Red Hat et d'AWS.

# DevOps : une culture avant des outils

## 1 - Le mur entre développement et exploitation

Prenons une application de réservation en ligne. Le **développement** (*dev*) écrit son code et veut livrer vite de nouvelles fonctionnalités. L'**exploitation** (*ops*, pour *operations*) l'installe sur les serveurs et veut qu'elle ne tombe jamais.

```scene
lesson: assets/devops-culture.scene.json
step: mur
```

Ces deux objectifs s'opposent. Le développement « passe la version par-dessus le mur », l'exploitation la découvre en **production**, l'application réelle des clients. Au premier incident, chacun accuse l'autre. Souvent, on finit par livrer **moins souvent**, et chaque livraison fait peur.

## 2 - Une culture, des pratiques, des outils

Le mot **DevOps** colle *dev* et *ops*. Red Hat le définit comme un ensemble de pratiques qui réunit développement et exploitation pour livrer plus vite et plus sûrement ; AWS, comme une combinaison de **philosophies culturelles**, de pratiques et d'outils.

```scene
lesson: assets/devops-culture.scene.json
step: couches
```

L'ordre compte. D'abord une **culture** : un objectif commun, le service rendu aux clients, et des incidents qu'on analyse ensemble au lieu de chercher un coupable. Puis des **pratiques** : automatiser, mesurer, partager. Les **outils** viennent en dernier, au service des pratiques.

## 3 - La boucle DevOps

DevOps se dessine souvent en **boucle**, parfois en forme de huit couché, le signe de l'infini. Elle enchaîne huit étapes de la vie d'un changement : **planifier**, **coder**, **construire** (assembler le code en une application qui s'exécute), **tester**, **livrer** (produire une version prête à installer), **déployer** (l'installer en production), **exploiter** et **surveiller**.

```scene
lesson: assets/devops-culture.scene.json
step: boucle
```

Pour notre application de réservation, un tour peut durer quelques jours : on ajoute le paiement en plusieurs fois, on le livre, puis on regarde s'il est utilisé. Ce que l'exploitation observe en surveillant (erreurs, lenteurs, usage) devient l'entrée du tour suivant. On parle d'**amélioration continue** : des tours courts, dont chacun profite de ce que le précédent a appris. DevOps touche donc tout le cycle de vie d'une application, pas seulement sa mise en ligne.

## 4 - Les acteurs : qui est concerné ?

DevOps ne concerne pas que les développeurs et les administrateurs systèmes (*sysops*). Les **testeurs** vérifient la qualité, la **sécurité** protège l'application et ses données, le **métier** et le responsable produit décident de ce qui a de la valeur, le **support** remonte ce que vivent les clients.

```scene
lesson: assets/devops-culture.scene.json
step: acteurs
```

Chacun intervient sur la boucle, et chacun gagne à voir les autres travailler. Pour vérifier ce que vous en retenez, rattachez chaque situation à son acteur de l'application de réservation.

```quiz
title: "Qui intervient ?"
tracksProgress: false
showNotice: false
place: stage
questions:
  - prompt: "Choisir la fonctionnalité qui apportera le plus aux clients ce trimestre."
    answers:
      - "Le développement"
      - "Le responsable produit, avec le métier"
      - "L'exploitation"
    correct: 2
    explanation: "Décider de ce qui a de la valeur revient au responsable produit, avec le métier. Les autres acteurs disent ce que cela coûte et ce qui est faisable."
  - prompt: "Être alerté en pleine nuit parce que l'application ne répond plus."
    answers:
      - "L'exploitation"
      - "Les testeurs"
      - "Le métier"
    correct: 1
    explanation: "L'exploitation surveille la production. Dans une équipe DevOps, les développeurs participent souvent à cette astreinte (être joignable en dehors des heures de travail) : ils voient ainsi ce que leur code produit."
  - prompt: "Vérifier qu'aucun mot de passe n'est écrit dans le code avant une livraison."
    answers:
      - "Le support"
      - "Le développement seul"
      - "La sécurité, avec un contrôle automatique"
    correct: 3
    explanation: "La sécurité définit le contrôle, et l'automatisation le fait à chaque changement. On parle de DevSecOps quand la sécurité entre ainsi dans la boucle."
```

## 5 - Organiser les équipes selon la taille

Faut-il une seule équipe qui sait tout faire ? Cela dépend de la taille de l'organisation.

```scene
lesson: assets/devops-culture.scene.json
step: organisations
```

Une **équipe transverse**, qui réunit toutes les compétences du code à la production, fonctionne bien dans une PME, chez un éditeur de logiciel en ligne ou avec une infrastructure entièrement gérée par un fournisseur de cloud. L'application de réservation, avec une dizaine de personnes, entre dans ce cas.

Dans une grande structure, cette équipe est difficile à généraliser : il faudrait réorganiser des centaines de personnes, et certaines compétences rares, comme la sécurité ou le réseau, ne peuvent pas être présentes dans chaque équipe. On garde donc l'organisation **agile** existante (des équipes qui livrent par cycles courts) et on élargit le périmètre de l'exploitation : elle automatise et accompagne les équipes, au lieu de seulement installer. Souvent, une **équipe plateforme** fournit à toutes les équipes les outils communs, dont les **pipelines**, ces chaînes automatiques qui testent et livrent le code.

## 6 - Ce que DevOps n'est pas

Trois idées reçues reviennent souvent. DevOps serait un **poste** : on recrute « un DevOps » et le problème est réglé. Ce serait un **outil** qu'on achète. Ce serait la **CI/CD**, l'automatisation des tests et des livraisons, et rien d'autre.

Testez-vous sur ces trois idées.

```quiz
title: "Vrai ou faux ?"
tracksProgress: false
showNotice: false
place: stage
questions:
  - prompt: "Recruter un ingénieur DevOps suffit à rendre une organisation DevOps."
    answers:
      - "Vrai"
      - "Faux"
    correct: 2
    explanation: "Faux. Un spécialiste peut outiller et accompagner, mais si le développement et l'exploitation gardent des objectifs opposés, le mur reste."
  - prompt: "Mettre en place un pipeline CI/CD, c'est faire du DevOps."
    answers:
      - "Vrai, c'est la même chose"
      - "C'est une partie de DevOps, pas tout"
    correct: 2
    explanation: "La CI/CD automatise la boucle, ce qui est central. Mais DevOps comprend aussi la culture commune, la mesure et le partage."
  - prompt: "Dans une grande entreprise, on peut faire du DevOps sans réunir tout le monde dans des équipes transverses."
    answers:
      - "Vrai"
      - "Faux"
    correct: 1
    explanation: "Vrai. Une équipe plateforme et une exploitation au périmètre élargi rapprochent les équipes sans tout réorganiser."
```

## Récap

- **DevOps** fait travailler ensemble le développement et l'exploitation, autour d'un objectif commun : le service rendu aux clients.
- Il se construit dans l'ordre : une **culture**, des **pratiques**, puis des **outils**.
- La **boucle** va du besoin à la surveillance, et ce qu'on observe nourrit le tour suivant.
- Dev, ops, tests, sécurité, métier et support sont tous concernés.
- L'organisation dépend de la taille : équipe transverse dans une petite structure, équipe plateforme et exploitation élargie dans une grande.
- DevOps n'est ni un poste, ni un outil, ni la seule CI/CD.

Pour aller plus loin : [Mener une transformation DevOps](https://byte-layers.com/fr/bits/devops-transformation).

> 📖 [Understanding DevOps, Red Hat](https://www.redhat.com/en/topics/devops) · [What is DevOps?, AWS](https://aws.amazon.com/devops/what-is-devops/) · [Livre blanc Culture DevOps, vol. 1, OCTO](https://publication.octo.com/fr/telechargement-livre-blanc-culture-devops-vol-1) · [À la découverte du DevOps, bande dessinée, OCTO](https://publication.octo.com/fr/telechargement-livre-blanc-decouverte-devops)

```ack
J'ai compris
```
