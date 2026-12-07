# Changelog

Un tag = une version publiée sur byte-layers.com.

## Bits agnostiques — 2026-12-08

Retour de Boris : un bit se lit dans n'importe quelle stack. Phrases qui nommaient le parcours ou la stack, supposaient un geste fait ailleurs ou reprenaient l'exemple d'un autre contenu, réécrites ; « La suite : » remplacé par un lien qui dit son sujet (règle et contrôle `bit-agnostic`, layers-platform#309).

- `beyond-ci-cd` v3
- `ci-cd-tools-landscape` v2
- `devops-culture` v2
- `devops-transformation` v2

## beyond-ci-cd v2 — 2026-12-07

- « La suite du parcours » renvoie au bit `gitlab-architecture`, publié le même jour (courses-git).

## devops-culture, devops-transformation, ci-cd-tools-landscape, beyond-ci-cd v1 ; stacks/devops-intro v1 — 2026-12-07

Étapes 1 et 2 du parcours GitOps J1 (source : tableau blanc du J1 de gitops-lab-2606 ; analyse et contrats dans
`lake/silver/2026-12-06-gitops-j1-gitlab/`, hors dépôt). Contrats validés par Boris le 2026-12-07 ; relecture notée
`layers-content-review` (grille v4) : culture 80,7, transformation 80, outils 83,3, au-delà 90.

- **devops-culture** : le mur entre développement et exploitation, les couches, la boucle DevOps, les acteurs, les
  organisations.
- **devops-transformation** : piloter une transformation, ce qu'elle coûte et rapporte (dépendance, turnover,
  traçabilité, partage, bugs), les phases, les tests, les rituels, les appuis, DORA en aperçu.
- **ci-cd-tools-landscape** : des scripts aux pipelines, les familles d'outils (par étape et transverses), trois
  familles de CI/CD, un même pipeline en GitLab, GitHub Actions et Jenkins, licence et hébergement (la grille classe
  des offres : GitLab CE/EE/gitlab.com, Jenkins/CloudBees CI), choisir.
- **beyond-ci-cd** : DORA, shift-left et DevSecOps, IaC (Terraform pour provisionner, Ansible pour configurer
  serveurs et équipements réseau), GitOps en push puis en pull.
- **stacks/devops-intro** : deux couches, « DevOps » et « La CI/CD et au-delà » (avec `ci-cd-why` de courses-git).
