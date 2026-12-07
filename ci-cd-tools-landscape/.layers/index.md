---
title: "Forges et outils de CI/CD : se repérer et choisir"
description: "Des scripts aux pipelines, les familles d'outils de forge et de CI/CD, et les critères pour choisir une association cohérente."
tags:
  - bit
  - devops
  - ci
difficulty: beginner
duration: 12
requires: "0.8.0"
contract:
  goal: "Situer les outils de forge et de CI/CD, et choisir une association cohérente selon l'existant, les besoins, le coût, l'infrastructure et la sécurité."
  level: discovery
  profile: [newcomer, professional]
  knows: ["ce qu'est un pipeline (ci-cd-why)"]
  subject: [forge, gestion de sources, serveur d'automatisation, pipeline, runner, gestionnaire d'artefacts, FOSS, licence commerciale, auto-hébergé, SaaS]
  delivery: platform
  validated_by: boris
  validated_on: 2026-12-07
---

Une équipe veut lancer les tests de son application Node.js à chaque changement. Elle découvre des dizaines d'outils aux noms proches : GitLab, GitHub Actions, Jenkins, CircleCI… Ce bit range ces outils par famille, montre un même pipeline écrit pour deux d'entre eux, et donne les critères pour choisir une association qui tient.

**Pour qui** : toute personne qui participe au choix des outils, technicienne ou non. Elle sait ce qu'est un pipeline, ce qu'explique [CI/CD : automatiser les tests et la livraison](https://byte-layers.com/fr/bits/ci-cd-why).

> 📅 **Sources vérifiées le 7 décembre 2026** : docs.gitlab.com, docs.github.com, jenkins.io, docs.gitea.com, support.atlassian.com, roadmap.sh, digital.ai.

# Forges et outils de CI/CD : se repérer et choisir

## 1 - Des scripts aux pipelines

L'automatisation des projets ne date pas d'hier. Elle s'est construite en trois temps.

```scene
lesson: assets/ci-cd-tools-landscape.scene.json
step: epoques
```

D'abord, des **scripts** : un fichier qui enchaîne des commandes, que quelqu'un doit penser à lancer. Puis un **serveur d'automatisation** lance ces scripts tout seul, à heure fixe (une tâche planifiée, dite **cron**) ou quand du code arrive ; Jenkins est l'un des premiers. Aujourd'hui, un **serveur CI/CD** exécute des **pipelines** décrits dans un fichier rangé avec le code, déclenchés par un événement ou planifiés.

## 2 - Une famille d'outils par besoin

Chaque étape de la boucle DevOps a ses outils, et chaque famille compte des dizaines de noms.

```scene
lesson: assets/ci-cd-tools-landscape.scene.json
step: jungle
```

Le code vit dans un outil de **gestion de sources** : on l'appelle une **forge**, car elle héberge aussi les tickets et les relectures. La CI/CD construit et teste. Un **gestionnaire d'artefacts** range les versions produites, comme Nexus ou Artifactory. D'autres familles se rattachent chacune à une étape de la boucle : la planification, les conteneurs, l'infrastructure, la surveillance. Deux sont **transverses** et servent à chaque étape : les tests et la sécurité. Personne ne les connaît toutes : on choisit **par besoin**, et des cartes comme la *Periodic Table of DevSecOps Tools* aident à s'y retrouver.

## 3 - Trois familles d'outils de CI/CD

Où tournent les pipelines ? Trois réponses coexistent.

```scene
lesson: assets/ci-cd-tools-landscape.scene.json
step: familles
```

Une **forge avec CI intégrée** héberge le code et exécute ses pipelines : GitLab, GitHub, Gitea ou Bitbucket. Un seul outil, une seule connexion ; Bitbucket s'associe souvent à Jira, l'outil de tickets du même éditeur. Une **CI spécialisée** se branche sur une forge existante : Jenkins s'installe chez soi, CircleCI et Travis CI sont des services en ligne. Les **plateformes cloud**, comme Azure Pipelines ou AWS CodePipeline, sont pratiques quand l'application y est déjà hébergée.

## 4 - Un pipeline dans GitLab CI/CD

Revenons à notre équipe et à son application Node.js : installer les dépendances puis lancer les tests, à chaque changement. On l'écrit pour deux forges très utilisées, GitLab et GitHub, puis pour Jenkins. Node.js n'est qu'un exemple : avec Python, Java ou Go, seules l'image et les commandes changent.

```scene
lesson: assets/ci-cd-tools-landscape.scene.json
step: pipeline-gitlab
```

Dans GitLab, le pipeline s'écrit dans un fichier `.gitlab-ci.yml` à la racine du dépôt. Il contient ici un seul **job**, une tâche nommée `test`. Aucun déclencheur n'est écrit : GitLab lance le pipeline à chaque envoi de code.

La ligne `image` choisit le **conteneur** dans lequel elle tourne : un environnement isolé, préparé à l'avance, qui contient Node.js et rien d'autre ([Pourquoi les conteneurs](https://byte-layers.com/fr/bits/containers-why)). La ligne `script` liste ses commandes. Le job s'exécute sur un **runner** : un programme installé sur une machine, qui prend les jobs en attente et les exécute. GitLab récupère le code pour lui, sans qu'on l'écrive.

## 5 - Le même pipeline dans GitHub Actions

Le même travail, écrit pour un autre outil, garde les mêmes idées sous d'autres mots.

```scene
lesson: assets/ci-cd-tools-landscape.scene.json
step: pipeline-github
```

GitHub Actions lit les fichiers du dossier `.github/workflows/`. Le **déclencheur** s'écrit en tête (`on: push`), le job choisit le type de runner qui l'exécute (`runs-on`) et un conteneur, puis une étape récupère le code avant les mêmes commandes.

Jenkins, l'un des plus anciens outils encore très répandus, écrit le même pipeline dans un `Jenkinsfile` ; il faut le plugin *Docker Pipeline* pour l'exécuter dans un conteneur :

```text
pipeline {
  agent { docker { image 'node:24-bookworm-slim' } }
  stages {
    stage('test') {
      steps {
        sh 'npm ci'
        sh 'npm test'
      }
    }
  }
}
```

Trois syntaxes, une même idée : un déclencheur (écrit ou implicite), un environnement, des commandes.

> ⚖️ **Remarque.** Chaque syntaxe attache le pipeline à son outil : changer d'outil, c'est réécrire tous les pipelines. C'est un coût à peser dès le premier choix.

## 6 - Licence et hébergement

Deux questions séparent les offres : qui a des droits sur le code de l'outil, et où tourne-t-il ?

```scene
lesson: assets/ci-cd-tools-landscape.scene.json
step: choisir
```

Un logiciel **libre** (FOSS, *free and open-source software*) donne le droit de lire, modifier et redistribuer son code. Il est souvent gratuit, mais libre ne veut pas dire gratuit : GitLab publie un cœur libre et vend des fonctions en plus (on parle d'*open core*). Une **licence commerciale** se paie et fixe ce qu'on a le droit de faire. Un outil **auto-hébergé** tourne sur vos machines, et vous l'entretenez ; un service **SaaS** (*software as a service*) tourne chez l'éditeur, vous vous connectez.

La grille classe des **offres**, pas des produits : GitLab existe en version libre (CE) ou commerciale (EE) à installer chez soi, et en SaaS sur gitlab.com ; Jenkins, libre, a une version commerciale pour les entreprises, CloudBees CI.

> ⚖️ **Remarque.** Un SaaS se paie souvent à l'usage, en minutes de calcul ou par utilisateur ; un outil auto-hébergé se paie en machines et en temps d'entretien.

## 7 - Choisir une association cohérente

On choisit selon l'**existant** (où vit déjà le code ?), les besoins, le coût, l'infrastructure et la sécurité (le code peut-il sortir de l'entreprise ?). Notre équipe, par exemple, a son code sur GitLab.com, un SaaS au cœur libre : ses pipelines intégrés sont un choix naturel. Que choisiriez-vous dans ces trois autres cas ?

```quiz
title: "Quelle association ?"
tracksProgress: false
showNotice: false
place: stage
questions:
  - prompt: "Une équipe héberge déjà son code sur GitHub et part de zéro pour la CI/CD. Que choisir en premier ?"
    answers:
      - "Les pipelines intégrés de GitHub, GitHub Actions"
      - "Installer un serveur Jenkins à côté"
      - "Migrer le code vers une plateforme cloud"
    correct: 1
    explanation: "Le code est déjà dans une forge qui sait exécuter des pipelines : un seul outil, rien à brancher ni à entretenir."
  - prompt: "Une banque interdit que son code quitte ses serveurs. Quelle sorte d'outil retenir ?"
    answers:
      - "Un service SaaS"
      - "Un outil installé sur ses propres machines"
    correct: 2
    explanation: "Un outil auto-hébergé tourne sur les machines de la banque : le code ne sort pas. Elle en assure l'entretien."
  - prompt: "Une entreprise a des centaines de jobs Jenkins qui marchent. Une nouvelle équipe arrive. Que lui conseiller ?"
    answers:
      - "Partir de l'existant, et changer seulement si un besoin l'exige"
      - "Tout réécrire dans un autre outil"
    correct: 1
    explanation: "L'existant compte : migrer coûte cher. On change d'outil pour un besoin réel, pas pour la nouveauté."
```

## Récap

- L'automatisation est passée des **scripts** au **serveur d'automatisation**, puis au **serveur CI/CD** et à ses pipelines rangés avec le code.
- Chaque besoin a sa famille d'outils : **forge**, CI/CD, **gestionnaire d'artefacts**, conteneurs, surveillance… On choisit par besoin.
- Trois familles de CI/CD : la **forge avec CI intégrée**, la **CI spécialisée**, la **plateforme cloud**.
- Un pipeline a partout un déclencheur, un environnement et des commandes ; un **runner** l'exécute.
- On classe une offre par sa licence (**libre**, qui n'est pas forcément gratuit, ou **commerciale**) et son hébergement (**auto-hébergé** ou **SaaS**).
- On choisit selon l'existant, les besoins, le coût et la sécurité ; changer d'outil oblige à réécrire les pipelines.

Ce qui s'appuie ensuite sur un pipeline : [Au-delà de la CI/CD : DORA, DevSecOps, IaC et GitOps](https://byte-layers.com/fr/bits/beyond-ci-cd).

> 📖 [GitLab CI/CD](https://docs.gitlab.com/ci/) · [GitHub Actions](https://docs.github.com/en/actions) · [Jenkins Pipeline](https://www.jenkins.io/doc/book/pipeline/) · [Jenkins et Docker](https://www.jenkins.io/doc/book/pipeline/docker/) · [Gitea Actions](https://docs.gitea.com/usage/actions/overview) · [Bitbucket Pipelines](https://support.atlassian.com/bitbucket-cloud/docs/get-started-with-bitbucket-pipelines/) · [Periodic Table of DevSecOps Tools, Digital.ai](https://digital.ai/learn/devsecops-periodic-table/) · [DevOps Roadmap, roadmap.sh](https://roadmap.sh/devops)

```ack
J'ai compris
```
