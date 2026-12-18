"""Builds products.html for meridianindustrialco.com from the product data below."""
from html import escape
from urllib.parse import quote

MAIL = "sales@meridianindustrialco.com"

# (application id, number, name)
APPS = [
    ("blasting", 1, "Blasting"),
    ("power", 2, "Power"),
    ("ic", 3, "Instrumentation and control"),
    ("data", 4, "Data and networks"),
    ("fibre", 5, "Fibre backbone"),
    ("control", 6, "Control room"),
    ("transport", 7, "Traffic and rail"),
    ("security", 8, "Fire alarm and security"),
    ("hardware", 9, "Also supplied"),
]

# Each family: anchor id, app id, short sidebar name, title, properties, description,
# rows = standard lines with a part number (from Madison Express stocked list, 25 Nov 2026),
# bto = lines built to order (no part number shown).
# Garland lines lead. Third-party lines (3M, R&M, Belden) resold via Madison Express are named at line level only, no logos.
FAMILIES = [
    dict(id="blasting", app="blasting", side="Blasting cable", title="Blasting cable",
         props=[],
         desc="Connecting wire and firing line for detonators and firing equipment, for open-pit and underground blasting. "
              "Every shot uses it, so you reorder it regularly. Send us your blast forecast and we plan supply around it.",
         rows=[("SF16RW100", "Shot fire cable, 0.6mm, 1 pair, red/white, PVC, 100m"),
               ("SF16RW500", "Shot fire cable, 0.6mm, 1 pair, red/white, PVC, 500m"),
               ("SF17WHRD100", "Shot fire cable, 0.7mm, 1 pair, figure-8, white/red, PVC, 100m"),
               ("SF3024YWYW100", "Shot fire cable, 2 core 30/0.24mm, flexible, PVC, 100m")],
         bto=["Other reel lengths"]),
    dict(id="power", app="power", side="Armoured power", title="Armoured power cable",
         props=["Steel-wire armour"],
         desc="Armoured power cable for mines, plants and power networks, single and multicore, copper or aluminium, "
              "from Garland's partner Elegar-Kerpen. Built to your voltage, size and armour. Send us your specification.",
         rows=[],
         bto=["LV armoured power cable, single and multicore",
              "MV armoured power cable",
              "Power cable for grid and distribution networks, copper or aluminium, built to your voltage"]),
    dict(id="ic-05", app="ic", side="Screened pairs, 0.5mm²", title="Instrumentation and control: screened pairs, 0.5mm²",
         props=[],
         desc="Overall foil-screened multipair cable for process control, measurement and sensor loops in plants and control rooms. "
              "Shown on 1000m drums. 100m and 500m drums also available for most sizes.",
         rows=[("MCP7031S1000", "Multi-pair, 7/0.30mm, 1 pair, overall screen, PVC, 1000m"),
               ("MCP7032S1000", "Multi-pair, 7/0.30mm, 2 pair, overall screen, PVC, 1000m"),
               ("MCP7033S1000", "Multi-pair, 7/0.30mm, 3 pair, overall screen, PVC, 1000m"),
               ("MCP7034S1000", "Multi-pair, 7/0.30mm, 4 pair, overall screen, PVC, 1000m"),
               ("MCP7036S1000", "Multi-pair, 7/0.30mm, 6 pair, overall screen, PVC, 1000m"),
               ("MCP7038S1000", "Multi-pair, 7/0.30mm, 8 pair, overall screen, PVC, 1000m"),
               ("MCP70310S1000", "Multi-pair, 7/0.30mm, 10 pair, overall screen, PVC, 1000m"),
               ("MCP70312S1000", "Multi-pair, 7/0.30mm, 12 pair, overall screen, PVC, 1000m")],
         bto=[]),
    dict(id="ic-15", app="ic", side="Screened pairs, 1.5mm²", title="Instrumentation and control: screened pairs, 1.5mm²",
         props=[],
         desc="Heavier conductor multipair cable for longer runs and higher-current control circuits. Overall foil screen.",
         rows=[("MCP7051S1000", "Multi-pair, 7/0.50mm, 1 pair, overall screen, PVC, 1000m"),
               ("MCP7052S1000", "Multi-pair, 7/0.50mm, 2 pair, overall screen, PVC, 1000m"),
               ("MCP7052ISACS1000", "Multi-pair, 7/0.50mm, 2 pair, individual and overall screen, PVC, 1000m"),
               ("MCP7054S1000", "Multi-pair, 7/0.50mm, 4 pair, overall screen, PVC, 1000m"),
               ("MCP7056S1000", "Multi-pair, 7/0.50mm, 6 pair, overall screen, PVC, 1000m"),
               ("MCP7058S1000", "Multi-pair, 7/0.50mm, 8 pair, overall screen, PVC, 1000m"),
               ("MCP70510S1000", "Multi-pair, 7/0.50mm, 10 pair, overall screen, PVC, 1000m"),
               ("MCP70512S500", "Multi-pair, 7/0.50mm, 12 pair, overall screen, PVC, 500m"),
               ("MCP70516S1000", "Multi-pair, 7/0.50mm, 16 pair, overall screen, PVC, 1000m")],
         bto=[]),
    dict(id="ic-triad", app="ic", side="Triads", title="Instrumentation and control: triads",
         props=[],
         desc="Twisted triad cable for thermocouple, RTD and 4-20 mA signal loops.",
         rows=[("MCT7031S1000", "Multi-triad, 7/0.30mm, 1 triad, overall screen, PVC, 1000m"),
               ("MCT7051S1000", "Multi-triad, 7/0.50mm, 1 triad, overall screen, PVC, 1000m"),
               ("MCT7056S500", "Multi-triad, 7/0.50mm, 6 triad, overall screen, PVC, 500m")],
         bto=["Multi-triad with individual and overall screen, for long runs in noisy plant areas"]),
    dict(id="ic-fieldbus", app="ic", side="Fieldbus and instrument pair", title="Instrumentation and control: fieldbus and instrument pair",
         props=[],
         desc="Belden cable for Profibus networks and single-pair instrument signals, for cable schedules that name the brand.",
         rows=[("3079A 0071000", "Belden 3079A, Profibus DP, 1 pair 22AWG, violet"),
               ("8760 0601000", "Belden 8760, 1 pair 18AWG, foil screen, chrome sheath")],
         bto=[]),
    dict(id="ic-armoured", app="ic", side="Armoured", title="Instrumentation and control: armoured",
         props=["Steel-wire armour"],
         desc="Steel-wire armoured pair and triad cable for burial, outdoor runs, underground mines and chemical plants. "
              "Built at the factory to your schedule of sizes and screens.",
         rows=[],
         bto=["Armoured multipair, overall screen, PVC/SWA/PVC",
              "Armoured multipair and multi-triad, individual and overall screen (AW series)"]),
    dict(id="ic-icon", app="ic", side="ICON range", title="Instrumentation and control: ICON range",
         props=[],
         desc="Standard and custom instrumentation and control cable from Elegar-Kerpen's ICON range, for harsh conditions. Send us your specification.",
         rows=[],
         bto=["ICON Base", "ICON Flex", "ICON Chem", "ICON Arctic", "ICON Safe", "ICON Bus"]),
    dict(id="data-multicore", app="data", side="Multicore screened", title="Data and networks: multicore screened",
         props=[],
         desc="Screened multicore cable for SCADA, site communications and control system wiring.",
         rows=[("MC74S300B", "Multi-conductor, 7/0.20mm, 4 core, screened, PVC, 300m"),
               ("MC76S500", "Multi-conductor, 7/0.20mm, 6 core, screened, PVC, 500m"),
               ("MC78S300B", "Multi-conductor, 7/0.20mm, 8 core, screened, PVC, 300m"),
               ("MC712S100", "Multi-conductor, 7/0.20mm, 12 core, screened, PVC, 100m"),
               ("MC736S500", "Multi-conductor, 7/0.20mm, 36 core, screened, PVC, 500m")],
         bto=[]),
    dict(id="data-multipair", app="data", side="Multipair screened", title="Data and networks: multipair screened",
         props=[],
         desc="Screened multipair cable for site networks and communications.",
         rows=[("MCP1S500", "Multi-pair, 7/0.20mm, 1 pair, screened, PVC, 500m"),
               ("MCP2S500", "Multi-pair, 7/0.20mm, 2 pair, screened, PVC, 500m"),
               ("MCP2ISGY500W", "Multi-pair, 7/0.25mm, 2 pair, individual screen, PVC, 500m"),
               ("MCP3S500", "Multi-pair, 7/0.20mm, 3 pair, screened, PVC, 500m"),
               ("MCP4S500", "Multi-pair, 7/0.20mm, 4 pair, screened, PVC, 500m"),
               ("MCP6S500", "Multi-pair, 7/0.20mm, 6 pair, screened, PVC, 500m"),
               ("MCP12S500", "Multi-pair, 7/0.20mm, 12 pair, screened, PVC, 500m")],
         bto=[]),
    dict(id="data-rs485", app="data", side="RS485", title="Data and networks: RS485",
         props=[],
         desc="Screened RS485 cable for field devices, meters and controllers. Underground versions for buried runs.",
         rows=[("MJ3000BK305", "RS485, 1 pair 22AWG, screened, PVC, black, 305m"),
               ("MJ3002BK305", "RS485, 2 pair 22AWG, screened, PVC, black, 305m"),
               ("MJ3000JF305", "RS485, 1 pair 22AWG, underground, black, 305m"),
               ("MJ3002JF305", "RS485, 2 pair 22AWG, underground, black, 305m"),
               ("MJ9001HFGY305", "RS485, 1 pair 24AWG, screened, LSZH, grey, 305m"),
               ("9841 0601000", "Belden 9841, RS485, 1 pair 24AWG"),
               ("9842 0601000", "Belden 9842, RS485, 2 pair 24AWG")],
         bto=[]),
    dict(id="data-cat6a", app="data", side="Fire-rated Cat6A", title="Data and networks: fire-rated Cat6A",
         props=["Fire rating", "Low smoke, zero halogen"],
         desc="Cat6A data cable that keeps working in a fire. Tested for circuit integrity to IEC 60331-23 for 120 minutes.",
         rows=[("SFTPL6AFIRERD305", "Cat6A S/FTP, 23 AWG, LSZH, red, IEC 60331-23 (120 min), 305m")],
         bto=["100m reels"]),
    dict(id="data-lan", app="data", side="Cat6 and Cat6A LSZH", title="Data and networks: Cat6 and Cat6A, low smoke",
         props=["Low smoke, zero halogen"],
         desc="Network cable for control rooms, plant buildings and offices, with low smoke, zero halogen sheaths. "
              "Grey shown. Other sheath colours available.",
         rows=[("FTPL6AHFGY305", "Cat6A, 4 pair, F/UTP, LSZH, grey, 305m"),
               ("FTPL6AHFGY500", "Cat6A, 4 pair, F/UTP, LSZH, grey, 500m"),
               ("UFTPL6AHFGY305", "Cat6A, 4 pair, U/FTP, 23 AWG, LSZH, grey, 305m"),
               ("UTPL6AHFGY305A", "Cat6A, 4 pair, U/UTP, LSZH, grey, 305m"),
               ("SFTPL76AHFGY305", "Cat7 and Cat6A, S/FTP, 23 AWG, LSZH, grey, 305m"),
               ("UTPL6HFGY305RBB", "Cat6, 4 pair, UTP, LSZH, grey, 305m"),
               ("1685ENH.03500", "Belden 10GX Cat6A, F/FTP, LSZH, violet, 500m")],
         bto=[]),
    dict(id="data-external", app="data", side="External and armoured", title="Data and networks: external and armoured",
         props=["Water blocking", "Steel-wire armour"],
         desc="Outdoor data and communications cable for underground ducts and long outdoor runs. "
              "Jelly filling keeps water out. One Cat6 line adds steel-wire armour for direct burial.",
         rows=[("UTPL6JFSWANYA1000", "Cat6, 4 pair, UTP, jelly filled, SWA/PE/nylon, 1000m"),
               ("UTPL6JFBK305", "Cat6, 4 pair, UTP, jelly filled, PE, 305m"),
               ("FTPL6AJFBK305", "Cat6A, 4 pair, F/UTP, jelly filled, PE, 305m"),
               ("UTPL6PP500", "Cat6, 4 pair, UTP, poly/poly, 500m"),
               ("FTPL6PP305", "Cat6, 4 pair, FTP, poly/poly, 305m"),
               ("MCP2SJFP500", "Multi-pair, 7/0.20mm, 2 pair, screened, jelly filled, poly, 500m"),
               ("MCP2ISJFP500", "Multi-pair, 7/0.25mm, 2 pair, individual screen, jelly filled, poly, 500m"),
               ("MCP3SJFP500", "Multi-pair, 7/0.20mm, 3 pair, screened, jelly filled, poly, 500m"),
               ("MC146JFPP500", "Multi-conductor, 14/0.20mm, 6 core, jelly filled, poly/poly, 500m")],
         bto=["Underground telephone cable, 10 to 100 pair, jelly filled"]),
    dict(id="data-coax", app="data", side="Radio and coax", title="Data and networks: radio and coax",
         props=[],
         desc="Low-loss coax for site radio, antennas and wireless links, and 75 ohm coax for video.",
         rows=[("CC213500", "Coax, RG213, 50 ohm, low loss, 500m"),
               ("CC400BK305W", "Coax, RF400 type, 50 ohm, wireless, black, 305m"),
               ("CC58300B", "Coax, RG58, 50 ohm, low loss, 300m"),
               ("CC11QS300", "Coax, RG11, 75 ohm, quad screen, 300m"),
               ("CC6QS305RBW", "Coax, RG6, 75 ohm, quad screen, 305m"),
               ("CC59100", "Coax, RG59, 75 ohm, 100m")],
         bto=[]),
    dict(id="fibre", app="fibre", side="Outdoor fibre", title="Fibre backbone: outdoor loose tube",
         props=[],
         desc="Loose tube fibre with a PE and nylon sheath for site-wide backbones in duct.",
         rows=[("GLTSM1AB006BE", "Fibre, OS2 single mode G652.D, 6 fibres, outdoor loose tube, PE/NY"),
               ("GLTSM1AB012BE", "Fibre, OS2 single mode G652.D, 12 fibres, outdoor loose tube, PE/NY"),
               ("GLTSM1AB024BE", "Fibre, OS2 single mode G652.D, 24 fibres, outdoor loose tube, PE/NY"),
               ("GLTSM1AB048BE", "Fibre, OS2 single mode G652.D, 48 fibres, outdoor loose tube, PE/NY"),
               ("GLTOM3AB012BE", "Fibre, OM3 multimode, 12 fibres, outdoor loose tube, PE/NY"),
               ("GLTOM4AB012BE", "Fibre, OM4 multimode, 12 fibres, outdoor loose tube, PE/NY"),
               ("GLTOM4AB024BE", "Fibre, OM4 multimode, 24 fibres, outdoor loose tube, PE/NY")],
         bto=["Higher fibre counts"]),
    dict(id="fibre-armoured", app="fibre", side="Armoured fibre", title="Fibre backbone: armoured fibre",
         props=["Steel-tape armour", "Rodent and termite protection"],
         desc="Armoured fibre for direct burial and exposed runs between pit, plant and shaft.",
         rows=[("GLTSM1AH012BK", "Armoured fibre, OS2 single mode, 12 fibres, PE/NY/CSTA/PE"),
               ("GLTOM4AH012BK", "Armoured fibre, OM4 multimode, 12 fibres, PE/NY/CSTA/PE")],
         bto=["Armoured fibre, single mode and multimode, other fibre counts",
              "Non-metallic armoured fibre for high fibre counts"]),
    dict(id="fibre-micro", app="fibre", side="Micro loose tube", title="Fibre backbone: micro loose tube",
         props=[],
         desc="Compact outdoor fibre for crowded ducts. FRP versions add a glass-reinforced strength member for longer pulls.",
         rows=[("GLTSM1GB012BE", "Fibre, single mode G652.D, 12 fibres, micro loose tube, PE/NY"),
               ("GLTSM1GB024BE", "Fibre, single mode G652.D, 24 fibres, micro loose tube, PE/NY"),
               ("GLTSM1GB048BE", "Fibre, single mode G652.D, 48 fibres, micro loose tube, PE/NY"),
               ("GLTSM1GS012BE", "Fibre, single mode G652.D, 12 fibres, micro loose tube, PE/NY/FRP/PE"),
               ("GLTSM1GS024BE", "Fibre, single mode G652.D, 24 fibres, micro loose tube, PE/NY/FRP/PE"),
               ("GLTSM1GS048BE", "Fibre, single mode G652.D, 48 fibres, micro loose tube, PE/NY/FRP/PE"),
               ("GLTOM4GB012BE", "Fibre, OM4 multimode, 12 fibres, micro loose tube, PE/NY")],
         bto=[]),
    dict(id="fibre-fire", app="fibre", side="Fire-rated fibre", title="Fibre backbone: fire-rated fibre",
         props=["Fire rating", "Low smoke, zero halogen"],
         desc="Fibre that keeps a communication path open in a fire. Fire rated to IEC 60331-25 for 120 minutes.",
         rows=[("GLTSM1RC006RD", "Fire-rated fibre, OS2 single mode, 6 fibres, LSZH, IEC 60331-25 (120 min)")],
         bto=["Fire-rated fibre, 12 fibres, single mode, OM3 or OM4"]),
    dict(id="control-room", app="control", side="Indoor fibre and patch cords", title="Control room: indoor fibre and patch cords",
         props=["Low smoke, zero halogen"],
         desc="Low smoke, zero halogen tight buffer fibre and patch cords where the network comes together. "
              "For fire-rated Cat6A and fibre, see Data and networks and Fibre backbone.",
         rows=[("GTBSM2AC06YW-A", "Tight buffer fibre, single mode, 6 fibres, LSZH, yellow"),
               ("GTBSM2AC12YW-A", "Tight buffer fibre, single mode, 12 fibres, LSZH, yellow"),
               ("GTBSM2AC24YW-A", "Tight buffer fibre, single mode, 24 fibres, LSZH, yellow"),
               ("GTBOM4AC12VT-A", "Tight buffer fibre, OM4 multimode, 12 fibres, LSZH, violet"),
               ("GTBOM4AC24VT-A", "Tight buffer fibre, OM4 multimode, 24 fibres, LSZH, violet")],
         bto=["Cat6A patch cords, LSZH, made to length",
              "Armoured patch cords",
              "Pre-terminated fibre assemblies, single and multimode"]),
    dict(id="hardware", app="hardware", side="Racks and fibre panels", title="Also supplied: racks, fibre panels and enclosures",
         props=[],
         desc="Hardware, not cable. We supply it with your cable order to terminate and protect the network, from the fibre panel to the field enclosure.",
         rows=[("MT30903B", "1RU sliding fibre panel (FOBOT), 24/48 fibres, black"),
               ("MT30904B", "1RU fixed fibre panel (FOBOT), 24/48 fibres, black"),
               ("MTOBPW6O", "Outdoor fibre wall box, 6 fibres, IP55"),
               ("GDR6U600X600WGD", "Wall cabinet, 6RU, 600 x 600mm, glass door"),
               ("GDR12U600X600WGD", "Wall cabinet, 12RU, 600 x 600mm, glass door"),
               ("GDR18U600X600WGDS", "Wall cabinet, 18RU, 600 x 600mm, glass door, swing frame"),
               ("GDR27U600X600FGD", "Floor rack, 27RU, 600 x 600mm, glass front, metal rear"),
               ("GDR42U600X800FGD", "Floor rack, 42RU, 600 x 800mm, glass front, metal rear"),
               ("GDR45U600X800FGD", "Floor rack, 45RU, 600 x 800mm, glass front, metal rear"),
               ("GDR45U800X1000FMD", "Server rack, 45RU, 800 x 1000mm, mesh front and rear")],
         bto=["Fibre splice closures, 24 to 1,152 fibres",
              "IP65 enclosures, rack mount or DIN rail, sized to order"]),
    dict(id="jointing", app="hardware", side="Cable jointing and repair", title="Also supplied: cable jointing and repair",
         props=[],
         desc="3M resin joint kits, tapes and putty for jointing and repairing cable on site. Keep them on hand with your cable stock.",
         rows=[("3M92-NBA1", "3M Scotchcast resin joint kit, cable diameter 10 to 22mm"),
               ("3M92-NBA2", "3M Scotchcast resin joint kit, cable diameter 12 to 25mm"),
               ("3M92-NBA3", "3M Scotchcast resin joint kit, cable diameter 13 to 32mm"),
               ("3M23-25", "3M Scotch 23 rubber splicing tape, 25mm x 9.15m"),
               ("3M70H", "3M Scotch 70 self-fusing silicone tape, grey, 25mm x 9.15m"),
               ("3MSCOTCHFIL", "3M Scotchfil insulation putty, 38mm x 1.5m"),
               ("3M33PLUS-20", "3M Scotch Super 33+ vinyl tape, black, 19mm x 20m"),
               ("3M27", "3M Scotch 27 glass cloth tape, white, 12mm x 20m"),
               ("3M35-RD", "3M Scotch 35 colour coding tape, 19mm x 20m (red, blue, green, white)")],
         bto=[]),
    dict(id="connectivity", app="hardware", side="Copper connectivity", title="Also supplied: copper connectivity",
         props=[],
         desc="R&M jacks, plugs and panels to terminate Cat6 and Cat6A cable, including field-mountable plugs and a DIN rail module for control panels.",
         rows=[("R813505", "R&M Cat6A jack, RJ45, screened"),
               ("R813507", "R&M Cat6A jack, RJ45, unscreened"),
               ("R312231", "R&M FM45 RJ45 plug, screened, field mountable"),
               ("R815651", "R&M FM45 ISO component-rated Cat6A plug"),
               ("R813483", "R&M 19-inch 1U patch panel, Cat6 and Cat6A"),
               ("R314000", "R&M DRM45 DIN rail module"),
               ("R837034", "R&M keystone adapter, Cat6 and Cat6A"),
               ("R795821", "R&M surface box, 1 port, shuttered, white"),
               ("R795822", "R&M surface box, 2 port, shuttered, white")],
         bto=[]),
    dict(id="traffic", app="transport", side="Loop detector and feeder", title="Traffic and rail: loop detector and feeder cable",
         props=["Water blocking"],
         desc="Cable for vehicle detection loops and traffic signals on roads, haul roads, gates and tunnel approaches.",
         rows=[("MC7051XLPE500", "Loop detector cable, 7/0.50mm, 1 core, XLPE, 500m"),
               ("MC7051XLPE1000", "Loop detector cable, 7/0.50mm, 1 core, XLPE, 1000m"),
               ("MC7052JFSTD500", "Loop feeder cable, 7/0.50mm, 1 pair, jelly filled, 500m"),
               ("MC7054JFSTD500", "Loop feeder cable, 7/0.50mm, 2 pair, jelly filled, 500m"),
               ("MC7056JFSTD500", "Loop feeder cable, 7/0.50mm, 3 pair, jelly filled, 500m"),
               ("MC7058JFSTD500", "Loop feeder cable, 7/0.50mm, 4 pair, jelly filled, 500m")],
         bto=["Multicore traffic signal cable, built to your core count and colour code"]),
    dict(id="rail", app="transport", side="Rail signalling", title="Traffic and rail: rail signalling cable",
         props=[],
         desc="Signalling and communications cable for rail, designed to your project specification.",
         rows=[],
         bto=["Rail signalling cable, multicore, PVC/PVC",
              "Rail communications cable, multipair, overall screen, PE/PVC"]),
    dict(id="fire-alarm", app="security", side="Fire alarm", title="Fire alarm and security: fire alarm cable",
         props=["Low smoke, zero halogen"],
         desc="Red low smoke, zero halogen cable for alarm, detection and public address circuits.",
         rows=[("MC7032FRHFRD200", "Fire alarm cable, 2 core 0.75mm², LSZH, red, 200m")],
         bto=["Fire alarm cable, 2 core 1.0mm²",
              "Fire alarm cable with overall screen",
              "500m drums"]),
    dict(id="security-multicore", app="security", side="Access control and alarm", title="Fire alarm and security: access control and alarm cable",
         props=[],
         desc="Multicore and figure-8 cable for access control, door hardware, alarm panels, sirens and intercoms.",
         rows=[("MC144S500", "Security cable, 4 core 14/0.20mm, screened, 500m"),
               ("MC147S500", "Security cable, 7 core 14/0.20mm, screened, 500m"),
               ("MC146GY500", "Security cable, 6 core 14/0.20mm, grey, 500m"),
               ("MC148GY250", "Security cable, 8 core 14/0.20mm, grey, 250m"),
               ("MC144JFPP300W", "Security cable, 4 core 14/0.20mm, jelly filled, poly, 300m"),
               ("TCW24BKWH500", "Figure-8, 24/0.20mm, black/white, 500m")],
         bto=[]),
    dict(id="cctv", app="security", side="Composite", title="Fire alarm and security: composite cable",
         props=[],
         desc="Several cables in one sheath, so one pull serves a camera or a door. For coax, see Data and networks.",
         rows=[("UTPL5ECOM24250", "Composite, Cat5e + figure-8 24/0.20mm power, black, 250m"),
               ("GCC2011-0408GN200", "Composite security cable, 6 core screened + 4 core + 6 core + figure-8, 200m"),
               ("GCC2302-0080GN200", "Composite security cable, 2 pair IS + 4 core + 6 core + figure-8, 200m")],
         bto=["RG59 coax + power composite for analogue CCTV"]),
]


def enquire(part, desc):
    subj = part if part else desc
    return f'<a href="mailto:{MAIL}?subject=Enquiry: {escape(quote(subj, safe=" ,./()-"), quote=True)}" class="enquire-link">Enquire</a>'


def family_html(f):
    app = next(a for a in APPS if a[0] == f["app"])
    props = "".join(f'<span class="prop-tag">{escape(p)}</span>' for p in f["props"])
    rows = []
    for part, desc in f["rows"]:
        rows.append(f'            <tr><td class="td-part">{escape(part)}</td><td class="td-name">{escape(desc)}</td><td class="td-action">{enquire(part, desc)}</td></tr>')
    for desc in f.get("bto", []):
        rows.append(f'            <tr class="tr-bto"><td class="td-part td-req">Built to order</td><td class="td-name">{escape(desc)}</td><td class="td-action">{enquire(None, desc)}</td></tr>')
    return f'''
      <div class="family-block" id="{f["id"]}" data-app="{f["app"]}">
        <div class="family-header">
          <div class="family-tags"><span class="app-tag">{escape(app[2])}</span>{props}</div>
          <h2 class="family-name">{escape(f["title"])}</h2>
          <p class="family-desc">{escape(f["desc"])}</p>
        </div>
        <table class="product-table">
          <thead><tr><th>Part No.</th><th>Description</th><th>Enquire</th></tr></thead>
          <tbody>
{chr(10).join(rows)}
          </tbody>
        </table>
      </div>'''


def sidebar_html():
    out = []
    for app_id, num, name in APPS:
        out.append(f'      <p class="sidebar-group">{escape(name)}</p>')
        for f in FAMILIES:
            if f["app"] == app_id:
                out.append(f'      <a href="#{f["id"]}" class="sidebar-link">{escape(f["side"])}</a>')
    return "\n".join(out)


def filters_html():
    btns = ['    <button class="filter-btn active" data-filter="all">All products</button>']
    for app_id, num, name in APPS:
        btns.append(f'    <button class="filter-btn" data-filter="{app_id}">{escape(name)}</button>')
    return "\n".join(btns)


CSS = r"""
    :root {
      --ink:     #0B1D33;
      --navy:    #1F497D;
      --indigo:  #2C318E;
      --steel:   #5B7FA8;
      --sky:     #9DB9DC;
      --ice:     #DCE6F2;
      --mist:    #F1F5FA;
      --slate:   #5A6573;
      --white:   #FFFFFF;
      --display: 'Cormorant Garamond', Georgia, serif;
      --body:    'DM Sans', system-ui, sans-serif;
    }
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; }
    body {
      background: var(--white);
      color: var(--ink);
      font-family: var(--body);
      font-size: 15px;
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
      overflow-x: hidden;
    }

    /* Nav */
    nav {
      position: fixed; top: 0; left: 0; right: 0; z-index: 100;
      display: flex; align-items: center; justify-content: space-between;
      padding: 0 5vw; height: 64px;
      background: rgba(11,29,51,0.96);
      backdrop-filter: blur(10px);
      border-bottom: 1px solid rgba(157,185,220,0.18);
    }
    .nav-logo {
      font-size: 0.75rem; font-weight: 600; letter-spacing: 0.22em; text-transform: uppercase;
      color: var(--white); text-decoration: none;
    }
    .nav-right { display: flex; align-items: center; gap: 2rem; }
    .nav-link {
      font-size: 0.68rem; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase;
      color: var(--sky); text-decoration: none;
    }
    .nav-link:hover { color: var(--white); }
    .nav-cta {
      font-size: 0.7rem; font-weight: 600; letter-spacing: 0.16em; text-transform: uppercase;
      color: var(--white); background: var(--indigo); text-decoration: none;
      padding: 0.6rem 1.4rem; transition: background 0.2s;
    }
    .nav-cta:hover { background: var(--navy); }

    /* Header */
    .page-header { background: var(--ink); color: var(--white); padding: 128px 5vw 64px; }
    .page-header-inner { max-width: 1200px; margin: 0 auto; }
    .page-eyebrow {
      display: flex; align-items: center; gap: 1rem;
      font-size: 0.7rem; font-weight: 500; letter-spacing: 0.26em; text-transform: uppercase;
      color: var(--sky); margin-bottom: 1.4rem;
    }
    .page-eyebrow::before { content: ''; width: 36px; height: 1px; background: var(--sky); }
    .page-title {
      font-family: var(--display); font-size: clamp(2.5rem, 5vw, 4rem); font-weight: 500; line-height: 1.08;
      margin-bottom: 1.4rem; max-width: 820px;
    }
    .page-title em { font-style: italic; color: var(--sky); }
    .page-intro { font-size: 1rem; font-weight: 300; color: var(--ice); max-width: 620px; line-height: 1.75; }

    /* Filters */
    .filter-bar {
      background: var(--mist); border-bottom: 1px solid var(--ice);
      padding: 1.4rem 5vw; display: flex; gap: 0.5rem; flex-wrap: wrap;
    }
    .filter-btn {
      font-family: var(--body); font-size: 0.72rem; font-weight: 500; letter-spacing: 0.06em;
      color: var(--navy); background: var(--white); border: 1px solid var(--ice);
      padding: 0.45rem 0.95rem; cursor: pointer; transition: all 0.18s;
    }
    .filter-btn:hover { border-color: var(--indigo); color: var(--indigo); }
    .filter-btn.active { background: var(--indigo); border-color: var(--indigo); color: var(--white); }

    /* Layout */
    .products-layout {
      display: grid; grid-template-columns: 230px 1fr;
      max-width: 1200px; margin: 0 auto; padding: 3.5rem 5vw 6rem;
    }
    .sidebar {
      position: sticky; top: 88px; height: fit-content;
      padding-right: 2rem; border-right: 1px solid var(--ice);
    }
    .sidebar-group {
      display: flex; align-items: center; gap: 0.55rem;
      font-size: 0.66rem; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase;
      color: var(--ink); margin: 1.2rem 0 0.35rem;
    }
    .sidebar-group:first-child { margin-top: 0; }
    .sidebar-group b, .app-tag b {
      display: inline-flex; align-items: center; justify-content: center;
      width: 1.35rem; height: 1.35rem; border-radius: 50%;
      background: var(--indigo); color: var(--white); font-size: 0.66rem; letter-spacing: 0;
    }
    .sidebar-link {
      display: block; font-size: 0.82rem; color: var(--slate); text-decoration: none;
      padding: 0.28rem 0 0.28rem 0.75rem; margin-left: 0.6rem;
      border-left: 2px solid var(--ice); transition: color 0.18s, border-color 0.18s;
    }
    .sidebar-link:hover { color: var(--ink); border-left-color: var(--steel); }
    .sidebar-link.active { color: var(--indigo); border-left-color: var(--indigo); font-weight: 500; }
    .sidebar-enquiry { font-size: 0.8rem; color: var(--slate); line-height: 1.6; margin-top: 2rem; }
    .sidebar-enquiry a { color: var(--indigo); font-weight: 500; text-decoration: none; }

    /* Families */
    .families { padding-left: 3rem; min-width: 0; }
    .family-block { margin-bottom: 3.8rem; scroll-margin-top: 88px; }
    .family-header { margin-bottom: 1.2rem; padding-bottom: 1rem; border-bottom: 2px solid var(--ink); }
    .family-tags { display: flex; gap: 0.4rem; flex-wrap: wrap; margin-bottom: 0.8rem; align-items: center; }
    .app-tag {
      display: inline-flex; align-items: center; gap: 0.45rem;
      font-size: 0.66rem; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase;
      color: var(--indigo); margin-right: 0.4rem;
    }
    .prop-tag { font-size: 0.78rem; color: var(--slate); }
    .prop-tag::before { content: '\00B7'; color: var(--steel); margin: 0 0.5rem 0 0.1rem; }
    .family-name { font-family: var(--display); font-size: 1.75rem; font-weight: 600; line-height: 1.15; margin-bottom: 0.5rem; }
    .family-desc { font-size: 0.9rem; color: var(--slate); line-height: 1.7; max-width: 680px; }

    /* Tables */
    .product-table { width: 100%; border-collapse: collapse; }
    .product-table th {
      font-size: 0.64rem; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase;
      color: var(--steel); text-align: left; padding: 0.5rem 0.75rem 0.5rem 0;
      border-bottom: 1px solid var(--ice);
    }
    .product-table th:last-child { text-align: right; }
    .product-table tbody tr { border-bottom: 1px solid var(--ice); transition: background 0.15s; }
    .product-table tbody tr:hover { background: var(--mist); }
    .product-table td { padding: 0.7rem 0.75rem 0.7rem 0; vertical-align: middle; }
    .td-part {
      font-family: 'DM Mono', 'Courier New', monospace; font-size: 0.8rem;
      color: var(--indigo); white-space: nowrap; width: 190px;
    }
    .td-req { font-family: var(--body); font-style: italic; color: var(--steel); }
    .td-name { font-size: 0.88rem; color: var(--ink); }
    .td-action { text-align: right; white-space: nowrap; }
    .enquire-link {
      font-size: 0.68rem; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase;
      color: var(--indigo); text-decoration: none; border: 1px solid var(--ice);
      padding: 0.3rem 0.7rem; display: inline-block; transition: all 0.18s;
    }
    .enquire-link:hover { background: var(--indigo); border-color: var(--indigo); color: var(--white); }

    /* CTA */
    .cta-band { background: var(--ink); color: var(--white); padding: 5rem 5vw; text-align: center; }
    .cta-band h2 { font-family: var(--display); font-size: clamp(1.9rem, 3.6vw, 2.8rem); font-weight: 500; line-height: 1.15; margin-bottom: 0.9rem; }
    .cta-band h2 em { font-style: italic; color: var(--sky); }
    .cta-band p { font-size: 1rem; font-weight: 300; color: var(--ice); margin-bottom: 2.2rem; }
    .cta-button {
      display: inline-block; font-size: 0.72rem; font-weight: 600; letter-spacing: 0.18em; text-transform: uppercase;
      color: var(--ink); background: var(--white); padding: 1rem 2.4rem; text-decoration: none; transition: background 0.2s;
    }
    .cta-button:hover { background: var(--ice); }

    footer {
      background: var(--ink); padding: 2rem 5vw; border-top: 1px solid rgba(157,185,220,0.18);
      display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap;
      font-size: 0.72rem; color: var(--steel);
    }
    footer a { color: var(--ice); text-decoration: none; font-weight: 600; letter-spacing: 0.2em; text-transform: uppercase; font-size: 0.68rem; }
    footer a.footer-privacy { font-weight: 400; letter-spacing: normal; text-transform: none; font-size: 0.72rem; margin-left: 1.2rem; }
    footer a.footer-privacy:hover { color: var(--white); }

    .lang-switch { display: flex; align-items: center; gap: 0.5rem; font-size: 0.66rem; font-weight: 500; letter-spacing: 0.14em; }
    .lang-opt { color: var(--sky); text-decoration: none; }
    .lang-opt:hover { color: var(--white); }
    .lang-opt.active { color: var(--white); font-weight: 600; }
    .lang-sep { color: var(--steel); }

    @media (max-width: 860px) {
      .products-layout { grid-template-columns: 1fr; padding: 2.5rem 16px 4rem; }
      .sidebar { display: none; }
      .families { padding-left: 0; }
      .product-table th:first-child, .product-table td:first-child { display: none; }
      .page-header { padding: 104px 16px 48px; }
      .filter-bar { padding: 1.2rem 16px; }
      nav { padding: 0 16px; }
      .nav-link { display: none; }
      .nav-logo { font-size: 0.66rem; letter-spacing: 0.14em; white-space: nowrap; }
      .nav-cta { display: none; }
      .nav-right { gap: 1rem; }
      .cta-band { padding: 4rem 16px; }
      footer { flex-direction: column; align-items: flex-start; padding: 1.8rem 16px; }
      footer a.footer-privacy { display: block; margin: 0.5rem 0 0; }
    }
"""

JS = r"""
    const filterBtns = document.querySelectorAll('.filter-btn');
    const blocks = document.querySelectorAll('.family-block');
    filterBtns.forEach(btn => btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const f = btn.dataset.filter;
      blocks.forEach(b => { b.style.display = (f === 'all' || b.dataset.app === f) ? '' : 'none'; });
    }));

    const links = document.querySelectorAll('.sidebar-link');
    const obs = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          links.forEach(l => l.classList.remove('active'));
          const a = document.querySelector(`.sidebar-link[href="#${e.target.id}"]`);
          if (a) a.classList.add('active');
        }
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    blocks.forEach(b => obs.observe(b));
"""

PAGE = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Product Range | Meridian Industrial Co.</title>
  <meta name="description" content="Garland cable for mining, transport, communications and security: blasting cable, power, instrumentation, data, fibre, radio, traffic, rail, fire alarm and security cable, plus jointing kits and connectivity." />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=DM+Sans:wght@300;400;500;600&display=swap" rel="stylesheet" />
  <style>{CSS}  </style>
  <!-- Umami analytics: no cookies -->
  <script defer src="https://cloud.umami.is/script.js" data-website-id="94bee893-eeed-4368-afdb-194bfc29fc61"></script>
</head>
<body>

  <nav>
    <a href="/" class="nav-logo">Meridian Industrial Co.</a>
    <div class="nav-right">
      <a href="/" class="nav-link">Home</a>
      <div class="lang-switch"><a href="/products.html" class="lang-opt active">EN</a><span class="lang-sep">|</span><a href="/fr/products.html" class="lang-opt">FR</a></div>
      <a href="mailto:{MAIL}" class="nav-cta">Make an Enquiry</a>
    </div>
  </nav>

  <header class="page-header">
    <div class="page-header-inner">
      <p class="page-eyebrow">Product Range</p>
      <h1 class="page-title">Every cable your operation depends on, <em>from one supplier.</em></h1>
      <p class="page-intro">The Garland lines we quote most often, grouped by application. Lines with a part number are standard products. Lines marked built to order are made at the factory for your project. For datasheets or pricing, use the enquiry link on any line.</p>
    </div>
  </header>

  <div class="filter-bar">
{filters_html()}
  </div>

  <div class="products-layout">
    <aside class="sidebar">
{sidebar_html()}
      <div class="sidebar-enquiry">
        <p>Don't see what you need?<br><a href="mailto:{MAIL}">Contact us.</a> Garland builds to order.</p>
      </div>
    </aside>

    <div class="families">{''.join(family_html(f) for f in FAMILIES)}

    </div>
  </div>

  <div class="cta-band">
    <h2>Need a specification outside this range?<br><em>Garland builds to order.</em></h2>
    <p>This page shows a selection. Tell us what your site needs and we'll find it in the full range, or build it. We respond within 24 hours.</p>
    <a href="mailto:{MAIL}" class="cta-button">Make an Enquiry</a>
  </div>

  <footer>
    <a href="/">Meridian Industrial Co.</a>
    <span>© 2026 Meridian Industrial Co. All rights reserved. <a class="footer-privacy" href="/privacy.html">Privacy Notice</a></span>
  </footer>

  <script>{JS}  </script>

</body>
</html>
"""

if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "products.html"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(PAGE)
    print("wrote", out)
