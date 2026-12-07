---
title: "Au-delà de la CI/CD : DORA, DevSecOps, IaC et GitOps"
description: "Ce que mesurent les indicateurs DORA, et ce que DevSecOps, l'infrastructure as code et GitOps ajoutent à un pipeline CI/CD."
tags:
  - bit
  - devops
  - ci
difficulty: beginner
duration: 14
requires: "0.8.0"
contract:
  goal: "Expliquer ce que mesurent les indicateurs DORA, et ce que DevSecOps, l'infrastructure as code et GitOps ajoutent au-delà d'un pipeline CI/CD."
  level: beginner
  profile: [newcomer, professional]
  knows: ["ce que fait un pipeline CI/CD (ci-cd-why)"]
  subject: [DORA, fréquence de déploiement, délai de mise en production, taux d'échec des changements, temps de rétablissement, DevSecOps, shift-left, infrastructure as code, GitOps, push, pull]
  delivery: platform
  validated_by: boris
  validated_on: 2026-12-07
---

Votre équipe a un pipeline : chaque changement est testé, puis déployé. Et ensuite ? Ce bit présente quatre idées qui s'appuient sur ce pipeline : mesurer la livraison avec **DORA**, y mettre la sécurité avec **DevSecOps**, décrire les serveurs dans des fichiers avec l'**infrastructure as code**, et laisser le dépôt Git faire foi avec **GitOps**. Chacune mérite son propre parcours ; ici, on en donne une vue d'ensemble.

**Pour qui** : toute personne qui sait ce que fait un pipeline CI/CD, ce qu'explique [CI/CD : automatiser les tests et la livraison](https://byte-layers.com/fr/bits/ci-cd-why).

> 📅 **Sources vérifiées le 7 décembre 2026** : dora.dev, opengitops.dev, developer.hashicorp.com, docs.ansible.com.

# Au-delà de la CI/CD : DORA, DevSecOps, IaC et GitOps

## 1 - DORA : mesurer la livraison

Prenons une boutique en ligne qui déploie avec un pipeline. Livre-t-elle bien ? **DORA**, un programme de recherche mené aujourd'hui par Google Cloud, étudie cette question depuis 2014 et propose cinq indicateurs.

```scene
lesson: assets/beyond-ci-cd.scene.json
step: dora
```

Trois mesurent le **débit** : la **fréquence de déploiement**, le **délai de mise en production** d'un changement et le **temps de rétablissement** après un déploiement raté ; ce dernier compte dans le débit, car tant que le service est cassé, la boutique ne livre plus rien d'autre. Deux mesurent l'**instabilité** : le **taux d'échec des changements**, la part des déploiements qui demandent une correction immédiate, et le **taux de retravail**, la part des déploiements non prévus, faits pour corriger un problème visible.

## 2 - Lire les indicateurs sans se tromper

Ces indicateurs servent à **s'améliorer**, pas à classer. Trois pièges reviennent :

- en faire des **objectifs** : une équipe qui doit « déployer plus » découpera ses déploiements sans rien améliorer ;
- **comparer** les équipes entre elles : chacune a son contexte ;
- les lire **isolément** : déployer plus souvent n'a de sens que si l'instabilité ne monte pas.

On les suit **dans le temps**, pour la même équipe.

Le pipeline agit sur chacun. Lequel bouge ici ?

```quiz
title: "Quelle pratique, quel indicateur ?"
tracksProgress: false
showNotice: false
place: stage
questions:
  - prompt: "Les tests automatiques du pipeline bloquent les changements qui cassent l'application. Quel indicateur doit baisser ?"
    answers:
      - "La fréquence de déploiement"
      - "Le taux d'échec des changements"
      - "Le délai de mise en production"
    correct: 2
    explanation: "Moins de changements cassés arrivent en production, donc moins demandent une correction immédiate."
  - prompt: "Le déploiement, autrefois manuel et long, devient un bouton dans le pipeline. Quel indicateur doit s'améliorer en premier ?"
    answers:
      - "Le délai de mise en production"
      - "Le taux de retravail"
    correct: 1
    explanation: "Un changement prêt n'attend plus une installation manuelle : il arrive plus vite en production."
  - prompt: "La direction fixe l'objectif « dix déploiements par jour » à chaque équipe. Qu'en penser ?"
    answers:
      - "C'est la bonne façon d'utiliser DORA"
      - "C'est un piège : l'indicateur devient un objectif et perd son sens"
    correct: 2
    explanation: "Un indicateur transformé en objectif se contourne. DORA sert à suivre une équipe dans le temps, pas à fixer des quotas."
```

## 3 - DevSecOps : la sécurité au plus tôt

Dans beaucoup d'équipes, et longtemps dans notre boutique, la sécurité passe **à la fin** : un audit juste avant la production. Ce qu'il trouve oblige à tout reprendre.

```scene
lesson: assets/beyond-ci-cd.scene.json
step: shift-left
```

**DevSecOps** ajoute la sécurité (*Sec*) à DevOps : des contrôles s'ajoutent au fil du pipeline. On parle de **shift-left**, décaler vers la gauche du schéma, c'est-à-dire plus tôt. Le pipeline cherche les secrets oubliés dans le code, les failles connues des bibliothèques (**SCA**, *software composition analysis*), celles de l'**image** construite (le paquet qui contient l'application et tout ce qu'il lui faut pour tourner) et les erreurs dangereuses du code écrit (**SAST**, *static application security testing*).

> ⚖️ **Remarque.** Chaque contrôle allonge le pipeline et signale parfois une fausse alerte. On commence par des contrôles informatifs, puis on rend bloquants ceux dont on a appris à trier les alertes. La pratique est détaillée dans [SAST, SCA, secrets, épinglage : sécuriser la chaîne logicielle](https://byte-layers.com/fr/bits/sast-sca-secrets).

## 4 - L'infrastructure as code

Les serveurs aussi peuvent s'écrire. Avec l'**infrastructure as code** (IaC), on ne les installe plus à la main : on les décrit dans des fichiers rangés dans le dépôt Git.

```scene
lesson: assets/beyond-ci-cd.scene.json
step: iac
```

Deux familles d'outils se complètent. Le **provisionnement** crée l'infrastructure : **Terraform** crée des machines, des réseaux ou des bases de données chez un fournisseur. La **gestion de configuration** règle ce qui existe : **Ansible** installe et configure les logiciels des serveurs, et aussi des équipements réseau comme les switchs et les pare-feu.

Pour changer l'infrastructure de la boutique, on change un fichier : le changement passe par une relecture et par le pipeline, comme du code. On sait qui a changé quoi, et on peut refaire le même environnement à l'identique.

> ⚖️ **Remarque.** L'IaC a ses contraintes : Terraform garde un **état** de ce qu'il a créé, qu'il faut stocker et protéger, et une modification faite à la main fait dériver la réalité du fichier. La frontière entre les deux outils est floue : Ansible sait aussi créer des machines, Terraform sait un peu configurer.

## 5 - GitOps : le dépôt fait foi

**GitOps** pousse l'idée plus loin : le dépôt Git décrit **tout** ce qui doit tourner, et l'environnement doit lui ressembler. Pour la boutique, cet environnement est un cluster **Kubernetes** : un ensemble de machines qui fait tourner des conteneurs, ces environnements isolés qui contiennent chacun une partie de l'application. Deux façons d'y arriver.

```scene
lesson: assets/beyond-ci-cd.scene.json
step: gitops
```

En **push**, le pipeline pousse la nouvelle version dans l'environnement : il doit détenir des accès à la production, et une modification faite à la main passe inaperçue jusqu'au déploiement suivant. En **pull**, un agent installé dans l'environnement, comme **Argo CD** ou **Flux**, tire l'état voulu depuis le dépôt et corrige tout écart. Il faut en revanche faire tourner et surveiller cet agent.

Le projet OpenGitOps résume GitOps en quatre principes : un état **déclaré**, **versionné** et immuable, **tiré** automatiquement, et **réconcilié** en continu. Au sens strict, seul le pull est donc du GitOps ; le push, très répandu, en garde l'idée du dépôt qui fait foi.

Ansible connaît les deux modes : lancé par un pipeline, il pousse ; avec `ansible-pull`, chaque machine tire sa configuration du dépôt. Sur Kubernetes : [Le fichier fait foi](https://byte-layers.com/fr/bits/file-is-the-source).

## Récap

- **DORA** mesure la livraison avec cinq indicateurs : trois de **débit** (fréquence de déploiement, délai de mise en production, temps de rétablissement), deux d'**instabilité** (taux d'échec des changements, taux de retravail).
- On les suit **ensemble**, dans le temps, pour s'améliorer ; jamais comme des objectifs ou un classement.
- **DevSecOps** ajoute des contrôles de sécurité tout au long du pipeline, au plus tôt : c'est le **shift-left**.
- L'**infrastructure as code** décrit l'infrastructure dans des fichiers versionnés : Terraform la **crée** (provisionnement), Ansible la **configure**, serveurs et équipements réseau.
- **GitOps** fait du dépôt la référence : en **push**, le pipeline déploie ; en **pull**, au sens strict d'OpenGitOps, un agent tire l'état voulu et corrige les écarts.

La suite du parcours : [Les briques d'une instance GitLab](https://byte-layers.com/fr/bits/gitlab-architecture), l'architecture de GitLab et de ses runners.

> 📖 [DORA, les indicateurs de livraison](https://dora.dev/guides/dora-metrics/) · [Les principes OpenGitOps](https://opengitops.dev/) · [Terraform](https://developer.hashicorp.com/terraform/intro) · [Ansible](https://docs.ansible.com/ansible/latest/getting_started/introduction.html) · [Argo CD](https://argo-cd.readthedocs.io/) · [Flux](https://fluxcd.io/flux/)

```ack
J'ai compris
```
