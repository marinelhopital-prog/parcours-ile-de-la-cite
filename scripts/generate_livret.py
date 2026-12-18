#!/usr/bin/env python3
"""Génère le livret pédagogique PDF « Parcours de l'île de la Cité — Cycle 4 ».

Usage : python3 scripts/generate_livret.py
Dépendances : reportlab, svglib
Sortie : livret/parcours-ile-de-la-cite-cycle4.pdf
"""
import os

from reportlab.graphics import renderPDF
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas
from svglib.svglib import svg2rlg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ILLUS = os.path.join(ROOT, "illustrations")
OUTPUT = os.path.join(ROOT, "livret", "parcours-ile-de-la-cite-cycle4.pdf")

W, H = A4
M = 46
CW = W - 2 * M

PAPER = HexColor("#f7f2e8")
INK = HexColor("#2b2b2b")
SEINE = HexColor("#1d4e89")
ACCENT = HexColor("#b3202c")
MUT = HexColor("#7a6540")
LIGHT = HexColor("#efe6d4")
LINE = HexColor("#c9bba2")

BOLD = "Helvetica-Bold"
REG = "Helvetica"
ITA = "Helvetica-Oblique"


def wrap(text, font, size, maxw):
    lines, cur = [], ""
    for word in text.split():
        cand = (cur + " " + word).strip()
        if stringWidth(cand, font, size) <= maxw:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(c, x, y, text, font=REG, size=10, maxw=CW, leading=None, color=INK):
    c.setFont(font, size)
    c.setFillColor(color)
    for line in wrap(text, font, size, maxw):
        c.drawString(x, y, line)
        y -= (leading or size * 1.35)
    return y


def bullets(c, x, y, items, maxw, size=10, gap=4):
    for it in items:
        c.setFillColor(ACCENT)
        c.setFont(BOLD, size)
        c.drawString(x, y, "•")
        c.setFillColor(INK)
        c.setFont(REG, size)
        lines = wrap(it, REG, size, maxw - 12)
        for i, line in enumerate(lines):
            c.drawString(x + 12, y, line)
            y -= size * 1.35
        y -= gap
    return y


def chip(c, x, y, text, w=None):
    w = w or stringWidth(text, BOLD, 9) + 16
    c.setFillColor(SEINE)
    c.roundRect(x, y, w, 16, 8, stroke=0, fill=1)
    c.setFillColor(HexColor("#ffffff"))
    c.setFont(BOLD, 9)
    c.drawCentredString(x + w / 2, y + 4.5, text)
    return w


def numcircle(c, x, y, n, r=11):
    c.setFillColor(ACCENT)
    c.circle(x, y, r, stroke=0, fill=1)
    c.setFillColor(HexColor("#ffffff"))
    c.setFont(BOLD, 12)
    c.drawCentredString(x, y - 4, str(n))


def page_bg(c):
    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, stroke=0, fill=1)


def footer(c, page):
    c.setFillColor(MUT)
    c.setFont(ITA, 8.5)
    c.drawString(M, 26, "Parcours de l'île de la Cité — Livret pédagogique cycle 4")
    c.setFont(BOLD, 9)
    c.drawRightString(W - M, 26, str(page))


def svg_img(c, name, x, y, w):
    drawing = svg2rlg(os.path.join(ILLUS, name))
    scale = w / drawing.width
    drawing.scale(scale, scale)
    renderPDF.draw(drawing, c, x, y)
    return drawing.height * scale


def svg_img_fit(c, name, x_right, col_w, zone_top, zone_bottom):
    """Dessine l'illustration alignée à droite, sous zone_top, sans dépasser zone_bottom."""
    drawing = svg2rlg(os.path.join(ILLUS, name))
    ratio = drawing.height / drawing.width
    w = col_w
    h = w * ratio
    if h > zone_top - zone_bottom:
        h = zone_top - zone_bottom
        w = h / ratio
    drawing.scale(w / drawing.width, w / drawing.width)
    renderPDF.draw(drawing, c, x_right - w, zone_top - h)
    return w, h


def box(c, x, y, w, h, fill=LIGHT, stroke=LINE):
    c.setFillColor(fill)
    c.setStrokeColor(stroke)
    c.roundRect(x, y, w, h, 8, stroke=1, fill=1)


STEPS = [
    dict(
        n=1, title="Le Pont-Neuf et la Place Dauphine", duree="20 min",
        illus="pont-neuf.svg",
        texte="Le « nouveau » pont est en réalité le plus ancien de Paris : achevé en 1607 "
              "sous Henri IV, il est le premier pont de Paris construit sans maisons. On y "
              "circule, on s'y promène, on s'y montre : une vraie rupture avec le Moyen Âge.",
        observer=[
            "Les 385 mascarons : des têtes sculptées qui ornent les corniches.",
            "La statue équestre d'Henri IV, au milieu du pont.",
            "Le triangle de la Place Dauphine, une des plus anciennes places de Paris.",
        ],
        prog="L'Humanisme et la Renaissance, la monarchie et l'embellissement de la ville par les rois.",
    ),
    dict(
        n=2, title="Le Vert-Galant et la pointe de l'île", duree="15 min",
        texte="Square en contrebas du pont, à la pointe amont de l'île. C'est ici que naît "
              "Lutèce, la ville gallo-romaine fondée vers 250 apr. J.-C., qui résiste à une "
              "attaque barbare vers 280 : la ville est brûlée, mais elle renaît sur l'île.",
        observer=[
            "La confluence des deux bras de la Seine.",
            "Le panneau commémoratif rappelant Lutèce.",
        ],
        prog="L'Antiquité et la naissance d'une ville en milieu fluvial : un héritage durable du site.",
    ),
    dict(
        n=3, title="La Conciergerie", duree="20 min",
        illus="conciergerie.svg",
        texte="Palais des rois mérovingiens puis capétiens (palais de la Cité), devenu prison. "
              "Marie-Antoinette y fut enfermée avant son exécution en 1793. La Tour de "
              "l'Horloge porte la première horloge publique de Paris (1370).",
        observer=[
            "Les tours Bonbec, d'Argent, de César et de l'Horloge, datées du XIVe siècle.",
            "Le grand Hall des Gens d'armes, salle gothique du XIVe siècle.",
        ],
        prog="La Société féodale, la Révolution française et la Terreur, la justice à travers les âges.",
    ),
    dict(
        n=4, title="Le quai de l'Horloge et la Tour de l'Horloge", duree="10 min",
        texte="Marcher le long des quais en observant le paysage et le trafic sur la Seine. "
              "Discussion collective : pourquoi une capitale s'est-elle installée sur une île ?",
        observer=[
            "Les bateaux-mouches et le trafic fluvial aujourd'hui.",
            "La première horloge publique de Paris, ornée de statues.",
        ],
        prog="Géographie : la Seine, axe urbain et fluvial de Paris.",
    ),
    dict(
        n=5, title="Vue sur l'Hôtel-de-Ville depuis le quai aux Fleurs", duree="15 min",
        texte="Depuis la rive nord de l'île, on découvre l'Hôtel-de-Ville (siège du "
              "gouvernement de Paris) et le quartier du Marais. À cet endroit se trouvait le "
              "quartier des graisniers, supprimé au XIXe siècle après le choléra de 1849.",
        observer=[
            "La façade de l'Hôtel-de-Ville donnant sur la Seine.",
            "Les maisons anciennes du quai aux Fleurs, rare témoignage de l'île d'avant Haussmann.",
        ],
        prog="Paris au XIXe siècle : la haussmannisation, mutations urbaines et sociales.",
    ),
    dict(
        n=6, title="La Place du Parvis Notre-Dame", duree="25 min",
        texte="Cœur religieux de l'île depuis le Moyen Âge : l'archevêché, l'Hôtel-Dieu "
              "(le plus ancien hôpital de Paris), la crypte archéologique qui conserve des "
              "vestiges gallo-romains et médiévaux. Devant la cathédrale, le « point zéro » "
              "marque l'origine des distances routières de toute la France.",
        observer=[
            "Le point zéro, disque de bronze incrusté dans le parvis.",
            "La crypte archéologique et l'Hôtel-Dieu.",
        ],
        prog="L'Église au Moyen Âge, l'incendie de 2019, la sauvegarde du patrimoine (EMC).",
    ),
    dict(
        n=7, title="La cathédrale Notre-Dame de Paris", duree="30 min",
        illus="notre-dame.svg",
        texte="Les travaux débutent en 1163 sous Louis VII ; la cathédrale est achevée vers "
              "1345. Chef-d'œuvre du gothique, elle est l'une des premières cathédrales à "
              "arcs-boutants. Incendiée le 15 avril 2019, restaurée à l'identique, elle a "
              "rouvert en décembre 2024.",
        observer=[
            "La façade occidentale et son portail du Jugement dernier.",
            "Les rosaces, la galerie des rois et la flèche reconstruite.",
        ],
        prog="L'Église au Moyen Âge, l'architecture gothique, Viollet-le-Duc et la restauration contemporaine.",
    ),
    dict(
        n=8, title="Square Jean XXIII, archevêché et Hôtel-Dieu", duree="15 min",
        texte="Jardin à l'anglaise derrière le chœur de la cathédrale, avec une belle vue sur "
              "la flèche. On rappelle que l'hôpital et l'archevêché forment un ensemble "
              "chargé d'histoire depuis le Moyen Âge.",
        observer=[
            "La vue sur le chœur gothique et la flèche.",
            "Les fontes d'art du jardin et la Vierge à l'Enfant.",
        ],
        prog="Histoire des arts : lire un monument sous plusieurs angles.",
    ),
    dict(
        n=9, title="Le Mémorial des Martyrs de la Déportation", duree="15 min",
        illus="memorial.svg",
        texte="Sous la pointe aval de l'île (accès par le quai de l'Archevêché), inauguré en "
              "1962 par le général de Gaulle. Il rend hommage aux 200 000 personnes déportées "
              "de France vers les camps nazis entre 1941 et 1944.",
        observer=[
            "L'entrée en escalier descendant, symbole d'enfermement.",
            "La salle circulaire, la flamme et le couloir étoilé.",
        ],
        prog="La Seconde Guerre mondiale, le régime de Vichy, la Shoah, mémoire et histoire.",
    ),
]


def page_cover(c):
    page_bg(c)
    c.setFillColor(SEINE)
    c.rect(0, H - 120, W, 120, stroke=0, fill=1)
    c.setFillColor(ACCENT)
    c.rect(0, H - 128, W, 8, stroke=0, fill=1)
    c.setFillColor(HexColor("#ffffff"))
    c.setFont(BOLD, 30)
    c.drawCentredString(W / 2, H - 62, "L'ÎLE DE LA CITÉ")
    c.setFont(ITA, 15)
    c.drawCentredString(W / 2, H - 88, "Parcours de visite — du Pont-Neuf à Notre-Dame")
    c.setFillColor(MUT)
    c.setFont(BOLD, 13)
    c.drawCentredString(W / 2, H - 160, "Livret pédagogique · Cycle 4 (5e – 4e – 3e)")
    svg_img(c, "carte-parcours.svg", M, H - 460, CW)
    c.setFillColor(MUT)
    c.setFont(REG, 10)
    y = 120
    y = para(c, M, y, "Durée : 2 h 30  ·  Distance : environ 2,5 km  ·  Départ : place du "
                      "Pont-Neuf  ·  Métro : Pont-Neuf (ligne 7)", REG, 10, CW)
    c.setFillColor(SEINE)
    c.setFont(BOLD, 11)
    c.drawCentredString(W / 2, y - 24, "Histoire-Géographie  ·  EMC  ·  Français  ·  Arts plastiques  ·  EMI")
    footer(c, 1)
    c.showPage()


def page_infos(c):
    page_bg(c)
    y = H - 70
    c.setFillColor(ACCENT)
    c.setFont(BOLD, 18)
    c.drawString(M, y, "Informations pratiques")
    y -= 14
    c.setStrokeColor(ACCENT)
    c.setLineWidth(2)
    c.line(M, y, M + 180, y)
    y -= 26

    infos = [
        ("Effectif conseillé", "Une classe, divisée en binômes avec un adulte pour 10 à 12 élèves."),
        ("Horaires", "Départ 9 h 15, retour vers 11 h 45 (ou 13 h 45 – 16 h 15)."),
        ("Réservations", "Mémorial des Martyrs de la Déportation (gratuit, à réserver) ; "
                         "cathédrale : créneaux gratuits sur l'application officielle."),
        ("Prévoir", "Presse-livre ou planchette, crayon, gourde, chaussures confortables."),
        ("Sécurité", "Point de regroupement et compte à rebours annoncés à chaque arrêt."),
    ]
    for titre, detail in infos:
        c.setFillColor(SEINE)
        c.setFont(BOLD, 11)
        c.drawString(M, y, titre)
        y = para(c, M + 130, y, detail, REG, 10, CW - 130)
        y -= 6

    y -= 8
    c.setFillColor(ACCENT)
    c.setFont(BOLD, 18)
    c.drawString(M, y, "L'itinéraire en bref")
    y -= 14
    c.setStrokeColor(ACCENT)
    c.line(M, y, M + 180, y)
    y -= 18

    rows = [
        ("1", "Pont-Neuf et Place Dauphine", "20 min", "Renaissance"),
        ("2", "Vert-Galant et pointe de l'île", "15 min", "Lutèce, Antiquité"),
        ("3", "Conciergerie", "20 min", "Moyen Âge, Révolution"),
        ("4", "Quai de l'Horloge", "10 min", "La Seine, axe de la ville"),
        ("5", "Vue sur l'Hôtel-de-Ville", "15 min", "Haussmann, XIXe siècle"),
        ("6", "Parvis Notre-Dame", "25 min", "Église, patrimoine"),
        ("7", "Cathédrale Notre-Dame", "30 min", "Gothique, restauration"),
        ("8", "Square Jean XXIII", "15 min", "Histoire des arts"),
        ("9", "Mémorial des Martyrs de la Déportation", "15 min", "Seconde Guerre mondiale"),
        ("→", "Retour par le Pont au Double / Pont Saint-Louis", "10 min", "Synthèse"),
    ]
    col = [24, 300, 50, 130]
    c.setFillColor(SEINE)
    c.rect(M, y - 4, CW, 18, stroke=0, fill=1)
    c.setFillColor(HexColor("#ffffff"))
    c.setFont(BOLD, 10)
    c.drawString(M + 6, y + 2, "N°")
    c.drawString(M + col[0], y + 2, "Arrêt")
    c.drawString(M + col[0] + col[1], y + 2, "Durée")
    c.drawString(M + col[0] + col[1] + col[2], y + 2, "Thème")
    y -= 22
    for i, (num, nom, duree, theme) in enumerate(rows):
        if i % 2 == 0:
            c.setFillColor(LIGHT)
            c.rect(M, y - 6, CW, 18, stroke=0, fill=1)
        c.setFillColor(ACCENT if num != "→" else SEINE)
        c.setFont(BOLD, 10)
        c.drawString(M + 6, y, num)
        c.setFillColor(INK)
        c.setFont(REG, 10)
        c.drawString(M + col[0], y, nom)
        c.drawString(M + col[0] + col[1], y, duree)
        c.setFillColor(MUT)
        c.setFont(ITA, 9.5)
        c.drawString(M + col[0] + col[1] + col[2], y, theme)
        y -= 18
    footer(c, 2)
    c.showPage()


def page_plan(c):
    page_bg(c)
    y = H - 70
    c.setFillColor(ACCENT)
    c.setFont(BOLD, 18)
    c.drawString(M, y, "Le plan du parcours")
    y -= 14
    c.setStrokeColor(ACCENT)
    c.setLineWidth(2)
    c.line(M, y, M + 180, y)
    y -= 20
    svg_img(c, "carte-parcours.svg", M, y - CW * 520 / 860, CW)
    y -= CW * 520 / 860 + 22
    legend = [
        "Le parcours se fait à pied, sur les quais et le parvis ; comptez 2 h 30 avec les observations.",
        "Les numéros renvoient aux 9 étapes décrites dans ce livret.",
        "Plan schématique : il ne respecte pas les distances réelles.",
    ]
    bullets(c, M, y, legend, CW, size=9.5)
    footer(c, 3)
    c.showPage()


def step_block(c, step, y, page_h):
    numcircle(c, M + 11, y + 11, step["n"], r=11)
    c.setFillColor(INK)
    c.setFont(BOLD, 14)
    c.drawString(M + 30, y + 6, step["title"])
    chip(c, W - M - 60, y + 2, step["duree"])
    y -= 18

    has_illus = bool(step.get("illus"))
    illus_w = 170 if has_illus else 0
    text_w = CW - (illus_w + 14 if has_illus else 0)
    text_top = y
    y = para(c, M, y, step["texte"], REG, 10, text_w)
    y -= 4
    y = bullets(c, M, y, step["observer"], text_w, size=9.5, gap=2)

    prog_lines = wrap(step["prog"], ITA, 9, CW - 16)
    box_h = 24 + 11 * len(prog_lines)
    box_bottom = y - 8
    box_top = box_bottom + box_h
    box(c, M, box_bottom, CW, box_h)
    c.setFillColor(SEINE)
    c.setFont(BOLD, 8.5)
    c.drawString(M + 8, box_top - 12, "LIEN AVEC LE PROGRAMME")
    c.setFillColor(MUT)
    c.setFont(ITA, 9)
    for i, line in enumerate(prog_lines):
        c.drawString(M + 8, box_top - 24 - i * 11, line)

    if has_illus:
        svg_img_fit(c, step["illus"], W - M, illus_w, text_top + 2, box_top + 6)

    return box_bottom - 18


def pages_steps(c):
    page = 4
    pairs = [(0, 1), (2, 3), (4, 5), (6, 7)]
    for a, b in pairs:
        page_bg(c)
        y = H - 64
        y = step_block(c, STEPS[a], y, H)
        y = step_block(c, STEPS[b], y, H)
        footer(c, page)
        c.showPage()
        page += 1

    page_bg(c)
    y = H - 64
    y = step_block(c, STEPS[8], y, H)
    y -= 6
    c.setFillColor(SEINE)
    c.setFont(BOLD, 14)
    c.drawString(M, y, "Clôture du parcours — le Pont au Double et l'île Saint-Louis (10 min)")
    y -= 20
    y = para(c, M, y, "Franchir vers l'île Saint-Louis : contraste entre l'île dense et "
                      "monumentale et l'île Saint-Louis résidentielle, urbanisée au XVIIe siècle. "
                      "Face à la Seine, chaque binôme présente l'un des 9 arrêts en une minute "
                      "(rôle de « guide »).")
    y -= 10
    box(c, M, y - 40, CW, 50, fill=HexColor("#fdf3f3"), stroke=ACCENT)
    c.setFillColor(ACCENT)
    c.setFont(BOLD, 9)
    c.drawString(M + 10, y - 8, "REMARQUE")
    c.setFillColor(INK)
    c.setFont(REG, 9.5)
    y2 = para(c, M + 10, y - 20, "La visite intérieure de la Conciergerie et de la crypte "
                                 "archéologique est payante : prévoir le budget ou les remplacer "
                                 "par des observations extérieures. La visite de la cathédrale est "
                                 "gratuite, sur créneaux réservés.", REG, 9.5, CW - 20)
    footer(c, page)
    c.showPage()


def page_frise(c):
    page_bg(c)
    y = H - 70
    c.setFillColor(ACCENT)
    c.setFont(BOLD, 18)
    c.drawString(M, y, "La frise chronologique de l'île")
    y -= 14
    c.setStrokeColor(ACCENT)
    c.setLineWidth(2)
    c.line(M, y, M + 200, y)
    y -= 60

    events = [
        ("250", "Naissance de Lutèce,\nville gallo-romaine", ACCENT),
        ("1163", "Début de la construction\nde Notre-Dame", SEINE),
        ("1607", "Achèvement du Pont-Neuf\nsous Henri IV", ACCENT),
        ("1793", "Marie-Antoinette,\nprisonnière à la Conciergerie", SEINE),
        ("1853", "Haussmann transforme\nParis et ses quais", ACCENT),
        ("2019", "Incendie\nde Notre-Dame", SEINE),
        ("2024", "Réouverture\naprès restauration", ACCENT),
    ]
    line_y = y
    x0, x1 = M + 10, W - M - 10
    c.setStrokeColor(MUT)
    c.setLineWidth(3)
    c.line(x0, line_y, x1, line_y)
    step_x = (x1 - x0) / (len(events) - 1)
    for i, (date, label, color) in enumerate(events):
        x = x0 + i * step_x
        c.setFillColor(color)
        c.circle(x, line_y, 6, stroke=0, fill=1)
        c.setFillColor(color)
        c.setFont(BOLD, 13)
        up = i % 2 == 0
        ty = line_y + 16 if up else line_y - 46
        c.drawCentredString(x, ty, date)
        c.setFillColor(INK)
        c.setFont(REG, 8.5)
        label_lines = label.split("\n")
        label_w = max(stringWidth(ln, REG, 8.5) for ln in label_lines)
        cx = min(max(x, M + label_w / 2), W - M - label_w / 2)
        for j, line in enumerate(label_lines):
            c.drawCentredString(cx, ty - (14 if up else -20) - j * 10, line)
    y = line_y - 130
    y = para(c, M, y, "À retenir : en presque 2 000 ans, chaque époque a laissé une trace sur "
                      "l'île. C'est ce qui fait de l'île de la Cité un véritable livre d'histoire "
                      "à ciel ouvert.", ITA, 11, CW, color=SEINE)
    footer(c, 9)
    c.showPage()


def page_avant(c):
    page_bg(c)
    y = H - 64
    c.setFillColor(ACCENT)
    c.setFont(BOLD, 16)
    c.drawString(M, y, "LIVRET ÉLÈVE — Avant la visite")
    y -= 12
    c.setStrokeColor(ACCENT)
    c.setLineWidth(2)
    c.line(M, y, M + 260, y)
    y -= 24

    c.setFillColor(SEINE)
    c.setFont(BOLD, 12)
    c.drawString(M, y, "1. Vrai ou faux ?")
    y -= 18
    questions = [
        "Le Pont-Neuf est le pont le plus récent de Paris.",
        "Lutèce est le nom romain de la ville qui deviendra Paris.",
        "Marie-Antoinette a été emprisonnée au Louvre.",
        "Notre-Dame a été construite au XIXe siècle.",
        "Le point zéro des routes de France se trouve devant Notre-Dame.",
    ]
    for q in questions:
        c.setFillColor(INK)
        c.setFont(REG, 10)
        c.drawString(M, y, q)
        c.setFillColor(MUT)
        c.setFont(BOLD, 10)
        c.drawString(W - M - 60, y, "V   /   F")
        y -= 16
    y -= 10

    c.setFillColor(SEINE)
    c.setFont(BOLD, 12)
    c.drawString(M, y, "2. Le lexique à relever pendant la visite")
    y -= 18
    words = ["mascaron", "cathédrale", "gothique", "arcs-boutants", "rosace", "concierge",
             "déportation", "patrimoine", "haussmannisation", "flèche"]
    x = M
    for word in words:
        c.setFillColor(LIGHT)
        c.setStrokeColor(LINE)
        w = stringWidth(word, REG, 10) + 14
        c.roundRect(x, y - 6, w, 18, 9, stroke=1, fill=1)
        c.setFillColor(INK)
        c.setFont(REG, 10)
        c.drawString(x + 7, y, word)
        x += w + 8
        if x > W - M - 90:
            x = M
            y -= 26
    y -= 34

    c.setFillColor(SEINE)
    c.setFont(BOLD, 12)
    c.drawString(M, y, "3. Ma carte mentale de départ")
    y -= 6
    y = para(c, M, y, "Entoure sur le plan ci-dessous les 3 monuments que tu connais déjà, puis "
                      "note à côté de chaque numéro son nom (tu pourras corriger après la visite).",
             REG, 9.5, CW)
    y -= 8
    svg_img(c, "carte-parcours.svg", M, y - CW * 520 / 860, CW)
    footer(c, 10)
    c.showPage()


def page_pendant(c):
    page_bg(c)
    y = H - 64
    c.setFillColor(ACCENT)
    c.setFont(BOLD, 16)
    c.drawString(M, y, "LIVRET ÉLÈVE — Pendant la visite")
    y -= 12
    c.setStrokeColor(ACCENT)
    c.setLineWidth(2)
    c.line(M, y, M + 260, y)
    y -= 20

    y = para(c, M, y, "Tu es « enquêteur du patrimoine » : à chaque arrêt, complète une ligne "
                      "de la fiche (une phrase courte par colonne).", ITA, 10, CW, color=SEINE)
    y -= 12

    stops = ["Pont-Neuf", "Vert-Galant", "Conciergerie", "Quai de l'Horloge",
             "Hôtel-de-Ville", "Parvis", "Notre-Dame", "Square Jean XXIII", "Mémorial"]
    colw = [150, (CW - 150) / 2, (CW - 150) / 2]
    head_h = 22
    row_h = 46
    y_top = y
    c.setFillColor(SEINE)
    c.rect(M, y - head_h, CW, head_h, stroke=0, fill=1)
    c.setFillColor(HexColor("#ffffff"))
    c.setFont(BOLD, 9.5)
    c.drawString(M + 6, y - head_h + 7, "Arrêt")
    c.drawString(M + colw[0] + 6, y - head_h + 7, "Ce que je vois (un détail précis)")
    c.drawString(M + colw[0] + colw[1] + 6, y - head_h + 7, "Ce que je comprends / je me demande")
    y -= head_h
    for i, stop in enumerate(stops):
        if i % 2 == 0:
            c.setFillColor(LIGHT)
            c.rect(M, y - row_h, CW, row_h, stroke=0, fill=1)
        c.setFillColor(ACCENT)
        c.setFont(BOLD, 10)
        c.drawString(M + 6, y - 14, f"{i + 1}.")
        c.setFillColor(INK)
        c.setFont(REG, 9)
        c.drawString(M + 20, y - 14, stop)
        c.setStrokeColor(LINE)
        c.setLineWidth(0.7)
        c.line(M + colw[0], y - row_h, M + colw[0], y)
        c.line(M + colw[0] + colw[1], y - row_h, M + colw[0] + colw[1], y)
        y -= row_h
    c.setStrokeColor(LINE)
    c.rect(M, y, CW, y_top - y, stroke=1, fill=0)
    y -= 16

    c.setFillColor(ACCENT)
    c.setFont(BOLD, 11)
    c.drawString(M, y, "Ma mission croquis / photo")
    y -= 16
    y = para(c, M, y, "Réalise un croquis d'architecture gothique (un portail, un "
                      "arc-boutant ou une rosace) et une photo légendée de ton choix. "
                      "Légende : titre, lieu, date.", REG, 9.5, CW)
    y -= 12
    c.setStrokeColor(LINE)
    c.setFillColor(HexColor("#ffffff"))
    c.rect(M, y - 90, CW, 90, stroke=1, fill=1)
    footer(c, 11)
    c.showPage()


def page_apres(c):
    page_bg(c)
    y = H - 64
    c.setFillColor(ACCENT)
    c.setFont(BOLD, 16)
    c.drawString(M, y, "LIVRET ÉLÈVE — Après la visite")
    y -= 12
    c.setStrokeColor(ACCENT)
    c.setLineWidth(2)
    c.line(M, y, M + 260, y)
    y -= 24

    c.setFillColor(SEINE)
    c.setFont(BOLD, 12)
    c.drawString(M, y, "1. La rédaction (15 lignes, sujet au choix)")
    y -= 18
    sujets = ["« En quoi l'île de la Cité est-elle un livre d'histoire à ciel ouvert ? »",
              "« Pourquoi faut-il protéger le patrimoine ? » (EMC)"]
    for s in sujets:
        c.setFillColor(INK)
        c.setFont(ITA, 10.5)
        c.drawString(M + 10, y, s)
        y -= 17
    y -= 6
    c.setStrokeColor(LINE)
    for _ in range(9):
        c.line(M + 10, y, W - M - 10, y)
        y -= 20
    y -= 14

    c.setFillColor(SEINE)
    c.setFont(BOLD, 12)
    c.drawString(M, y, "2. Le mini-débat EMC (5 minutes)")
    y -= 18
    y = para(c, M, y, "Sujet : « Faut-il reconstruire les monuments détruits à l'identique ? » "
                      "Réunis deux arguments « pour » et deux arguments « contre », puis prends "
                      "la parole en respectant l'avis des autres.", REG, 10, CW)
    y -= 10
    c.setStrokeColor(LINE)
    c.setFillColor(HexColor("#ffffff"))
    c.rect(M, y - 66, CW / 2 - 8, 66, stroke=1, fill=1)
    c.setFillColor(SEINE)
    c.setFont(BOLD, 9.5)
    c.drawString(M + 8, y - 14, "POUR")
    c.rect(M + CW / 2 + 8, y - 66, CW / 2 - 8, 66, stroke=1, fill=1)
    c.setFillColor(ACCENT)
    c.drawString(M + CW / 2 + 16, y - 14, "CONTRE")
    y -= 84

    c.setFillColor(SEINE)
    c.setFont(BOLD, 12)
    c.drawString(M, y, "3. Ce que j'ai appris en trois mots")
    y -= 20
    for i in range(3):
        c.setStrokeColor(LINE)
        c.setFillColor(HexColor("#ffffff"))
        c.roundRect(M + i * (CW / 3 + 2), y - 40, CW / 3 - 8, 40, 8, stroke=1, fill=1)
        c.setFillColor(MUT)
        c.setFont(REG, 9)
        c.drawCentredString(M + i * (CW / 3 + 2) + (CW / 3 - 8) / 2, y - 24, f"mot {i + 1}")
    footer(c, 12)
    c.showPage()


def page_prof(c):
    page_bg(c)
    y = H - 64
    c.setFillColor(ACCENT)
    c.setFont(BOLD, 16)
    c.drawString(M, y, "FICHE PROFESSEUR — Différenciation et évaluation")
    y -= 12
    c.setStrokeColor(ACCENT)
    c.setLineWidth(2)
    c.line(M, y, M + 320, y)
    y -= 24

    c.setFillColor(SEINE)
    c.setFont(BOLD, 12)
    c.drawString(M, y, "Parcours guidé (élèves en difficulté)")
    y -= 16
    y = bullets(c, M, y, [
        "Questions d'observation à choix multiples pré-remplies.",
        "Binôme aidant sur l'arrêt Notre-Dame ; lexique illustré fourni.",
        "Fiche d'enquête réduite aux arrêts 1, 2, 7 et 9.",
    ], CW, size=9.5, gap=1)
    y -= 8
    c.setFillColor(SEINE)
    c.setFont(BOLD, 12)
    c.drawString(M, y, "Parcours approfondi (élèves rapides)")
    y -= 16
    y = bullets(c, M, y, [
        "Chercher qui était Viollet-le-Duc et ce qu'il a restauré au XIXe siècle.",
        "Retrouver l'histoire du quartier des graisniers et du quai aux Fleurs.",
        "Préparer la restitution orale d'un arrêt en une minute (rôle de guide).",
    ], CW, size=9.5, gap=1)
    y -= 14

    c.setFillColor(SEINE)
    c.setFont(BOLD, 12)
    c.drawString(M, y, "Évaluation (20 points)")
    y -= 16
    rows = [
        ("Fiches d'enquête complétées", "8 pts"),
        ("Croquis légendé", "4 pts"),
        ("Rédaction : langue et argumentation", "6 pts"),
        ("Participation et restitution orale", "2 pts"),
    ]
    for label, pts in rows:
        c.setFillColor(INK)
        c.setFont(REG, 10)
        c.drawString(M + 10, y, label)
        c.setFillColor(ACCENT)
        c.setFont(BOLD, 10)
        c.drawRightString(W - M - 10, y, pts)
        y -= 16
    y -= 10

    c.setFillColor(SEINE)
    c.setFont(BOLD, 12)
    c.drawString(M, y, "Compétences travaillées")
    y -= 16
    y = para(c, M, y, "Raisonner (utiliser un document patrimonial) · Coopérer (rôle de guide, "
                      "binômes) · Pratiquer différents langages (croquis, rédaction, oral) · "
                      "Se situer (histoire et citoyenneté).", REG, 10, CW)
    y -= 14

    c.setFillColor(SEINE)
    c.setFont(BOLD, 12)
    c.drawString(M, y, "Conseils pratiques")
    y -= 16
    y = bullets(c, M, y, [
        "Réserver le Mémorial des Martyrs de la Déportation à l'avance (gratuit).",
        "Conciergerie et crypte archéologique : payantes — prévoir le budget.",
        "Visite de Notre-Dame : créneaux gratuits à réserver sur l'application officielle.",
        "Prévoir un point de regroupement et un compte à rebours à chaque arrêt.",
    ], CW, size=9.5, gap=1)
    y -= 14
    c.setFillColor(MUT)
    c.setFont(ITA, 8.5)
    c.drawString(M, y, "Document pédagogique à usage éducatif — illustrations vectorielles "
                       "schématiques réalisées pour ce livret.")
    footer(c, 13)
    c.showPage()


def main():
    c = canvas.Canvas(OUTPUT, pagesize=A4)
    c.setTitle("Parcours de l'île de la Cité — Livret pédagogique cycle 4")
    c.setAuthor("Marine L'Hôpital")
    c.setSubject("Visite pédagogique de l'île de la Cité, du Pont-Neuf à Notre-Dame")
    page_cover(c)
    page_infos(c)
    page_plan(c)
    pages_steps(c)
    page_frise(c)
    page_avant(c)
    page_pendant(c)
    page_apres(c)
    page_prof(c)
    c.save()
    print(f"OK -> {OUTPUT}")


if __name__ == "__main__":
    main()
