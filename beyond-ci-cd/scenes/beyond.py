"""Scènes 2D (kit plan) du bit « Au-delà de la CI/CD : DORA, DevSecOps, IaC et GitOps » (courses-devops/beyond-ci-cd).

Exemple propre au bit : une boutique en ligne dont le pipeline teste et déploie déjà chaque changement.

Dessin, une sorte = un dessin :
- le dépôt Git, ce qui est écrit et versionné = `v` ; le pipeline et les indicateurs de débit = `b` ;
- un indicateur d'instabilité ou ce qui dérive = `r` ; un contrôle de sécurité = `i` ;
- un serveur, l'infrastructure ou l'application qui tourne = `g` ;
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

# ---------- 1. DORA : cinq indicateurs
d_ents = [
    ent("d-t", "layer", (-8.5, 0), (15, 13), "n", title="débit", sub="livre-t-on vite ?"),
    ent("d-t1", "node", (0, -1.8), (12.5, 2.4), "b", parent="d-t", title="fréquence de déploiement",
        detail="Combien de fois on déploie en production, par jour, par semaine ou par mois."),
    ent("d-t2", "node", (0, 1.2), (12.5, 2.4), "b", parent="d-t", title="délai de mise en production",
        detail="Le temps entre l'enregistrement d'un changement (le *commit*) et son arrivée en production."),
    ent("d-t3", "node", (0, 4.2), (12.5, 2.4), "b", parent="d-t", title="temps de rétablissement",
        detail="Le temps pour revenir à un service normal après un déploiement qui a cassé quelque chose."),
    ent("d-i", "layer", (8.5, 0), (15, 13), "n", title="instabilité", sub="livre-t-on sans casser ?"),
    ent("d-i1", "node", (0, -1.8), (12.5, 2.4), "r", parent="d-i", title="taux d'échec des changements",
        detail="La part des déploiements qui demandent une correction immédiate : retour arrière, correctif urgent."),
    ent("d-i2", "node", (0, 1.2), (12.5, 2.4), "r", parent="d-i", title="taux de retravail",
        detail="La part des déploiements non prévus, faits pour corriger un problème visible par les utilisateurs."),
]
step_d = {
    "id": "dora", "label": "DORA", "title": "Cinq indicateurs de livraison",
    "body": ["DORA mesure la livraison avec deux familles d'indicateurs."],
    "show": ["d-t", "d-t1", "d-t2", "d-t3"],
    "script": [
        wait(800),
        scene(say="Le **débit** : livre-t-on souvent, et vite ?", set=[{"id": "d-t", "tone": "y"}]),
        wait(600),
        scene(say="Et quand cela casse, se **rétablit**-on vite ?", set=[{"id": "d-t", "tone": "n"}, {"id": "d-t3", "tone": "y"}]),
        wait(600),
        scene(say="L'**instabilité** : combien de livraisons cassent, ou obligent à reprendre ?",
              show=["d-i", "d-i1", "d-i2"], set=[{"id": "d-t3", "tone": "b"}]),
        wait(600),
        scene(say="Les cinq se lisent **ensemble** : aller vite sans casser.", set=[{"id": "d-t", "tone": "y"}, {"id": "d-i", "tone": "y"}]),
        wait(3000),
    ],
}

# ---------- 3. DevSecOps : la sécurité au plus tôt
SX = [-13, -6.5, 0, 6.5, 13]
STAGES = [("s-code", "coder"), ("s-build", "construire"), ("s-test", "tester"), ("s-dep", "déployer"), ("s-prod", "production")]
s_ents = [ent(i, "node", (SX[k], -2), (5.6, 2.6), "n" if i == "s-prod" else "b", title=t) for k, (i, t) in enumerate(STAGES)]
s_ents.append(ent("s-audit", "node", (13, 3), (5.6, 2.6), "i", title="audit", sub="à la fin",
                  detail="Un **audit de sécurité** juste avant la production : tout ce qu'il trouve oblige à revenir en arrière."))
CHECKS = [("s-c1", "secrets", -13, "s-code", "Un mot de passe ou une clé oubliés dans le code."),
          ("s-c2", "dépendances", -6.5, "s-build", "Les bibliothèques utilisées ont-elles des failles connues ? (**SCA**)"),
          ("s-c4", "image", 0, "s-build", "L'image construite, le paquet qui contient l'application et tout ce qu'il lui faut, embarque-t-elle des failles ?"),
          ("s-c3", "analyse du code", 6.5, "s-test", "Le code écrit contient-il des erreurs dangereuses ? (**SAST**)")]
s_ents += [ent(i, "node", (x, 3), (5.6, 2.6), "i", title=t, detail=d) for i, t, x, _, d in CHECKS]
step_s = {
    "id": "shift-left", "label": "DevSecOps", "title": "La sécurité, au plus tôt",
    "body": ["La sécurité quitte la fin du parcours pour en suivre chaque étape."],
    "show": [s[0] for s in STAGES] + ["s-audit"],
    "links": [L(STAGES[k][0], STAGES[k + 1][0]) for k in range(4)] + [L("s-audit", "s-prod")],
    "script": [
        wait(800),
        scene(say="Souvent, la sécurité vient **à la fin** : un audit juste avant la production.", set=[{"id": "s-audit", "tone": "y"}]),
        wait(700),
        scene(say="Une faille trouvée là oblige à **tout reprendre** depuis le code.", set=[{"id": "s-prod", "tone": "r"}]),
        wait(700),
        scene(say="DevSecOps la **décale vers la gauche** : un contrôle à chaque étape du pipeline.", ms=1000,
              hide=["s-audit"], unlink=[{"from": "s-audit", "to": "s-prod"}], show=[c[0] for c in CHECKS],
              link=[L(c[0], c[3]) for c in CHECKS], set=[{"id": "s-prod", "tone": "n"}]),
        wait(700),
        scene(say="Un problème trouvé tôt se corrige **vite et pour pas cher**.", set=[{"id": "s-c1", "tone": "y"}]),
        wait(3000),
    ],
}

# ---------- 4. l'infrastructure as code : créer, puis configurer
i_ents = [
    ent("i-file", "node", (-12, -4.5), (7.5, 3), "v", title="main.tf", sub="Terraform : créer",
        detail="Un fichier **Terraform** décrit les machines, réseaux ou bases de données à créer chez un fournisseur."),
    ent("i-play", "node", (-12, 4.5), (7.5, 3), "v", title="site.yml", sub="Ansible : configurer",
        detail="Un **playbook Ansible** décrit la configuration voulue : logiciels installés, fichiers, services, réglages d'un équipement réseau."),
    ent("i-pipe", "node", (-1, 0), (7, 3), "b", title="pipeline", sub="applique les fichiers"),
    ent("i-s1", "node", (11, -4.4), (7.5, 2.6), "g", title="serveur web 1"),
    ent("i-s2", "node", (11, -0.8), (7.5, 2.6), "g", title="serveur web 2"),
    ent("i-net", "node", (11, 4.6), (7.5, 2.8), "g", title="switch, pare-feu", sub="équipements réseau"),
]
step_i = {
    "id": "iac", "label": "IaC", "title": "L'infrastructure décrite dans des fichiers",
    "body": ["Créer les serveurs, puis les configurer : deux fichiers, deux outils."],
    "show": ["i-file", "i-pipe", "i-s1"],
    "links": [L("i-file", "i-pipe"), L("i-pipe", "i-s1")],
    "script": [
        wait(700),
        send(["i-file", "i-pipe", "i-s1"], label="créer", explain=[
            "Le fichier Terraform décrit **un serveur web** ; le pipeline le lit.",
            "Terraform **crée** le serveur décrit : c'est le **provisionnement**."]),
        scene(say="La boutique a besoin de deux serveurs : on **change le fichier**, pas les machines.",
              set=[{"id": "i-file", "tone": "y", "sub": "Terraform : deux serveurs"}]),
        scene(say="Terraform ajoute le **deuxième serveur**, identique au premier.", show=["i-s2"],
              link=[L("i-pipe", "i-s2")], set=[{"id": "i-file", "tone": "v"}]),
        wait(700),
        scene(say="Les serveurs existent, mais sont vides. Un **playbook Ansible** décrit leur configuration.",
              show=["i-play"], link=[L("i-play", "i-pipe")], set=[{"id": "i-s1", "sub": "vide"}, {"id": "i-s2", "sub": "vide"}]),
        send(["i-play", "i-pipe", "i-s1"], label="configurer", explain=[
            "Le pipeline lance Ansible…", "…qui installe et règle le serveur web : c'est la **gestion de configuration**."]),
        scene(say="Ansible configure aussi les **équipements réseau** : switchs, pare-feu.", show=["i-net"],
              link=[L("i-pipe", "i-net")], set=[{"id": "i-s1", "sub": "configuré"}, {"id": "i-s2", "sub": "configuré"}]),
        send(["i-pipe", "i-net"], label="configurer", explain=["Les règles du pare-feu sont écrites dans le dépôt, relues et rejouables."]),
        wait(3000),
    ],
}

# ---------- 5. GitOps : push ou pull
g_ents = [
    ent("g-repo", "node", (-11.5, 0), (8, 3.2), "v", title="dépôt Git", sub="l'état voulu",
        detail="Le dépôt **fait foi** : il décrit ce qui doit tourner. Tout changement passe par lui."),
    ent("g-pipe", "node", (-1, -4.5), (6.5, 2.6), "b", title="pipeline"),
    ent("g-cl", "layer", (10, 0.5), (12, 13), "n", title="environnement", sub="ex. un cluster Kubernetes"),
    ent("g-app", "node", (0, -2), (9, 2.6), "g", parent="g-cl", title="application"),
    ent("g-agent", "node", (0, 3.4), (9, 2.6), "b", parent="g-cl", title="agent GitOps", sub="Argo CD, Flux",
        detail="Un **agent** installé dans l'environnement : il compare sans cesse ce qui tourne au dépôt, et corrige l'écart."),
]
step_g = {
    "id": "gitops", "label": "GitOps", "title": "Le dépôt fait foi : push ou pull",
    "body": ["Deux façons d'amener l'état du dépôt dans l'environnement."],
    "show": ["g-repo", "g-pipe", "g-cl", "g-app"],
    "links": [L("g-repo", "g-pipe"), L("g-pipe", "g-app")],
    "script": [
        wait(700),
        send(["g-repo", "g-pipe", "g-app"], label="déployer", explain=[
            "**Push** : un changement arrive dans le dépôt, le pipeline démarre.",
            "Le pipeline **pousse** la nouvelle version dans l'environnement : il doit y avoir accès."]),
        scene(say="Quelqu'un modifie l'application **à la main** : en push, rien ne le voit avant le prochain déploiement.",
              set=[{"id": "g-app", "tone": "r", "sub": "écart"}]),
        wait(800),
        scene(say="**Pull** : plus de pipeline qui entre ; un agent vit **dans** l'environnement.", ms=900,
              hide=["g-pipe"], unlink=[{"from": "g-repo", "to": "g-pipe"}, {"from": "g-pipe", "to": "g-app"}],
              show=["g-agent"], link=[L("g-agent", "g-repo"), L("g-agent", "g-app")], set=[{"id": "g-app", "tone": "g", "sub": "conforme au dépôt"}]),
        send(["g-agent", "g-repo"], label="lire", explain=["L'agent **tire** l'état voulu depuis le dépôt."]),
        send(["g-agent", "g-app"], label="appliquer", explain=["Il l'applique à l'application."]),
        scene(say="Quelqu'un modifie l'application **à la main** : elle s'écarte du dépôt.",
              set=[{"id": "g-app", "tone": "r", "sub": "écart"}]),
        wait(700),
        scene(say="L'agent voit l'écart et **remet** l'état du dépôt.", set=[{"id": "g-app", "tone": "g", "sub": "conforme au dépôt"}]),
        wait(3000),
    ],
}

lesson = {
    "format": "bl-scenes/0.3", "id": "beyond-ci-cd", "title": "Au-delà de la CI/CD", "lang": "fr", "kit": "plan",
    "legend": [{"tone": "v", "label": "dépôt"}, {"tone": "b", "label": "pipeline"},
               {"tone": "r", "label": "instabilité"}, {"tone": "i", "label": "sécurité"},
               {"tone": "g", "label": "serveurs"}],
    "entities": d_ents + s_ents + i_ents + g_ents,
    "steps": [step_d, step_s, step_i, step_g],
}
write(lesson, *outputs(HERE, "beyond-ci-cd.scene.json", "beyond-ci-cd"))
