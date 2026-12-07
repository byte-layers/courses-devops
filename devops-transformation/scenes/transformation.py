"""Scènes 2D (kit plan) du bit « Mener une transformation DevOps » (courses-devops/devops-transformation).

Exemple propre au bit : une entreprise dont les équipes travaillent encore chacune de leur côté.

Dessin, une sorte = un dessin :
- une équipe ou un rôle = une boîte : développement `v`, exploitation `b`, tests `g`, sécurité `i` ;
- un coût payé avant (qualité) = `g` ; un coût payé après (non-qualité) = `r` ;
- une étape de la transformation = une boîte `v` ; un indicateur = une boîte `b` (débit) ou `r` (instabilité) ;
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

# ---------- 1. du relais à l'équipe
p_ents = [
    dict(id="p-zone", kind="zone", at=[0, 0], size=[17, 9.5], label="objectif commun : le service rendu"),
    ent("p-dev", "node", (-12, 0), (6, 2.6), "v", title="développement"),
    ent("p-test", "node", (-4, 0), (6, 2.6), "g", title="tests"),
    ent("p-ops", "node", (4, 0), (6, 2.6), "b", title="exploitation"),
    ent("p-sec", "node", (12, 0), (6, 2.6), "i", title="sécurité"),
]
TICKETS = [L("p-dev", "p-test", label="ticket"), L("p-test", "p-ops", label="ticket"), L("p-ops", "p-sec", label="ticket")]
step_p = {
    "id": "pilotage", "label": "Piloter", "title": "Du passage de relais au travail commun",
    "body": ["Changer la façon de travailler de plusieurs équipes, cela se prépare."],
    "show": ["p-dev", "p-test", "p-ops", "p-sec"], "links": TICKETS,
    "script": [
        wait(800),
        scene(say="Avant : chaque équipe **passe le relais** à la suivante, par un ticket, et attend.",
              set=[{"id": "p-test", "tone": "y"}]),
        wait(700),
        scene(say="La transformation rapproche les équipes autour d'un **objectif commun**.", ms=1100,
              unlink=[{"from": t["from"], "to": t["to"]} for t in TICKETS],
              show=["p-zone"],
              set=[{"id": "p-dev", "at": [-3.4, -1.9]}, {"id": "p-ops", "at": [3.4, -1.9]},
                   {"id": "p-test", "at": [-3.4, 1.9], "tone": "g"}, {"id": "p-sec", "at": [3.4, 1.9]}]),
        wait(700),
        scene(say="Personne ne change seul : il faut un **plan**, des étapes et des mesures.",
              link=[L("p-dev", "p-ops"), L("p-test", "p-sec")]),
        wait(3000),
    ],
}

# ---------- 2. coût de la qualité, coût de la non-qualité
c_ents = [
    ent("c-q", "layer", (-8.5, -2), (15, 9), "n", title="coût de la qualité", sub="payé avant"),
    ent("c-q1", "node", (0, -0.6), (12.5, 2.4), "g", parent="c-q", title="prévention", sub="former, automatiser les tests, relire"),
    ent("c-q2", "node", (0, 2.6), (12.5, 2.4), "g", parent="c-q", title="détection", sub="les contrôles automatiques"),
    ent("c-n", "layer", (8.5, -2), (15, 9), "n", title="coût de la non-qualité", sub="payé après"),
    ent("c-n1", "node", (0, -0.6), (12.5, 2.4), "r", parent="c-n", title="défauts internes", sub="bugs trouvés avant la production, reprises"),
    ent("c-n2", "node", (0, 2.6), (12.5, 2.4), "r", parent="c-n", title="défauts externes", sub="incidents, clients perdus, pénalités"),
]
GAINS = [("g-1", "dépendance", "une seule personne", "Moins **dépendre d'une seule personne** : le savoir est écrit et automatisé."),
         ("g-2", "turnover", "intégrer un nouveau", "Les départs et arrivées (le **turnover**) coûtent moins cher : un nouveau devient autonome plus vite."),
         ("g-3", "traçabilité", "qui a changé quoi", "Des processus **tracés** : on sait qui a changé quoi, et quand."),
         ("g-4", "partage", "préparer le run", "Le savoir circule, et le passage à l'exploitation quotidienne (le *run*) se prépare."),
         ("g-5", "bugs", "par version", "Moins de **bugs par version**, donc moins de support.")]
gx = [-12.8, -6.4, 0, 6.4, 12.8]
c_ents += [ent(i, "node", (gx[k], 6.2), (5.6, 2.8), "y", title=t, sub=sb, detail=d) for k, (i, t, sb, d) in enumerate(GAINS)]
step_c = {
    "id": "couts", "label": "Les coûts", "title": "Payer avant, ou payer plus après",
    "body": ["La qualité a un coût ; son absence aussi."],
    "show": ["c-n", "c-n1", "c-n2"],
    "script": [
        wait(800),
        scene(say="Sans effort de qualité, on paie **après** : défauts à reprendre, incidents chez les clients.",
              set=[{"id": "c-n2", "tone": "y"}]),
        wait(600),
        scene(say="Investir **avant** : prévenir et détecter tôt, avec les tests et les contrôles automatiques.",
              show=["c-q", "c-q1", "c-q2"], set=[{"id": "c-n2", "tone": "r"}]),
        wait(600),
        scene(say="Les défauts coûtent moins quand ils sont trouvés tôt : la non-qualité **recule**.",
              set=[{"id": "c-n1", "dim": True}, {"id": "c-n2", "dim": True}]),
        wait(600),
        scene(say="Ce qu'une transformation peut **chiffrer**, poste par poste.", show=[g[0] for g in GAINS]),
        wait(900),
        scene(say="Chaque poste se chiffre en heures ou en euros.", set=[{"id": g[0], "tone": "b"} for g in GAINS]),
        wait(3200),
    ],
}

# ---------- 3. les phases
PHASES = [("f-1", "1. évaluer l'existant", (-11.4, 4.5)), ("f-2", "2. premiers automatismes", (-3.8, 1.5)),
          ("f-3", "3. élargir le périmètre", (3.8, -1.5)), ("f-4", "4. améliorer en continu", (11.4, -4.5))]
f_ents = [ent(i, "node", at, (7, 2.6), "v", title=t) for i, t, at in PHASES]
f_ents[0]["detail"] = "Mesurer où l'on en est : comment on livre, combien de temps cela prend, ce qui casse."
f_ents[1]["detail"] = "Automatiser d'abord ce qui rapporte vite : les tests des parcours qui comptent, une livraison répétable."
f_ents[2]["detail"] = "Plus d'applications, plus d'équipes, et des itérations plus nombreuses."
f_ents[3]["detail"] = "Chaque itération est mesurée, et la suivante corrige ce que la mesure a montré."
step_f = {
    "id": "phases", "label": "Les phases", "title": "Une transformation par paliers",
    "body": ["On monte une marche à la fois."],
    "show": ["f-1"],
    "script": [
        wait(800),
        scene(say="D'abord, **évaluer l'existant** : comment livre-t-on aujourd'hui ?", set=[{"id": "f-1", "tone": "y"}]),
        wait(500),
        scene(say="Puis les **premiers automatismes**, là où ils rapportent vite.", show=["f-2"],
              link=[L("f-1", "f-2")], set=[{"id": "f-1", "tone": "v"}]),
        wait(500),
        scene(say="On **élargit** : plus d'applications, plus d'équipes, plus d'itérations.", show=["f-3"], link=[L("f-2", "f-3")]),
        wait(500),
        scene(say="Enfin, on **améliore en continu** : chaque itération corrige la précédente.", show=["f-4"], link=[L("f-3", "f-4")]),
        wait(600),
        scene(say="Ce n'est jamais fini : le dernier palier est une **boucle**.", set=[{"id": "f-4", "tone": "y"}]),
        wait(3000),
    ],
}

# ---------- 4. les tests
t_ents = [
    ent("t-user", "node", (-12.5, 0), (6.5, 3.4), "g", title="test de bout en bout", sub="un parcours complet",
        detail="Un **test de bout en bout** joue un parcours comme un client : chercher, ajouter au panier, payer. Il ne connaît pas le code."),
    ent("t-app", "layer", (4.5, 0), (23, 11), "n", title="l'application", sub="dix ans, aucun test"),
    ent("t-m1", "node", (-8, -1), (5.6, 2.6), "b", parent="t-app", title="catalogue"),
    ent("t-m2", "node", (0, -1), (5.6, 2.6), "b", parent="t-app", title="panier"),
    ent("t-m3", "node", (8, -1), (5.6, 2.6), "b", parent="t-app", title="paiement"),
    ent("t-u2", "node", (0, 3.4), (5.6, 2.2), "g", parent="t-app", title="test unitaire",
        detail="Un **test unitaire** vérifie une seule partie du code, isolée du reste. Il est rapide, mais il faut connaître le code pour l'écrire."),
    ent("t-u3", "node", (8, 3.4), (5.6, 2.2), "g", parent="t-app", title="test unitaire"),
]
step_t = {
    "id": "tests", "label": "Les tests", "title": "Deux sortes de tests",
    "body": ["Un filet avant de toucher au code ancien."],
    "show": ["t-user", "t-app", "t-m1", "t-m2", "t-m3"],
    "links": [L("t-user", "t-m1"), L("t-m1", "t-m2"), L("t-m2", "t-m3")],
    "script": [
        wait(700),
        send(["t-user", "t-m1", "t-m2", "t-m3"], label="parcours", explain=[
            "Le test de bout en bout **cherche un produit**, comme un client…", "…l'ajoute au **panier**…", "…et **paie**. Le parcours qui compte est vérifié."]),
        scene(say="Il couvre vite ce qui compte, sans connaître le code ; il est **lent** et parfois **fragile**.", set=[{"id": "t-user", "tone": "y"}]),
        wait(700),
        scene(say="Au fil des changements, des **tests unitaires** vérifient chaque partie, vite.", show=["t-u2"],
              link=[L("t-u2", "t-m2")], set=[{"id": "t-user", "tone": "g"}]),
        scene(say="Le filet se resserre à chaque modification.", show=["t-u3"], link=[L("t-u3", "t-m3")]),
        wait(3000),
    ],
}

# ---------- 6. un cadre ou un jeu
a_ents = [
    ent("a-safe", "layer", (-7.5, 0), (16, 12), "n", title="un cadre : SAFe", sub="beaucoup d'équipes à coordonner"),
    ent("a-t1", "node", (-4.5, -1.6), (5.6, 2.4), "v", parent="a-safe", title="équipe"),
    ent("a-t2", "node", (1.5, -1.6), (5.6, 2.4), "v", parent="a-safe", title="équipe"),
    ent("a-t3", "node", (-4.5, 1.6), (5.6, 2.4), "v", parent="a-safe", title="équipe"),
    ent("a-t4", "node", (1.5, 1.6), (5.6, 2.4), "v", parent="a-safe", title="équipe"),
    ent("a-co", "node", (0, 4.6), (12, 2.2), "b", parent="a-safe", title="coordination commune"),
    ent("a-game", "node", (10, 0), (10, 4), "y", title="un jeu sérieux", sub="vivre les choix, sans risque",
        detail="Un **jeu sérieux** simule une organisation : on y prend des décisions et on voit leurs effets, en quelques heures."),
]
step_a = {
    "id": "appuis", "label": "Cadre ou jeu", "title": "Deux appuis pour le changement",
    "body": ["Un cadre organise, un jeu fait comprendre."],
    "show": [e["id"] for e in a_ents if e["id"] != "a-game"],
    "links": [L("a-t1", "a-co"), L("a-t2", "a-co"), L("a-t3", "a-co"), L("a-t4", "a-co")],
    "script": [
        wait(700),
        scene(say="**SAFe** coordonne beaucoup d'équipes avec des rendez-vous et une planification communs.", set=[{"id": "a-co", "tone": "y"}]),
        wait(700),
        scene(say="Pour quelques équipes seulement, c'est **trop lourd**.", set=[{"id": "a-co", "tone": "b"}, {"id": "a-safe", "dim": True}]),
        wait(700),
        scene(say="Un **jeu sérieux** fait vivre une transformation à ceux qui la décident.", show=["a-game"]),
        wait(3000),
    ],
}

# ---------- 5. les rituels
r_ents = [
    ent("r-team", "node", (0, 0), (8, 3), "v", title="l'équipe"),
    ent("r-1", "node", (-9.5, -4.5), (8, 2.6), "b", title="point hebdomadaire", sub="où en est-on ?"),
    ent("r-2", "node", (9.5, -4.5), (8, 2.6), "b", title="revue mensuelle", sub="les mesures, les décisions"),
    ent("r-3", "node", (-9.5, 4.5), (8, 2.6), "g", title="formation", sub="les nouvelles pratiques"),
    ent("r-4", "node", (9.5, 4.5), (8, 2.6), "g", title="retour d'expérience", sub="après un incident, sans coupable"),
]
step_r = {
    "id": "rituels", "label": "Les rituels", "title": "Des rendez-vous qui font durer le changement",
    "body": ["Une pratique tient quand elle a ses rendez-vous."],
    "show": ["r-team"],
    "script": [
        wait(700),
        scene(say="Un **point hebdomadaire** pour suivre l'avancement.", show=["r-1"], link=[L("r-1", "r-team")]),
        scene(say="Une **revue mensuelle** pour regarder les mesures et décider.", show=["r-2"], link=[L("r-2", "r-team")]),
        scene(say="De la **formation**, pour que chacun maîtrise les nouvelles pratiques.", show=["r-3"], link=[L("r-3", "r-team")]),
        scene(say="Un **retour d'expérience** après chaque incident : on cherche la cause, pas un coupable.",
              show=["r-4"], link=[L("r-4", "r-team")]),
        wait(3000),
    ],
}

# ---------- 7. mesurer : DORA
d_ents = [
    ent("d-t", "layer", (-8.5, 0), (15, 13), "n", title="débit", sub="livre-t-on vite ?"),
    ent("d-t1", "node", (0, -1.8), (12.5, 2.4), "b", parent="d-t", title="fréquence de déploiement"),
    ent("d-t2", "node", (0, 1.2), (12.5, 2.4), "b", parent="d-t", title="délai de changement"),
    ent("d-t3", "node", (0, 4.2), (12.5, 2.4), "b", parent="d-t", title="rétablissement après échec"),
    ent("d-i", "layer", (8.5, 0), (15, 13), "n", title="instabilité", sub="livre-t-on sans casser ?"),
    ent("d-i1", "node", (0, -1.8), (12.5, 2.4), "r", parent="d-i", title="taux d'échec des changements"),
    ent("d-i2", "node", (0, 1.2), (12.5, 2.4), "r", parent="d-i", title="taux de retravail"),
]
step_d = {
    "id": "dora", "label": "Mesurer", "title": "Cinq indicateurs pour suivre la livraison",
    "body": ["Le programme de recherche DORA propose cinq mesures."],
    "show": ["d-t", "d-t1", "d-t2", "d-t3", "d-i", "d-i1", "d-i2"],
    "script": [
        wait(800),
        scene(say="Trois indicateurs de **débit** : livre-t-on souvent, vite, et se rétablit-on vite ?",
              set=[{"id": "d-t", "tone": "y"}]),
        wait(800),
        scene(say="Deux d'**instabilité** : combien de livraisons cassent, ou obligent à reprendre ?",
              set=[{"id": "d-t", "tone": "n"}, {"id": "d-i", "tone": "y"}]),
        wait(800),
        scene(say="On les suit **ensemble**, dans le temps : aller vite sans casser.", set=[{"id": "d-i", "tone": "n"}]),
        wait(3000),
    ],
}

lesson = {
    "format": "bl-scenes/0.3", "id": "devops-transformation", "title": "Mener une transformation DevOps", "lang": "fr",
    "kit": "plan",
    "legend": [{"tone": "v", "label": "dev"}, {"tone": "b", "label": "ops, débit"},
               {"tone": "g", "label": "qualité"}, {"tone": "r", "label": "non-qualité"},
               {"tone": "i", "label": "sécurité"}],
    "entities": p_ents + c_ents + f_ents + t_ents + r_ents + a_ents + d_ents,
    "steps": [step_p, step_c, step_f, step_t, step_r, step_a, step_d],
}
write(lesson, *outputs(HERE, "devops-transformation.scene.json", "devops-transformation"))
