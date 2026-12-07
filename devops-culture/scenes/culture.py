"""Scènes 2D (kit plan) du bit « DevOps : une culture avant des outils » (courses-devops/devops-culture).

Exemple propre au bit : une équipe qui livre une application de réservation en ligne.

Dessin, une sorte = un dessin :
- le développement (ceux qui écrivent le code) = une boîte `v` (pervenche) ;
- l'exploitation (ceux qui font tourner l'application) = une boîte `b` (bleu) ;
- la production, l'application que les clients utilisent = une boîte `n` (gris) ;
- ce qui casse ou ce qui sépare = `r` (rose) ; ce qu'on veut faire remarquer passe en `y` (jaune) le temps d'un temps.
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

# ---------- 1. le mur
mur_ents = [
    ent("dev", "node", (-10, 0), (9, 3.2), "v", title="développement", sub="veut changer vite",
        detail="Le **développement** (*dev*) écrit le code et ajoute des fonctionnalités. Son objectif : livrer souvent."),
    ent("mur", "node", (0, 0), (1.4, 9), "r",
        detail="Le **mur** : deux équipes, deux objectifs, et un passage de relais au lieu d'un travail commun."),
    ent("ops", "node", (10, 0), (9, 3.2), "b", title="exploitation", sub="veut que ça tienne",
        detail="L'**exploitation** (*ops*, pour *operations*) installe et fait tourner l'application. Son objectif : qu'elle ne tombe pas."),
    ent("prod", "node", (10, 7), (9, 3.2), "n", title="production", sub="l'appli des clients",
        detail="La **production** : l'application réelle, celle que les clients utilisent."),
]
step_mur = {
    "id": "mur", "label": "Le mur", "title": "Deux équipes, deux objectifs",
    "body": ["Le développement livre, l'exploitation installe : chacun de son côté du mur."],
    "show": ["dev", "mur", "ops", "prod"],
    "links": [L("dev", "ops"), L("ops", "prod")],
    "script": [
        wait(700),
        send(["dev", "ops"], label="version", explain=["Le développement termine une version et la **passe par-dessus le mur**."]),
        send(["ops", "prod"], label="installation", explain=["L'exploitation l'installe en production, sans l'avoir vue naître."]),
        scene(say="Un **incident** : l'application tombe chez les clients.", set=[{"id": "prod", "tone": "r", "label": "incident"}]),
        send(["ops", "dev"], label="« c'est votre code »",
             explain=["L'exploitation renvoie la faute au code ; le développement répond que « ça marchait chez lui »."]),
        scene(say="Le mur coûte cher : on livre **moins souvent**, et chaque livraison fait peur.", set=[{"id": "mur", "tone": "y"}]),
        wait(3000),
    ],
}

# ---------- 2. culture, pratiques, outils
c_ents = [
    ent("c-cult", "node", (0, 5), (22, 3.2), "v", title="culture", sub="objectifs partagés, confiance",
        detail="La **culture** : dev et ops visent le même résultat, le service rendu aux clients, et partagent les incidents au lieu de chercher un coupable."),
    ent("c-prat", "node", (0, 1), (17, 3.2), "g", title="pratiques", sub="automatiser, mesurer, partager",
        detail="Les **pratiques** : automatiser les tests et les livraisons, mesurer ce qui se passe, partager le savoir."),
    ent("c-out", "node", (0, -3), (12, 3.2), "b", title="outils", sub="pipeline, conteneurs, supervision",
        detail="Les **outils** : ils servent les pratiques. Achetés seuls, ils ne changent rien à la façon de travailler."),
]
step_c = {
    "id": "couches", "label": "Trois étages", "title": "Une culture, des pratiques, des outils",
    "body": ["DevOps se construit de bas en haut."],
    "show": ["c-cult"],
    "script": [
        wait(700),
        scene(say="D'abord une **culture** : un objectif commun, le service rendu aux clients.", set=[{"id": "c-cult", "tone": "y"}]),
        wait(600),
        scene(say="Sur elle, des **pratiques** : automatiser, mesurer, partager.", show=["c-prat"], set=[{"id": "c-cult", "tone": "v"}]),
        wait(600),
        scene(say="En haut seulement, les **outils**, choisis pour servir les pratiques.", show=["c-out"]),
        wait(800),
        scene(say="Sans les deux étages du dessous, un outil acheté ne change pas la façon de travailler.",
              set=[{"id": "c-cult", "dim": True}, {"id": "c-prat", "dim": True}]),
        wait(2800),
    ],
}

# ---------- 3. la boucle
TOP, BOT = -3.6, 3.6
XS = [-11.7, -3.9, 3.9, 11.7]
PH = [("b-plan", "planifier", "v"), ("b-code", "coder", "v"), ("b-build", "construire", "v"), ("b-test", "tester", "v"),
      ("b-rel", "livrer", "b"), ("b-dep", "déployer", "b"), ("b-run", "exploiter", "b"), ("b-mon", "surveiller", "b")]
pos = {PH[i][0]: (XS[i], TOP) for i in range(4)}
pos.update({PH[4 + i][0]: (XS[3 - i], BOT) for i in range(4)})
b_ents = [ent(i, "node", pos[i], (5.4, 2.6), t, title=n) for i, n, t in PH]
b_ents[0]["detail"] = "La boucle DevOps enchaîne huit étapes. Les quatre du haut sont surtout celles du **développement**, les quatre du bas celles de l'**exploitation**."
b_ents[4]["detail"] = "**Livrer** : produire une version prête à installer. **Déployer** : l'installer en production, chez les clients."
cycle = [p[0] for p in PH] + ["b-plan"]
step_b = {
    "id": "boucle", "label": "La boucle", "title": "Une boucle qui ne s'arrête pas",
    "body": ["Huit étapes, du besoin à la surveillance, puis on recommence."],
    "show": [p[0] for p in PH],
    "links": [L(cycle[i], cycle[i + 1]) for i in range(8)],
    "script": [
        wait(700),
        send(cycle[:5], label="changement", explain=[
            "On **planifie** un changement, puis on le **code**.",
            "On **construit** l'application avec ce changement.",
            "On la **teste**.",
            "Elle est prête : on la **livre**."]),
        send(cycle[4:], label="changement", explain=[
            "On la **déploie** en production.",
            "On l'**exploite** : elle sert les clients.",
            "On la **surveille** : erreurs, lenteurs, usage.",
            "Ce qu'on a observé **nourrit la planification suivante**."]),
        scene(say="La boucle repart : chaque tour est **court**, et chaque tour apprend du précédent.",
              set=[{"id": "b-mon", "tone": "y"}, {"id": "b-plan", "tone": "y"}]),
        wait(3000),
    ],
}

# ---------- 4. les acteurs sur la boucle
A = [("a-met", "métier, produit", (-11.7, -7.6), "n", "b-plan", "Le **métier** et le responsable produit décident de ce qui a de la valeur."),
     ("a-dev", "développement", (-3.9, -7.6), "v", "b-code", None),
     ("a-sec", "sécurité", (3.9, -7.6), "i", "b-build", "La **sécurité** pose des contrôles dès la construction, pas seulement à la fin."),
     ("a-tst", "testeurs", (11.7, -7.6), "g", "b-test", None),
     ("a-ops", "exploitation", (7.8, 7.6), "b", "b-dep", None),
     ("a-sup", "support", (-11.7, 7.6), "n", "b-mon", "Le **support** remonte ce que vivent les clients : leurs questions nourrissent le tour suivant.")]
a_ents = []
for i, t, at, tone, _, d in A:
    e = ent(i, "node", at, (6.6, 2.2), tone, title=t)
    if d:
        e["detail"] = d
    a_ents.append(e)
step_a = {
    "id": "acteurs", "label": "Les acteurs", "title": "Chacun sur son étape de la boucle",
    "body": ["Six acteurs, une seule boucle."],
    "show": [p[0] for p in PH],
    "links": [L(cycle[i], cycle[i + 1]) for i in range(8)],
    "script": [
        wait(700),
        scene(say="Le **métier** et le produit choisissent ce qu'on planifie.", show=["a-met"], link=[L("a-met", "b-plan")]),
        scene(say="Le **développement** code ; la **sécurité** contrôle dès la construction.", show=["a-dev", "a-sec"],
              link=[L("a-dev", "b-code"), L("a-sec", "b-build")]),
        scene(say="Les **testeurs** vérifient la qualité.", show=["a-tst"], link=[L("a-tst", "b-test")]),
        scene(say="L'**exploitation** déploie, fait tourner et surveille l'application.", show=["a-ops"], link=[L("a-ops", "b-dep"), L("a-ops", "b-run"), L("a-ops", "b-mon")]),
        scene(say="Le **support** écoute les clients : ce qu'il apprend repart au début.", show=["a-sup"], link=[L("a-sup", "b-mon")]),
        wait(700),
        scene(say="Chacun voit le travail des autres : c'est **une seule boucle**.", set=[{"id": "b-plan", "tone": "y"}, {"id": "b-mon", "tone": "y"}]),
        wait(3000),
    ],
}

# ---------- 5. deux organisations
o_ents = [
    ent("o-small", "layer", (-8.5, 0), (14, 14), "n", title="petite structure",
        detail="Une PME, un éditeur de logiciel en ligne, une infrastructure entièrement gérée par un fournisseur de cloud."),
    ent("o-team", "layer", (0, 1), (11.5, 9.5), "v", parent="o-small", title="une équipe produit",
        detail="Une **équipe transverse** : toutes les compétences dans la même équipe, du code à la production."),
    ent("o-r1", "node", (-2.8, -1.4), (4.6, 2.4), "v", parent="o-team", title="dev"),
    ent("o-r2", "node", (2.8, -1.4), (4.6, 2.4), "b", parent="o-team", title="ops"),
    ent("o-r3", "node", (-2.8, 2.4), (4.6, 2.4), "g", parent="o-team", title="tests"),
    ent("o-r4", "node", (2.8, 2.4), (4.6, 2.4), "i", parent="o-team", title="sécurité"),
    ent("o-big", "layer", (8.5, 0), (14, 14), "n", title="grande structure",
        detail="Une grande entreprise garde son organisation agile en équipes, et ajoute des ponts entre elles."),
    ent("o-p1", "node", (-3, -3.2), (5.4, 3), "v", parent="o-big", title="équipe produit"),
    ent("o-p2", "node", (3, -3.2), (5.4, 3), "v", parent="o-big"),
    ent("o-plat", "node", (0, 1.4), (11.5, 2.6), "b", parent="o-big", title="équipe plateforme",
        sub="pipelines et outils partagés",
        detail="Une **équipe plateforme** fournit aux équipes produit les pipelines, les environnements et les outils, prêts à l'emploi."),
    ent("o-ops", "node", (0, 4.8), (11.5, 2.6), "b", parent="o-big", title="exploitation",
        sub="périmètre élargi",
        detail="L'exploitation existante voit son **périmètre élargi** : automatisation, accompagnement des équipes."),
]
step_o = {
    "id": "organisations", "label": "Organiser", "title": "Deux façons d'organiser les équipes",
    "body": ["La taille de l'organisation change la réponse."],
    "show": ["o-small", "o-team", "o-r1", "o-r2", "o-r3", "o-r4"],
    "script": [
        wait(700),
        scene(say="Dans une petite structure, **une seule équipe** porte tout, du code à la production.", set=[{"id": "o-team", "tone": "y"}]),
        wait(700),
        scene(say="Dans une grande, on garde les **équipes produit**…", show=["o-big", "o-p1", "o-p2"], set=[{"id": "o-team", "tone": "v"}]),
        scene(say="…et on ajoute une **équipe plateforme** qui leur fournit pipelines et outils.", show=["o-plat"],
              link=[L("o-plat", "o-p1"), L("o-plat", "o-p2")]),
        scene(say="L'exploitation existante reste, avec un **périmètre élargi**.", show=["o-ops"], link=[L("o-ops", "o-plat")]),
        wait(3000),
    ],
}

lesson = {
    "format": "bl-scenes/0.3", "id": "devops-culture", "title": "DevOps : une culture avant des outils", "lang": "fr", "kit": "plan",
    "legend": [{"tone": "v", "label": "développement"}, {"tone": "b", "label": "exploitation"},
               {"tone": "n", "label": "production"}, {"tone": "g", "label": "tests"}, {"tone": "i", "label": "sécurité"}],
    "entities": mur_ents + c_ents + b_ents + a_ents + o_ents,
    "steps": [step_mur, step_c, step_b, step_a, step_o],
}
write(lesson, *outputs(HERE, "devops-culture.scene.json", "devops-culture"))
