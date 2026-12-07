"""Scènes 2D (kit plan) du bit « Forges et outils de CI/CD : se repérer et choisir » (courses-devops/ci-cd-tools-landscape).

Exemple propre au bit : une petite application Node.js dont on veut lancer les tests à chaque changement.

Dessin, une sorte = un dessin :
- une époque ou une famille d'outils = un plateau (layer) gris `n` qui porte ses exemples ;
- une forge (où vit le code) = `v` ; un outil de CI/CD = `b` ; un outil d'une autre famille = `g` ;
- ce qu'on veut faire remarquer passe en `y` (jaune) le temps d'un temps.
Kit plan : x vers la droite, y vers le bas, unités de 28 px ; un enfant (in) est relatif au centre du parent.
Largeur visée : 33 unités au plus.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools" / "scenes"))
from paths import outputs
from plan import ent
from scene_kit import L, scene, send, wait, write

# ---------- 1. trois époques
E = [("e-1", "des scripts", "lancés à la main", -11.2,
      "Un **script** enchaîne des commandes. Quelqu'un doit penser à le lancer, sur sa machine."),
     ("e-2", "un serveur d'automatisation", "tâches planifiées ou déclenchées", 0,
      "Un **serveur d'automatisation** lance les scripts pour vous : à heure fixe (une tâche **cron**) ou après un `git push`. Jenkins en est un des premiers."),
     ("e-3", "un serveur CI/CD", "des pipelines décrits dans le dépôt", 11.2,
      "Un **serveur CI/CD** exécute des **pipelines** décrits dans un fichier du dépôt, déclenchés par un événement (un *hook*) ou planifiés.")]
e_ents = [ent(i, "node", (x, 0), (10, 4), "b", title=t, sub=s, detail=d) for i, t, s, x, d in E]
step_e = {
    "id": "epoques", "label": "Trois époques", "title": "Des scripts aux pipelines",
    "body": ["L'automatisation des projets s'est construite en trois temps."],
    "show": ["e-1"],
    "script": [
        wait(700),
        scene(say="D'abord des **scripts**, qu'il faut penser à lancer.", set=[{"id": "e-1", "tone": "y"}]),
        wait(600),
        scene(say="Puis un **serveur d'automatisation** les lance tout seul, à heure fixe ou après un envoi de code.",
              show=["e-2"], link=[L("e-1", "e-2")], set=[{"id": "e-1", "tone": "b"}]),
        wait(600),
        scene(say="Aujourd'hui, un **serveur CI/CD** exécute des **pipelines** écrits dans le dépôt, à côté du code.",
              show=["e-3"], link=[L("e-2", "e-3")]),
        wait(3000),
    ],
}

# ---------- 2. la jungle des outils : le cœur, les familles d'une étape, les transverses
j_ents = [
    ent("j-scm", "node", (-6, -5.6), (10, 3), "v", title="gestion de sources", sub="GitLab, GitHub, Gitea"),
    ent("j-ci", "node", (6, -5.6), (10, 3), "b", title="CI/CD", sub="GitLab CI, Actions, Jenkins"),
    ent("j-step", "layer", (-4.5, 3), (23, 9.5), "n", title="une famille par étape de la boucle"),
    ent("j-plan", "node", (-7.4, -1.4), (7, 2.8), "g", parent="j-step", title="planification", sub="issues, tableaux"),
    ent("j-art", "node", (0, -1.4), (7, 2.8), "g", parent="j-step", title="artefacts", sub="Nexus, Artifactory",
        detail="Un **gestionnaire d'artefacts** range les versions produites (paquets, archives, images) pour qu'on puisse les retrouver et les installer."),
    ent("j-ctr", "node", (7.4, -1.4), (7, 2.8), "g", parent="j-step", title="conteneurs", sub="Docker, Kubernetes"),
    ent("j-iac", "node", (-3.7, 2.3), (7, 2.8), "g", parent="j-step", title="infra as code", sub="Terraform, Ansible"),
    ent("j-obs", "node", (3.7, 2.3), (7, 2.8), "g", parent="j-step", title="surveillance", sub="Prometheus, Grafana"),
    ent("j-tr", "layer", (12.5, 3), (8.5, 9.5), "n", title="transverses",
        detail="Ces familles ne sont pas liées à une étape : elles servent à **chaque étape** de la boucle."),
    ent("j-test", "node", (0, -1.4), (7, 2.8), "i", parent="j-tr", title="tests, qualité", sub="Playwright, Sonar"),
    ent("j-sec", "node", (0, 2.3), (7, 2.8), "i", parent="j-tr", title="sécurité", sub="Trivy, gitleaks"),
]
STEP_FAM = ["j-step", "j-plan", "j-art", "j-ctr", "j-iac", "j-obs"]
step_j = {
    "id": "jungle", "label": "La jungle", "title": "Une famille d'outils par besoin",
    "body": ["Chaque besoin de la boucle a ses outils."],
    "show": ["j-scm", "j-ci"],
    "script": [
        wait(800),
        scene(say="Le code vit dans un outil de **gestion de sources**, la forge.", set=[{"id": "j-scm", "tone": "y"}]),
        wait(600),
        scene(say="La **CI/CD** construit, teste et livre.", set=[{"id": "j-scm", "tone": "v"}, {"id": "j-ci", "tone": "y"}]),
        wait(600),
        scene(say="Autour, une famille par **étape** : planifier, livrer (artefacts), déployer (conteneurs, infrastructure), surveiller.",
              show=STEP_FAM, set=[{"id": "j-ci", "tone": "b"}]),
        wait(700),
        scene(say="D'autres sont **transverses** : les tests et la sécurité servent à chaque étape.", show=["j-tr", "j-test", "j-sec"]),
        wait(700),
        scene(say="Inutile de tout connaître : on choisit **par besoin**.", set=[{"id": "j-art", "tone": "y"}]),
        wait(3000),
    ],
}

# ---------- 3. trois familles de CI/CD
F = [("f-forge", "forge avec CI intégrée", -11, [("GitLab CI/CD", "v"), ("GitHub Actions", "v"), ("Gitea Actions", "v"), ("Bitbucket Pipelines", "v")],
      "La **forge** héberge le code **et** exécute les pipelines : un seul outil, une seule connexion."),
     ("f-spec", "CI spécialisée", 0, [("Jenkins", "b"), ("CircleCI", "b"), ("Travis CI", "b")],
      "Un outil **dédié aux pipelines**, branché sur une forge existante. Jenkins s'installe chez soi ; CircleCI et Travis CI sont des services en ligne."),
     ("f-cloud", "plateforme cloud", 11, [("Azure Pipelines", "b"), ("AWS CodePipeline", "b")],
      "Les pipelines d'un **fournisseur de cloud**, pratiques quand l'application y est déjà hébergée.")]
f_ents = []
for i, title, x, tools, d in F:
    f_ents.append(ent(i, "layer", (x, 0), (10, 16), "n", title=title, detail=d))
    for k, (name, tone) in enumerate(tools):
        f_ents.append(ent(f"{i}-{k}", "node", (0, -4.0 + 3.5 * k), (8.2, 2.4), tone, parent=i, title=name))
step_f = {
    "id": "familles", "label": "Les familles", "title": "Trois familles d'outils de CI/CD",
    "body": ["Où tournent les pipelines ? Trois réponses."],
    "show": [e["id"] for e in f_ents if e["id"].startswith("f-forge")],
    "script": [
        wait(800),
        scene(say="La **forge** exécute elle-même les pipelines du code qu'elle héberge.", set=[{"id": "f-forge", "tone": "y"}]),
        wait(600),
        scene(say="Une **CI spécialisée** se branche sur la forge que vous avez déjà.",
              show=[e["id"] for e in f_ents if e["id"].startswith("f-spec")], set=[{"id": "f-forge", "tone": "n"}]),
        wait(600),
        scene(say="Les **plateformes cloud** ont leurs propres pipelines.",
              show=[e["id"] for e in f_ents if e["id"].startswith("f-cloud")]),
        wait(3000),
    ],
}

# ---------- 4. un même pipeline, deux outils
GL = ["test:", "  image: node:24-bookworm-slim", "  script:", "    - npm ci", "    - npm test"]
GH = ["on: push", "jobs:", "  test:", "    runs-on: ubuntu-latest", "    container: node:24-bookworm-slim",
      "    steps:", "      - uses: actions/checkout@v7", "      - run: npm ci", "      - run: npm test"]
m_ents = [
    ent("m-gl", "node", (0, 0), (12, 3.4), "v", title="GitLab CI/CD", sub=".gitlab-ci.yml"),
    ent("m-gh", "node", (0, 0), (12, 3.4), "v", title="GitHub Actions", sub=".github/workflows/ci.yml"),
    ent("m-run", "node", (0, 6), (9, 2.8), "b", title="runner", sub="exécute le job",
        detail="Un **runner** : un programme installé sur une machine, qui prend les jobs en attente et les exécute."),
]
step_gl = {
    "id": "pipeline-gitlab", "label": "GitLab CI", "title": "Un pipeline dans GitLab CI/CD",
    "body": ["Un job : installer les dépendances, puis lancer les tests, dans un conteneur Node.js."],
    "show": ["m-gl"],
    "widgets": [{"kind": "editor", "title": ".gitlab-ci.yml", "lang": "text", "lines": GL}],
    "script": [
        wait(800),
        {"do": "line", "n": 1},
        scene(say="Un **job** nommé `test`.", set=[{"id": "m-gl", "tone": "y"}]),
        wait(700),
        {"do": "line", "n": 2},
        scene(say="L'**image** du conteneur dans lequel il s'exécute.", set=[{"id": "m-gl", "tone": "v"}]),
        wait(700),
        {"do": "line", "n": 4},
        scene(say="Les **commandes** : installer les dépendances, puis lancer les tests.", set=[{"id": "m-gl", "tone": "y"}]),
        wait(700),
        scene(say="Qui exécute le job ? Un **runner**, un programme installé sur une machine, qui attend du travail.", show=["m-run"],
              link=[L("m-gl", "m-run")], set=[{"id": "m-gl", "tone": "v"}]),
        send(["m-gl", "m-run"], label="job", explain=["Le runner **prend le job**, lance le conteneur et exécute les commandes."]),
        wait(3000),
    ],
}
step_gh = {
    "id": "pipeline-github", "label": "GitHub Actions", "title": "Le même pipeline dans GitHub Actions",
    "body": ["Le même travail, écrit pour un autre outil."],
    "show": ["m-gh"],
    "widgets": [{"kind": "editor", "title": ".github/workflows/ci.yml", "lang": "text", "lines": GH}],
    "script": [
        wait(800),
        scene(say="Le même job : un **déclencheur** écrit, un runner choisi, le code récupéré, puis les **mêmes commandes**.",
              set=[{"id": "m-gh", "tone": "y"}]),
        wait(3000),
    ],
}

# ---------- 6. licence et hébergement
Q = [("q-lib", "logiciel libre", -3.4, [("q-1", "GitLab CE, Jenkins, Gitea"), ("q-2", "Codeberg (Forgejo)")]),
     ("q-com", "licence commerciale", 3.4, [("q-3", "GitLab EE, CloudBees CI"), ("q-4", "gitlab.com, GitHub, CircleCI")])]
q_ents = [ent("q-h1", "node", (-5, -8.4), (10.5, 2.0), "n", title="auto-hébergé", sub="sur vos machines"),
          ent("q-h2", "node", (7, -8.4), (10.5, 2.0), "n", title="SaaS", sub="chez l'éditeur")]
for lid, lt, y, cells in Q:
    q_ents.append(ent(lid, "layer", (1, y), (26, 6), "n", title=lt))
    q_ents += [ent(cid, "node", (-6 + 12 * k, 0.6), (10.5, 2.6), "b", parent=lid, title=ct) for k, (cid, ct) in enumerate(cells)]
q_ents[2]["detail"] = "Un logiciel **libre** donne le droit de lire, modifier et redistribuer son code. Il est souvent gratuit, mais libre ne veut pas dire gratuit."
q_ents[5]["detail"] = "Une **licence commerciale** se paie et fixe ce qu'on a le droit de faire. GitLab vend ainsi des fonctions en plus de son cœur libre (*open core*)."
step_q = {
    "id": "choisir", "label": "Licence, hébergement", "title": "Deux questions pour classer une offre",
    "body": ["Qui a le droit sur le code de l'outil, et où tourne-t-il ?"],
    "show": [e["id"] for e in q_ents],
    "script": [
        wait(800),
        scene(say="Un outil **libre**, installé chez vous : vous l'entretenez.", set=[{"id": "q-1", "tone": "y"}]),
        wait(600),
        scene(say="Un logiciel libre peut aussi être **hébergé** par un tiers : Codeberg fait tourner Forgejo, une forge libre.", set=[{"id": "q-1", "tone": "b"}, {"id": "q-2", "tone": "y"}]),
        wait(600),
        scene(say="Une **licence commerciale**, installée chez vous : vous payez et vous entretenez.", set=[{"id": "q-2", "tone": "b"}, {"id": "q-3", "tone": "y"}]),
        wait(600),
        scene(say="Un **SaaS** commercial : vous payez, l'éditeur fait tourner l'outil.", set=[{"id": "q-3", "tone": "b"}, {"id": "q-4", "tone": "y"}]),
        wait(700),
        scene(say="Un même outil change de case : **GitLab** est libre (CE) ou commercial (EE) chez vous, et SaaS sur gitlab.com ; **Jenkins** a sa version commerciale, CloudBees CI.",
              set=[{"id": "q-1", "tone": "y"}, {"id": "q-3", "tone": "y"}]),
        wait(3500),
    ],
}

lesson = {
    "format": "bl-scenes/0.3", "id": "ci-cd-tools-landscape", "title": "Forges et outils de CI/CD", "lang": "fr", "kit": "plan",
    "legend": [{"tone": "v", "label": "forge"}, {"tone": "b", "label": "CI/CD"}, {"tone": "g", "label": "famille d'une étape"}, {"tone": "i", "label": "transverse"}],
    "entities": e_ents + j_ents + f_ents + m_ents + q_ents,
    "steps": [step_e, step_j, step_f, step_gl, step_gh, step_q],
}
write(lesson, *outputs(HERE, "ci-cd-tools-landscape.scene.json", "ci-cd-tools-landscape"))
