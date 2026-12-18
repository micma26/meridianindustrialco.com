"""Builds fr/products.html from the product data in build_products.py.
Run from the repo root: python3 _build/build_products_fr.py"""
import importlib.util, re, sys
from html import escape

import os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_products.py")
spec = importlib.util.spec_from_file_location("bp", SRC)
bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
NB = " "

APPS_FR = {"blasting": "Minage", "power": "Énergie", "ic": "Instrumentation et contrôle",
           "data": "Données et réseaux", "fibre": "Dorsale fibre", "control": "Salle de contrôle",
           "transport": "Trafic et ferroviaire", "security": "Alarme incendie et sécurité",
           "hardware": "Également fournis"}

PROPS_FR = {"Steel-wire armour": "Armure en fils d'acier", "Steel-tape armour": "Armure en feuillard d'acier",
            "Fire rating": "Résistance au feu", "Low smoke, zero halogen": "Sans halogène, faible dégagement de fumées",
            "Water blocking": "Étanchéité à l'eau", "Rodent and termite protection": "Protection rongeurs et termites"}

# id: (sidebar, title, description)
FAM_FR = {
 "blasting": ("Câbles de tir", "Câbles de tir",
   "Fil de liaison et ligne de tir pour les détonateurs et le matériel de tir, en mine à ciel ouvert et souterraine. "
   "Chaque tir en consomme, vous en recommandez donc régulièrement. Envoyez-nous vos prévisions de tir et nous planifions l'approvisionnement."),
 "power": ("Câbles armés", "Câbles d'énergie armés",
   "Câbles d'énergie armés pour les mines, les usines et les réseaux électriques, unipolaires et multipolaires, cuivre ou aluminium, "
   "de Elegar-Kerpen, partenaire de Garland. Fabriqués selon votre tension, section et armure. Envoyez-nous votre cahier des charges."),
 "ic-05": ("Paires à écran, 0,5 mm²", "Instrumentation et contrôle : paires à écran, 0,5 mm²",
   "Câble multipaire à écran général en feuillard pour le contrôle de procédé, la mesure et les boucles de capteurs, en usine et en salle de contrôle. "
   "Présenté en tourets de 1000 m. Tourets de 100 m et 500 m également disponibles pour la plupart des sections."),
 "ic-15": ("Paires à écran, 1,5 mm²", "Instrumentation et contrôle : paires à écran, 1,5 mm²",
   "Câble multipaire à conducteurs plus forts pour les longs parcours et les circuits de commande à courant plus élevé. Écran général en feuillard."),
 "ic-triad": ("Triades", "Instrumentation et contrôle : triades",
   "Câble à triades torsadées pour thermocouples, sondes RTD et boucles 4-20 mA."),
 "ic-fieldbus": ("Bus de terrain et paire d'instrumentation", "Instrumentation et contrôle : bus de terrain et paire d'instrumentation",
   "Câbles Belden pour réseaux Profibus et signaux d'instrumentation sur une paire, pour les listes de câbles qui imposent la marque."),
 "jointing": ("Jonction et réparation", "Également fournis : jonction et réparation de câbles",
   "Kits de jonction à résine, rubans et mastic 3M pour raccorder et réparer les câbles sur site. À garder en stock avec vos câbles."),
 "connectivity": ("Connectique cuivre", "Également fournis : connectique cuivre",
   "Embases, connecteurs et panneaux R&M pour raccorder les câbles Cat6 et Cat6A, dont des connecteurs montables sur site et un module sur rail DIN pour les armoires de commande."),
 "ic-armoured": ("Armé", "Instrumentation et contrôle : armé",
   "Câble à paires et triades armé en fils d'acier pour l'enfouissement, les parcours extérieurs, les mines souterraines et les usines chimiques. "
   "Fabriqué en usine selon votre liste de sections et d'écrans."),
 "ic-icon": ("Gamme ICON", "Instrumentation et contrôle : gamme ICON",
   "Câbles d'instrumentation et de contrôle standard et sur mesure de la gamme ICON d'Elegar-Kerpen, pour les conditions difficiles. Envoyez-nous votre cahier des charges."),
 "data-multicore": ("Multiconducteur à écran", "Données et réseaux : multiconducteur à écran",
   "Câble multiconducteur à écran pour le SCADA, les communications du site et le câblage des systèmes de contrôle."),
 "data-multipair": ("Multipaire à écran", "Données et réseaux : multipaire à écran",
   "Câble multipaire à écran pour les réseaux et communications du site."),
 "data-rs485": ("RS485", "Données et réseaux : RS485",
   "Câble RS485 à écran pour les appareils de terrain, compteurs et automates. Versions pour pose enterrée."),
 "data-cat6a": ("Cat6A résistant au feu", "Données et réseaux : Cat6A résistant au feu",
   "Câble de données Cat6A qui continue de fonctionner dans un incendie. Testé pour l'intégrité du circuit selon IEC 60331-23 pendant 120 minutes."),
 "data-lan": ("Cat6 et Cat6A LSZH", "Données et réseaux : Cat6 et Cat6A, peu de fumées",
   "Câble réseau pour salles de contrôle, bâtiments d'usine et bureaux, avec gaine sans halogène à faible dégagement de fumées. "
   "Gris présenté. Autres couleurs de gaine disponibles."),
 "data-external": ("Extérieur et armé", "Données et réseaux : extérieur et armé",
   "Câbles de données et de communication extérieurs pour fourreaux enterrés et longs parcours extérieurs. "
   "Le remplissage de gel bloque l'eau. Une référence Cat6 ajoute une armure en fils d'acier pour la pose directe enterrée."),
 "data-coax": ("Radio et coaxial", "Données et réseaux : radio et coaxial",
   "Coaxial à faibles pertes pour la radio du site, les antennes et les liaisons sans fil, et coaxial 75 ohms pour la vidéo."),
 "fibre": ("Fibre extérieure", "Dorsale fibre : extérieure à tubes libres",
   "Fibre à tubes libres avec gaine PE et nylon pour les dorsales de site en fourreau."),
 "fibre-armoured": ("Fibre armée", "Dorsale fibre : fibre armée",
   "Fibre armée pour la pose directe enterrée et les parcours exposés entre la fosse, l'usine et le puits."),
 "fibre-micro": ("Micro tubes libres", "Dorsale fibre : micro tubes libres",
   "Fibre extérieure compacte pour les fourreaux encombrés. Les versions FRP ajoutent un renfort en fibre de verre pour les tirages plus longs."),
 "fibre-fire": ("Fibre résistante au feu", "Dorsale fibre : fibre résistante au feu",
   "Fibre qui maintient une liaison de communication en cas d'incendie. Résistance au feu selon IEC 60331-25 pendant 120 minutes."),
 "control-room": ("Fibre intérieure et cordons", "Salle de contrôle : fibre intérieure et cordons de brassage",
   "Fibre à structure serrée sans halogène et cordons de brassage, là où le réseau se rejoint. "
   "Pour le Cat6A et la fibre résistants au feu, voir Données et réseaux et Dorsale fibre."),
 "hardware": ("Baies et tiroirs optiques", "Également fournis : baies, tiroirs optiques et coffrets",
   "Du matériel, pas du câble. Nous le fournissons avec votre commande de câbles pour raccorder et protéger le réseau, du tiroir optique au coffret de terrain."),
 "traffic": ("Boucles de détection", "Trafic et ferroviaire : câbles de boucle de détection",
   "Câbles pour les boucles de détection de véhicules et les feux de signalisation sur routes, pistes de roulage, barrières et accès de tunnels."),
 "rail": ("Signalisation ferroviaire", "Trafic et ferroviaire : câbles de signalisation ferroviaire",
   "Câbles de signalisation et de communication ferroviaires, conçus selon les spécifications de votre projet."),
 "fire-alarm": ("Alarme incendie", "Alarme incendie et sécurité : câbles d'alarme incendie",
   "Câble rouge sans halogène, à faible dégagement de fumées, pour les circuits d'alarme, de détection et de sonorisation."),
 "security-multicore": ("Contrôle d'accès et alarme", "Alarme incendie et sécurité : contrôle d'accès et alarme",
   "Câbles multiconducteurs et en 8 pour le contrôle d'accès, les équipements de porte, les centrales d'alarme, les sirènes et les interphones."),
 "cctv": ("Composite", "Alarme incendie et sécurité : câbles composites",
   "Plusieurs câbles sous une même gaine : un seul tirage pour une caméra ou une porte. Pour le coaxial, voir Données et réseaux."),
}

# Whole-row overrides where the phrase rules would read badly
ROW_FR = {
 # built to order
 "Other reel lengths": "Autres longueurs de touret",
 "LV armoured power cable, single and multicore": "Câble d'énergie armé BT, unipolaire et multipolaire",
 "MV armoured power cable": "Câble d'énergie armé MT",
 "Power cable for grid and distribution networks, copper or aluminium, built to your voltage": "Câble d'énergie pour réseaux électriques et de distribution, cuivre ou aluminium, selon votre tension",
 "Multi-triad with individual and overall screen, for long runs in noisy plant areas": "Multitriade à écran individuel et général, pour les longs parcours en zone perturbée",
 "Armoured multipair, overall screen, PVC/SWA/PVC": "Multipaire armé, écran général, PVC/SWA/PVC",
 "Armoured multipair and multi-triad, individual and overall screen (AW series)": "Multipaire et multitriade armés, écran individuel et général (série AW)",
 "100m reels": "Tourets de 100 m",
 "Underground telephone cable, 10 to 100 pair, jelly filled": "Câble téléphonique enterré, de 10 à 100 paires, rempli de gel",
 "Higher fibre counts": "Nombres de fibres plus élevés",
 "Armoured fibre, single mode and multimode, other fibre counts": "Fibre armée, monomode et multimode, autres nombres de fibres",
 "Non-metallic armoured fibre for high fibre counts": "Fibre armée non métallique pour les grands nombres de fibres",
 "Fire-rated fibre, 12 fibres, single mode, OM3 or OM4": "Fibre résistante au feu, 12 fibres, monomode, OM3 ou OM4",
 "Cat6A patch cords, LSZH, made to length": "Cordons de brassage Cat6A, sans halogène, à la longueur",
 "Armoured patch cords": "Cordons de brassage armés",
 "Pre-terminated fibre assemblies, single and multimode": "Fibre préconnectorisée, monomode et multimode",
 "Fibre splice closures, 24 to 1,152 fibres": "Boîtiers d'épissure fibre, de 24 à 1 152 fibres",
 "IP65 enclosures, rack mount or DIN rail, sized to order": "Coffrets IP65, montage en baie ou sur rail DIN, dimensionnés sur mesure",
 "Multicore traffic signal cable, built to your core count and colour code": "Câble multiconducteur de signalisation routière, selon votre nombre de conducteurs et code couleur",
 "Rail signalling cable, multicore, PVC/PVC": "Câble de signalisation ferroviaire, multiconducteur, PVC/PVC",
 "Rail communications cable, multipair, overall screen, PE/PVC": "Câble de communication ferroviaire, multipaire, écran général, PE/PVC",
 "Fire alarm cable, 2 core 1.0mm²": "Câble d'alarme incendie, 2 conducteurs 1,0 mm²",
 "Fire alarm cable with overall screen": "Câble d'alarme incendie à écran général",
 "500m drums": "Tourets de 500 m",
 "RG59 coax + power composite for analogue CCTV": "Composite coaxial RG59 + alimentation pour vidéosurveillance analogique",
 # standard lines
 "Belden 3079A, Profibus DP, 1 pair 22AWG, violet": "Belden 3079A, Profibus DP, 1 paire 22AWG, violet",
 "Belden 8760, 1 pair 18AWG, foil screen, chrome sheath": "Belden 8760, 1 paire 18AWG, écran feuillard, gaine chrome",
 "Belden 9841, RS485, 1 pair 24AWG": "Belden 9841, RS485, 1 paire 24AWG",
 "Belden 9842, RS485, 2 pair 24AWG": "Belden 9842, RS485, 2 paires 24AWG",
 "Belden 10GX Cat6A, F/FTP, LSZH, violet, 500m": "Belden 10GX Cat6A, F/FTP, sans halogène, violet, 500 m",
 "3M Scotchcast resin joint kit, cable diameter 10 to 22mm": "Kit de jonction à résine 3M Scotchcast, diamètre de câble 10 à 22 mm",
 "3M Scotchcast resin joint kit, cable diameter 12 to 25mm": "Kit de jonction à résine 3M Scotchcast, diamètre de câble 12 à 25 mm",
 "3M Scotchcast resin joint kit, cable diameter 13 to 32mm": "Kit de jonction à résine 3M Scotchcast, diamètre de câble 13 à 32 mm",
 "3M Scotch 23 rubber splicing tape, 25mm x 9.15m": "Ruban d'épissure caoutchouc 3M Scotch 23, 25 mm x 9,15 m",
 "3M Scotch 70 self-fusing silicone tape, grey, 25mm x 9.15m": "Ruban silicone auto-amalgamant 3M Scotch 70, gris, 25 mm x 9,15 m",
 "3M Scotchfil insulation putty, 38mm x 1.5m": "Mastic isolant 3M Scotchfil, 38 mm x 1,5 m",
 "3M Scotch Super 33+ vinyl tape, black, 19mm x 20m": "Ruban vinyle 3M Scotch Super 33+, noir, 19 mm x 20 m",
 "3M Scotch 27 glass cloth tape, white, 12mm x 20m": "Ruban toile de verre 3M Scotch 27, blanc, 12 mm x 20 m",
 "3M Scotch 35 colour coding tape, 19mm x 20m (red, blue, green, white)": "Ruban de repérage 3M Scotch 35, 19 mm x 20 m (rouge, bleu, vert, blanc)",
 "R&M Cat6A jack, RJ45, screened": "Embase R&M Cat6A, RJ45, blindée",
 "R&M Cat6A jack, RJ45, unscreened": "Embase R&M Cat6A, RJ45, non blindée",
 "R&M FM45 RJ45 plug, screened, field mountable": "Connecteur R&M FM45 RJ45, blindé, montable sur site",
 "R&M FM45 ISO component-rated Cat6A plug": "Connecteur R&M FM45 Cat6A, certifié composant ISO",
 "R&M 19-inch 1U patch panel, Cat6 and Cat6A": "Panneau de brassage R&M 19 pouces 1U, Cat6 et Cat6A",
 "R&M DRM45 DIN rail module": "Module R&M DRM45 sur rail DIN",
 "R&M keystone adapter, Cat6 and Cat6A": "Adaptateur keystone R&M, Cat6 et Cat6A",
 "R&M surface box, 1 port, shuttered, white": "Boîtier en saillie R&M, 1 port, à obturateur, blanc",
 "R&M surface box, 2 port, shuttered, white": "Boîtier en saillie R&M, 2 ports, à obturateur, blanc",
 "1RU sliding fibre panel (FOBOT), 24/48 fibres, black": "Tiroir optique coulissant 1U (FOBOT), 24/48 fibres, noir",
 "1RU fixed fibre panel (FOBOT), 24/48 fibres, black": "Tiroir optique fixe 1U (FOBOT), 24/48 fibres, noir",
 "Outdoor fibre wall box, 6 fibres, IP55": "Boîtier mural fibre extérieur, 6 fibres, IP55",
 "Wall cabinet, 6RU, 600 x 600mm, glass door": "Coffret mural 6U, 600 x 600 mm, porte vitrée",
 "Wall cabinet, 12RU, 600 x 600mm, glass door": "Coffret mural 12U, 600 x 600 mm, porte vitrée",
 "Wall cabinet, 18RU, 600 x 600mm, glass door, swing frame": "Coffret mural 18U, 600 x 600 mm, porte vitrée, châssis pivotant",
 "Floor rack, 27RU, 600 x 600mm, glass front, metal rear": "Baie au sol 27U, 600 x 600 mm, façade vitrée, arrière métal",
 "Floor rack, 42RU, 600 x 800mm, glass front, metal rear": "Baie au sol 42U, 600 x 800 mm, façade vitrée, arrière métal",
 "Floor rack, 45RU, 600 x 800mm, glass front, metal rear": "Baie au sol 45U, 600 x 800 mm, façade vitrée, arrière métal",
 "Server rack, 45RU, 800 x 1000mm, mesh front and rear": "Baie serveur 45U, 800 x 1000 mm, portes perforées avant et arrière",
 "Shot fire cable, 2 core 30/0.24mm, flexible, PVC, 100m": "Câble de tir, 2 conducteurs 30/0,24 mm, souple, PVC, 100 m",
 "Composite, Cat5e + figure-8 24/0.20mm power, black, 250m": "Composite, Cat5e + alimentation en 8 24/0,20 mm, noir, 250 m",
 "Composite security cable, 6 core screened + 4 core + 6 core + figure-8, 200m": "Câble composite de sécurité, 6 conducteurs à écran + 4 conducteurs + 6 conducteurs + câble en 8, 200 m",
 "Composite security cable, 2 pair IS + 4 core + 6 core + figure-8, 200m": "Câble composite de sécurité, 2 paires à écran individuel + 4 conducteurs + 6 conducteurs + câble en 8, 200 m",
 "Figure-8, 24/0.20mm, black/white, 500m": "Câble en 8, 24/0,20 mm, noir/blanc, 500 m",
 "Cat7 and Cat6A, S/FTP, 23 AWG, LSZH, grey, 305m": "Cat7 et Cat6A, S/FTP, 23 AWG, sans halogène, gris, 305 m",
}

PHRASES = [
 (r"Shot fire cable", "Câble de tir"),
 (r"individual and overall screen", "écran individuel et général"),
 (r"individual screen", "écran individuel"),
 (r"overall screen", "écran général"),
 (r"Multi-pair", "Multipaire"), (r"Multi-triad", "Multitriade"), (r"Multi-conductor", "Multiconducteur"),
 (r"figure-8", "en 8"),
 (r"red/white", "rouge/blanc"), (r"white/red", "blanc/rouge"),
 (r"Security cable", "Câble de sécurité"),
 (r"Tight buffer fibre", "Fibre à structure serrée"),
 (r"micro loose tube", "micro tubes libres"), (r"outdoor loose tube", "extérieure à tubes libres"),
 (r"OS2 single mode G652\.D", "monomode OS2 G652.D"), (r"single mode G652\.D", "monomode G652.D"),
 (r"OS2 single mode", "monomode OS2"), (r"single mode", "monomode"),
 (r"underground", "pose enterrée"),
 (r"low loss", "faibles pertes"), (r"wireless", "sans fil"), (r"RF400 type", "type RF400"),
 (r"Coax,", "Coaxial,"), (r"(\d+) ohm", r"\1 ohms"),
 (r"poly/poly", "poly/poly"), (r", poly,", ", polyéthylène,"),
 (r"LSZH", "sans halogène"),
 (r"yellow", "jaune"), (r"violet", "violet"),
 (r"^Fibre,", "Fibre,"),
 (r"(\d+) fibres", r"\1 fibres"),
 (r"Individual \+ Collective Screen", "écran individuel + général"),
 (r"Individual Screen", "écran individuel"),
 (r"Braided Screen", "écran tressé"),
 (r"overall screened", "écran général"), (r"overall screen", "écran général"),
 (r"foil screened", "écran feuillard"),
 (r"Multi-Pair", "Multipaire"), (r"Multi-Triad", "Multitriade"), (r"Multi-Conductor", "Multiconducteur"),
 (r"Figure-8", "en 8"),
 (r"Jelly Filled|jelly filled", "rempli de gel"),
 (r"Underground telephone cable", "Câble téléphonique enterré"),
 (r"Loop detector cable", "Câble de boucle de détection"),
 (r"Loop feeder cable", "Câble d'alimentation de boucle"),
 (r"Traffic signal cable", "Câble de signalisation routière"),
 (r"Rail cable", "Câble ferroviaire"),
 (r"Fire alarm cable", "Câble d'alarme incendie"),
 (r"Composite CCTV cable", "Câble composite vidéosurveillance"),
 (r"Coaxial cable", "Câble coaxial"),
 (r"(\d+) core ([\d.]+mm) power", r"\2, alimentation \1 conducteurs"),
 (r"Armoured fibre", "Fibre armée"), (r"Fire-rated fibre", "Fibre résistante au feu"),
 (r"OS2 single mode", "monomode OS2"), (r"(OM\d) multimode", r"multimode \1"),
 (r"120-minute fire rating", "résistance au feu 120 minutes"),
 (r"\(120 min\)", "(120 minutes)"),
 (r"quad screen", "quadruple écran"), (r"84% braid", "tresse 84 %"),
 (r"^Cable (\d)", r"Câble \1"),
 (r"\b1 Pair\b|\b1 pair\b", "1 paire"), (r"\b(\d+) Pair\b|\b(\d+) pair\b", lambda m: f"{m.group(1) or m.group(2)} paires"),
 (r"\b1 [Tt]riad\b", "1 triade"), (r"\b(\d+) [Tt]riad\b", r"\1 triades"),
 (r"\b1 Core\b|\b1 core\b", "1 conducteur"), (r"\b(\d+) Core\b|\b(\d+) core\b", lambda m: f"{m.group(1) or m.group(2)} conducteurs"),
 (r"\b[Ss]creened\b", "à écran"), (r"\bblack\b", "noir"), (r"\bgrey\b", "gris"), (r"\bblue\b", "bleu"), (r"\bred\b", "rouge"),
 (r"(\d)\.(\d)", r"\1,\2"),
 (r"(\d)(mm²|mm|m)(?![A-Za-z])", r"\1 \2"),
]


def row_fr(en):
    if en in ROW_FR:
        return ROW_FR[en]
    s = en
    for pat, rep in PHRASES:
        s = re.sub(pat, rep, s)
    return s


def build():
    bp.APPS[:] = [(a, n, APPS_FR[a]) for a, n, _ in bp.APPS]
    for f in bp.FAMILIES:
        f["side"], f["title"], f["desc"] = FAM_FR[f["id"]]
        f["props"] = [PROPS_FR[p] for p in f["props"]]
        f["rows"] = [(p, row_fr(d)) for p, d in f["rows"]]
        f["bto"] = [row_fr(d) for d in f.get("bto", [])]
    fams = "".join(bp.family_html(f) for f in bp.FAMILIES)
    page = bp.PAGE
    # swap the generated blocks
    page = re.sub(r'(<div class="filter-bar">\n).*?(\n  </div>)', lambda m: m.group(1) + bp.filters_html() + m.group(2), page, count=1, flags=re.S)
    page = re.sub(r'(<aside class="sidebar">\n).*?(\n      <div class="sidebar-enquiry">)', lambda m: m.group(1) + bp.sidebar_html() + m.group(2), page, count=1, flags=re.S)
    page = re.sub(r'(<div class="families">).*?(\n\n    </div>\n  </div>)', lambda m: m.group(1) + fams + m.group(2), page, count=1, flags=re.S)
    swaps = [
     ('<html lang="en">', '<html lang="fr">'),
     ('<title>Product Range | Meridian Industrial Co.</title>', '<title>Gamme de produits | Meridian Industrial Co.</title>'),
     ('<a href="/" class="nav-logo">', '<a href="/fr/" class="nav-logo">'),
     ('<a href="/" class="nav-link">Home</a>', '<a href="/fr/" class="nav-link">Accueil</a>'),
     ('<a href="/products.html" class="lang-opt active">EN</a><span class="lang-sep">|</span><a href="/fr/products.html" class="lang-opt">FR</a>',
      '<a href="/products.html" class="lang-opt">EN</a><span class="lang-sep">|</span><a href="/fr/products.html" class="lang-opt active">FR</a>'),
     ('class="nav-cta">Make an Enquiry</a>', 'class="nav-cta">Faire une demande</a>'),
     ('<p class="page-eyebrow">Product Range</p>', '<p class="page-eyebrow">Gamme de produits</p>'),
     ('<h1 class="page-title">Every cable your operation depends on, <em>from one supplier.</em></h1>',
      '<h1 class="page-title">Tous les câbles dont dépend votre exploitation, <em>chez un seul fournisseur.</em></h1>'),
     ('<button class="filter-btn active" data-filter="all">All products</button>', '<button class="filter-btn active" data-filter="all">Tous les produits</button>'),
     ("Don't see what you need?", f"Vous ne trouvez pas ce qu'il vous faut{NB}?"),
     ('Contact us.</a> Garland builds to order.', 'Contactez-nous.</a> Garland fabrique sur mesure.'),
     ('<th>Part No.</th><th>Description</th><th>Enquire</th>', '<th>Référence</th><th>Description</th><th>Demande</th>'),
     ('class="enquire-link">Enquire</a>', 'class="enquire-link">Demander</a>'),
     ('<td class="td-part td-req">Built to order</td>', '<td class="td-part td-req">Sur commande</td>'),
     ('?subject=Enquiry: ', '?subject=Demande : '),
     ('<h2>Need a specification outside this range?<br><em>Garland builds to order.</em></h2>',
      f'<h2>Besoin d\'une spécification hors de cette gamme{NB}?<br><em>Garland fabrique sur mesure.</em></h2>'),
     ('class="cta-button">Make an Enquiry</a>', 'class="cta-button">Faire une demande</a>'),
     ('<a href="/">Meridian Industrial Co.</a>', '<a href="/fr/">Meridian Industrial Co.</a>'),
     ('All rights reserved.', 'Tous droits réservés.'),
     ('href="/privacy.html">Privacy Notice</a>', 'href="/fr/privacy.html">Politique de confidentialité</a>'),
    ]
    for old, new in swaps:
        assert old in page, old[:70]
        page = page.replace(old, new)
    # intro, CTA text and meta: match on the start so small EN edits don't break the build
    page = re.sub(r'<p class="page-intro">.*?</p>',
                  '<p class="page-intro">Les références Garland que nous chiffrons le plus souvent, classées par application. Les lignes avec une référence sont des produits standard. '
                  'Les lignes marquées sur commande sont fabriquées en usine pour votre projet. Pour les fiches techniques ou les prix, utilisez le lien de demande sur chaque ligne.</p>', page, count=1)
    page = re.sub(r'(<div class="cta-band">.*?</h2>\n    )<p>.*?</p>',
                  lambda m: m.group(1) + "<p>Cette page présente une sélection. Dites-nous ce dont votre site a besoin et nous le trouverons dans la gamme complète, ou le fabriquerons. Nous répondons sous 24 heures.</p>",
                  page, count=1, flags=re.S)
    page = re.sub(r'<meta name="description" content="[^"]*" />',
                  '<meta name="description" content="Câbles Garland pour les mines, le transport, les communications et la sécurité : câbles de tir, énergie, instrumentation, données, fibre, radio, trafic, ferroviaire, alarme incendie et sécurité, ainsi que kits de jonction et connectique." />', page, count=1)
    open("fr/products.html", "w", encoding="utf-8").write(page)
    print("wrote fr/products.html")


if __name__ == "__main__":
    build()
