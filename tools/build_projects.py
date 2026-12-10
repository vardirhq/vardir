#!/usr/bin/env python3
"""Generate the project pages at prosjekter/<slug>/index.html.

The site itself has no build step: the generated pages are committed.
Edit the PROJECTS data below (or assets/css/project.css for the shared
skeleton) and run:

    python3 tools/build_projects.py

The hero screenshot on each page is the same hand-built mock-up as the
project's card on the home page; it is read from index.html, so changing
a card there changes the project page on the next run.
"""

import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "prosjekter")

GH = "https://github.com/vardirhq/"


def esc(s):
    return html.escape(s, quote=True)


def t(tag, pair, cls=None, extra=""):
    """An element with Norwegian text and the English in data-en."""
    no, en = pair
    c = f' class="{cls}"' if cls else ""
    if no == en:
        return f"<{tag}{c}{extra}>{esc(no)}</{tag}>"
    return f'<{tag}{c}{extra} data-en="{esc(en)}">{esc(no)}</{tag}>'


# ── Screenshots from the home page ──────────────────────────────────────────

def read_mocks():
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    mocks = {}
    for m in re.finditer(
        r'<a href="[^"]*"[^>]*class="card[^"]*">\s*(.*?)\s*<div class="card-body">.*?<h3>(.*?)</h3>',
        src, re.S):
        mocks[m.group(2)] = m.group(1)
    m = re.search(r'<div class="flagship-media">(.*?)</div>\s*<div class="flagship-body">', src, re.S)
    mocks["Borough"] = m.group(1)
    for k in mocks:
        mocks[k] = mocks[k].replace('src="assets/', 'src="../../assets/')
    return mocks


# ── Shared bits ─────────────────────────────────────────────────────────────

HEX = ('<svg viewBox="0 0 100 100" width="{s}" height="{s}" aria-hidden="true">'
       '<path d="M88 50 L69 82.9 L31 82.9 L12 50 L31 17.1 L69 17.1 Z M73 50 L61.5 69.9 L38.5 69.9 L27 50 L38.5 30.1 L61.5 30.1 Z" fill="currentColor" fill-rule="evenodd"/>'
       '<path d="M69 17.1 L88 50 L50 50 Z" fill="#5856E0"/></svg>')

FONT = "https://fonts.googleapis.com/css2?{}&display=swap"


def fonts(*families):
    return FONT.format("&".join("family=" + f for f in families))


def dots(colors):
    return "".join(f'<span class="dot" style="background:{c}"></span>' for c in colors)


# ── The projects (order = order on the home page) ───────────────────────────

PROJECTS = [
    # ------------------------------------------------------------------ Borough
    dict(
        slug="borough", name="Borough",
        tag=("Spill · Byggespill", "Game · City builder"),
        tagline=("Bygg en by i ditt eget tempo.", "Build a town at your own pace."),
        lead=("Et rolig byggespill for mobil og PC, laget på min egen spillmotor, Sindri. Legg ut veier og hus, og se byen vokse frem.",
              "A calm city builder for phone and desktop, made on my own game engine, Sindri. Lay down roads and houses, and watch the town grow."),
        cta=("https://vardirhq.github.io/borough/", ("Spill i nettleseren", "Play in your browser")),
        alt=("../sindri/", ("Om motoren", "About the engine")),
        statement=("Lykke 84 %. 1 240 innbyggere. Og plass til ett hus til.",
                   "Happiness 84%. 1,240 residents. And room for one more house."),
        statement_small=("Fra spillets egen statuslinje", "From the game's own status bar"),
        features_title=("Et byggespill uten stress.", "A city builder without the stress."),
        features=[
            ("⌂", ("Rolig tempo", "A calm pace"), ("Et rolig byggespill: legg ut gater, hus og trær, og se byen fylle seg med liv.", "A calm city builder: lay out streets, houses and trees, and watch the town fill with life.")),
            ("▣", ("Mobil og PC", "Phone and desktop"), ("Laget for både fingre og mus, så du kan bygge videre der du er.", "Made for fingers and a mouse alike, so you can keep building wherever you are.")),
            ("▶", ("Rett i nettleseren", "Right in the browser"), ("Ingen nedlasting og ingen konto. Åpne lenken og begynn å bygge.", "No download and no account. Open the link and start building.")),
            ("◆", ("Laget på Sindri", "Made on Sindri"), ("Kjører på Sindri, spillmotoren jeg har skrevet selv i Rust.", "Runs on Sindri, the game engine I wrote myself in Rust.")),
        ],
        specs=[(("Sjanger", "Genre"), ("Byggespill", "City builder")),
               (("Plattform", "Platform"), ("Nettleser · mobil · PC", "Browser · phone · desktop")),
               (("Motor", "Engine"), ("Sindri", "Sindri")),
               (("Utvikler", "Developer"), ("Vardir, Halden", "Vardir, Halden"))],
        final=("Byen venter.", "The town is waiting."),
        fonts=fonts("Hanken+Grotesk:wght@500;600;700;800", "JetBrains+Mono:wght@400;700"),
        theme="""
  --bg:#F2F1EC; --fg:#15181D; --muted:#55605A; --surface:#FFFFFF; --line:rgba(21,24,29,0.12);
  --accent:#4E8A45; --accent-ink:#FFFFFF; --hero-bg:#8DBB78; --hero-fg:#15181D; --hero-muted:#24331F;
  --band-bg:#D9805F; --band-fg:#FFF8EE;
  --font-display:'Hanken Grotesk',sans-serif; --font-body:'Hanken Grotesk',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:800; --radius:22px; --radius-sm:14px; --shot-radius:20px;
  --shot-shadow:0 8px 0 rgba(21,24,29,0.25), 0 40px 70px -30px rgba(21,24,29,0.6);""",
        css="""
.hero-backdrop { background-image:linear-gradient(rgba(255,255,255,0.13) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,0.13) 1px,transparent 1px); background-size:40px 40px; }
.bd-road { position:absolute; left:0; right:0; bottom:9%; height:46px; background:#6B6F76; }
.bd-road::after { content:''; position:absolute; left:0; right:0; top:50%; height:3px; background:repeating-linear-gradient(90deg,#E8E3D2 0 22px,transparent 22px 44px); }
.bd-b { position:absolute; border-radius:6px; box-shadow:0 6px 0 rgba(0,0,0,0.18); }
.bd-tree { position:absolute; width:34px; height:34px; border-radius:50%; background:#4E8A45; box-shadow:0 4px 0 rgba(0,0,0,0.2); }
.eyebrow { color:#24331F; }
.btn { box-shadow:0 5px 0 rgba(21,24,29,0.28); }
.btn:hover { transform:translateY(2px); box-shadow:0 3px 0 rgba(21,24,29,0.28); }
.btn-alt { background:#F2F1EC; border:none; }
.feat { box-shadow:0 5px 0 rgba(21,24,29,0.08); }
.feat-mark { width:46px; height:46px; border-radius:12px; justify-content:center; background:#E8C26A; color:#15181D; font-size:20px; }
.feat:nth-child(2) .feat-mark { background:#7FA7D8; }
.feat:nth-child(3) .feat-mark { background:#D9805F; }
.feat:nth-child(4) .feat-mark { background:#B58CD6; }
.statement { background-image:linear-gradient(rgba(255,255,255,0.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,0.07) 1px,transparent 1px); background-size:40px 40px; }
.final { background:#8DBB78; color:#15181D; --accent-ink:#15181D; }
.final .btn-main { color:#fff; background:#4E8A45; }
""",
        backdrop="""<span class="bd-road"></span>
<span class="bd-b" style="left:-20px;top:16%;width:90px;height:120px;background:#D9805F"></span>
<span class="bd-b" style="right:4%;bottom:calc(9% + 70px);width:110px;height:80px;background:#E8C26A"></span>
<span class="bd-b" style="right:-30px;top:8%;width:120px;height:90px;background:#7FA7D8"></span>
<span class="bd-tree" style="left:2%;bottom:calc(9% + 130px)"></span>
<span class="bd-tree" style="left:44%;bottom:3%"></span>
<span class="bd-tree" style="right:16%;top:6%"></span>""",
    ),

    # ------------------------------------------------------------ Sindri Engine
    dict(
        slug="sindri", name="Sindri", mock="Sindri Engine", layout="stack",
        tag=("Spillmotor · Rust", "Game engine · Rust"),
        tagline=("En spillmotor, smidd fra bunnen av.", "A game engine, forged from the ground up."),
        lead=("2D- og 3D-spillmotor i Rust med visuell editor, eget skriptspråk (Decay) og responsivt UI (Weave).",
              "A 2D and 3D game engine in Rust with a visual editor, its own scripting language (Decay) and responsive UI (Weave)."),
        cta=("https://sindri.vardir.no", ("Besøk sindri.vardir.no", "Visit sindri.vardir.no")),
        alt=("../borough/", ("Se Borough", "See Borough")),
        statement=("Motoren, språket, editoren og UI-et. Alt skrevet her.",
                   "The engine, the language, the editor and the UI. All written here."),
        statement_small=("Borough er bygget på Sindri", "Borough is built on Sindri"),
        features_title=("Alt du trenger for å lage et spill, i ett verktøy.", "Everything you need to make a game, in one tool."),
        features=[
            ("▾", ("Visuell editor", "Visual editor"), ("Scenetre, inspektør og et levende vindu inn i spillet — flytt, juster og test uten å forlate editoren.", "A scene tree, an inspector and a live view into the game — move, tweak and test without leaving the editor.")),
            ("λ", ("Decay", "Decay"), ("Motorens eget skriptspråk, laget for spillogikk.", "The engine's own scripting language, made for game logic.")),
            ("▤", ("Weave", "Weave"), ("Responsivt UI-system for menyer og HUD som tilpasser seg skjermen.", "A responsive UI system for menus and HUDs that adapt to the screen.")),
            ("◇", ("2D og 3D", "2D and 3D"), ("Én motor for begge, skrevet i Rust for fart og trygghet.", "One engine for both, written in Rust for speed and safety.")),
        ],
        specs=[(("Språk", "Language"), ("Rust", "Rust")),
               (("Skripting", "Scripting"), ("Decay", "Decay")),
               (("UI", "UI"), ("Weave", "Weave")),
               (("Mål", "Targets"), ("2D · 3D", "2D · 3D"))],
        final=("Smi noe.", "Forge something."),
        fonts=fonts("Space+Grotesk:wght@500;600;700", "JetBrains+Mono:wght@400;700"),
        theme="""
  --bg:#0C0E13; --fg:#E8EAF0; --muted:#8A92A3; --surface:#13161D; --line:#232836;
  --accent:#6E6CF0; --accent-ink:#FFFFFF; --accent-2:#6ae0c6; --hero-bg:#0C0E13; --hero-fg:#F2F3F7; --hero-muted:#9AA2B2;
  --band-bg:#13161D; --band-fg:#E8EAF0;
  --font-display:'Space Grotesk',sans-serif; --font-mono:'JetBrains Mono',monospace; --radius:14px; --radius-sm:10px; --shot-radius:12px;
  --shot-shadow:0 0 0 1px #262B36, 0 50px 120px -40px rgba(88,86,224,0.7);""",
        css="""
.hero-backdrop { background-image:linear-gradient(#171B24 1px,transparent 1px),linear-gradient(90deg,#171B24 1px,transparent 1px); background-size:48px 48px; mask-image:radial-gradient(ellipse at 50% 30%,#000 30%,transparent 75%); }
.hero-backdrop::after { content:''; position:absolute; left:50%; top:6%; width:900px; height:600px; transform:translateX(-50%); background:radial-gradient(closest-side,rgba(88,86,224,0.35),rgba(157,91,224,0.12) 55%,transparent); }
.hero-name { background:linear-gradient(135deg,#FFFFFF 30%,#9D9BF0 60%,#9D5BE0); -webkit-background-clip:text; background-clip:text; color:transparent; }
.eyebrow { color:#6ae0c6; }
.feat-mark { font-size:20px; color:#6ae0c6; }
.feat:hover { box-shadow:0 0 0 1px #6ae0c6, 0 0 0 5px rgba(106,224,198,0.15); }
.statement p { background:linear-gradient(90deg,#E8EAF0,#9D9BF0); -webkit-background-clip:text; background-clip:text; color:transparent; }
.final { background:linear-gradient(135deg,#5856E0,#9D5BE0); }
.spec dd { font-family:'JetBrains Mono',monospace; font-weight:400; color:#E8B84A; }
""",
        backdrop="",
    ),

    # --------------------------------------------------------------------- Kyst
    dict(
        slug="kyst", name="Kyst", layout="cover",
        tag=("Live-kart · Vær", "Live map · Weather"),
        tagline=("Norskekysten, akkurat nå.", "The Norwegian coast, right now."),
        lead=("Vind, regn, snø, dagslys og nordlys fra ferske prognoser, over ekte terreng. Bla gjennom de neste 48 timene.",
              "Wind, rain, snow, daylight and northern lights from live forecasts, over the real terrain. Scroll through the next 48 hours."),
        cta=("https://vardirhq.github.io/kyst/", ("Åpne kartet", "Open the map")),
        alt=("#funksjoner", ("Hva du ser", "What you see")),
        statement=("Skru tiden frem, og se været komme inn fra havet.",
                   "Wind time forward, and watch the weather roll in from the sea."),
        statement_small=("48 timer, time for time", "48 hours, hour by hour"),
        features_title=("Alt himmelen gjør, på ett kart.", "Everything the sky is doing, on one map."),
        features=[
            ("≋", ("Vind", "Wind"), ("Vinden tegnet som strømmer langs kysten, så du ser hvor den kommer fra og hvor hard den er.", "Wind drawn as streams along the coast, so you see where it comes from and how hard it blows.")),
            ("❄", ("Regn og snø", "Rain and snow"), ("Nedbøren fra prognosene, lagt rett over landskapet.", "Precipitation from the forecasts, laid right over the landscape.")),
            ("☾", ("Dagslys og nordlys", "Daylight and aurora"), ("Følg mørket over landet og nordlyset i nord.", "Follow the darkness across the country and the northern lights up north.")),
            ("◷", ("48 timer frem", "48 hours ahead"), ("Bla gjennom de neste to døgnene og se hvordan alt endrer seg.", "Scroll through the next two days and watch everything change.")),
        ],
        specs=[(("Type", "Type"), ("Live-kart", "Live map")),
               (("Data", "Data"), ("Ferske prognoser", "Live forecasts")),
               (("Tidsrom", "Time span"), ("48 timer", "48 hours")),
               (("Plattform", "Platform"), ("Nettleser", "Browser"))],
        final=("Se ut.", "Look outside."),
        fonts=fonts("Space+Grotesk:wght@400;500;600;700", "Space+Mono:wght@400;700"),
        theme="""
  --bg:#0B111C; --fg:#E6EEF6; --muted:#8C9BB0; --surface:#111A28; --line:#1D2A3D;
  --accent:#5BE3A8; --accent-ink:#06140E; --hero-bg:#0B111C; --hero-fg:#FFFFFF; --hero-muted:#C5D2E2;
  --band-bg:#0F1828; --band-fg:#E6EEF6; --radius:18px; --radius-sm:12px;""",
        css="""
.hero-backdrop img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:30% 40%; animation:kenburns 30s ease-in-out infinite alternate; }
.hero-backdrop::after { content:''; position:absolute; inset:0; background:linear-gradient(180deg,rgba(11,17,28,0.25) 0%,rgba(11,17,28,0.15) 40%,rgba(11,17,28,0.92) 100%),linear-gradient(90deg,rgba(11,17,28,0.75),transparent 60%); }
@keyframes kenburns { from { transform:scale(1); } to { transform:scale(1.08) translate(-1%,1%); } }
.hero-name { font-size:clamp(80px,15vw,220px); text-shadow:0 10px 60px rgba(0,0,0,0.5); }
.pbar { background:rgba(11,17,28,0.5); }
.statement { background:linear-gradient(180deg,#0B111C,#10243A 60%,#163A3A); }
.statement::before { content:''; position:absolute; left:-10%; right:-10%; top:-40%; height:80%; background:radial-gradient(ellipse at 50% 100%,rgba(91,227,168,0.28),transparent 60%); filter:blur(30px); animation:drift 14s ease-in-out infinite; }
.statement .wrap { position:relative; }
.feat-mark { font-size:22px; }
.final { background:linear-gradient(160deg,#0E2A2E,#14533F 55%,#5BE3A8); color:#fff; --accent-ink:#fff; }
.final .btn-main { color:#06140E; }
""",
        backdrop='<img src="../../assets/img/kyst.jpg" width="960" height="600" alt="">',
    ),

    # ---------------------------------------------------------------- Sky Linux
    dict(
        slug="sky-linux", name="Sky Linux", mock="Sky Linux",
        tag=("Linux · Skylagring", "Linux · Cloud storage"),
        tagline=("Telia Sky og Jottacloud, endelig på Linux.", "Telia Sky and Jottacloud, finally on Linux."),
        lead=("Bla i filene, synkroniser mapper og ta automatisk sikkerhetskopi — i et ordentlig skrivebordsprogram.",
              "Browse your files, sync folders and back up automatically — in a proper desktop app."),
        cta=(GH + "sky-linux", ("Se på GitHub", "View on GitHub")),
        alt=("#funksjoner", ("Funksjoner", "Features")),
        statement=("Filene dine i skyen. Skrivebordet ditt på Linux. Nå snakker de sammen.",
                   "Your files in the cloud. Your desktop on Linux. Now they talk to each other."),
        statement_small=("Laster opp 3 filer · 12 MB/s", "Uploading 3 files · 12 MB/s"),
        features_title=("Skylagringen din, som en del av maskinen.", "Your cloud storage, as part of the machine."),
        features=[
            ("▦", ("Bla i filene", "Browse your files"), ("Se og åpne alt du har lagret, sortert og søkbart.", "See and open everything you've stored, sorted and searchable.")),
            ("⇅", ("Synkroniser mapper", "Sync folders"), ("Velg mapper som holdes like på maskinen og i skyen.", "Pick folders to keep identical on your machine and in the cloud.")),
            ("↺", ("Automatisk sikkerhetskopi", "Automatic backup"), ("Kopier viktige filer opp jevnlig, uten å tenke på det.", "Copy important files up regularly, without thinking about it.")),
            ("◎", ("Uavhengig", "Independent"), ("Et frittstående prosjekt, ikke tilknyttet Telia eller Jottacloud.", "A standalone project, not affiliated with Telia or Jottacloud.")),
        ],
        specs=[(("Plattform", "Platform"), ("Linux", "Linux")),
               (("Tjenester", "Services"), ("Telia Sky · Jottacloud", "Telia Sky · Jottacloud")),
               (("Kildekode", "Source"), ("GitHub", "GitHub")),
               (("Status", "Status"), ("Uavhengig prosjekt", "Independent project"))],
        final=("Klar for synk.", "Ready to sync."),
        note=("Sky Linux er et uavhengig prosjekt og er ikke tilknyttet, godkjent av eller støttet av Telia eller Jottacloud.",
              "Sky Linux is an independent project and is not affiliated with, endorsed by or supported by Telia or Jottacloud."),
        fonts=fonts("Inter:wght@400;500;600;700;800", "JetBrains+Mono:wght@400;700"),
        theme="""
  --bg:#F5F8FC; --fg:#1E2733; --muted:#5A6778; --surface:#FFFFFF; --line:#DCE4EE;
  --accent:#3B6FB6; --accent-ink:#FFFFFF; --hero-bg:#DCE8F6; --hero-fg:#14202E; --hero-muted:#4A5568;
  --band-bg:#3B6FB6; --band-fg:#FFFFFF;
  --font-display:'Inter',sans-serif; --font-body:'Inter',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:800; --radius:16px; --radius-sm:10px; --shot-radius:14px;
  --shot-shadow:0 40px 80px -30px rgba(30,60,110,0.55);""",
        css="""
.hero { background:linear-gradient(160deg,#E8F0FA,#C4D6EE); }
.cloud { position:absolute; border-radius:999px; background:#fff; filter:blur(2px); opacity:0.75; animation:drift 18s ease-in-out infinite; }
.cloud::before, .cloud::after { content:''; position:absolute; background:#fff; border-radius:50%; }
.cloud::before { width:55%; height:160%; left:15%; bottom:30%; }
.cloud::after { width:40%; height:130%; right:12%; bottom:25%; }
.feat { box-shadow:0 10px 30px -18px rgba(30,60,110,0.35); border-color:transparent; }
.feat-mark { width:40px; height:40px; justify-content:center; border-radius:10px; background:#E8F0FA; font-size:18px; }
.statement { background:linear-gradient(135deg,#3B6FB6,#2A5490); }
.final { background:linear-gradient(160deg,#C4D6EE,#DCE8F6); color:#14202E; --accent-ink:#14202E; }
.final .btn-main { color:#fff; background:#3B6FB6; }
""",
        backdrop="""<span class="cloud" style="width:220px;height:60px;left:4%;top:68%"></span>
<span class="cloud" style="width:300px;height:80px;right:-60px;top:12%;animation-delay:-6s"></span>
<span class="cloud" style="width:160px;height:44px;left:38%;top:8%;animation-delay:-11s"></span>""",
    ),

    # ---------------------------------------------------------------- Startpage
    dict(
        slug="startpage", name="Startpage",
        tag=("Nettleser · Ny fane", "Browser · New tab"),
        tagline=("En ny fane med meninger.", "A new tab with opinions."),
        lead=("Pikselhimmel, oppgaver, vær og månefase — og en stemme som har noe å si om alt sammen.",
              "A pixel-art sky, tasks, weather and the moon's phase — and a voice with something to say about all of it."),
        cta=("https://start.vardir.no/", ("Åpne Startpage", "Open Startpage")),
        alt=("#funksjoner", ("Hva er i den", "What's in it")),
        statement=("«Still at it. Bless, Alex.»", "“Still at it. Bless, Alex.”"),
        statement_small=("Mandag · 19:42", "Monday · 19:42"),
        features_title=("Hver ny fane er et lite øyeblikk.", "Every new tab is a small moment."),
        features=[
            ("☾", ("Pikselhimmel", "A pixel sky"), ("En håndtegnet pikselhimmel med måne, stjerner og fjell, i stedet for en tom side.", "A hand-drawn pixel sky with moon, stars and mountains, instead of a blank page.")),
            ("▢", ("Oppgaver", "Tasks"), ("Det du skal gjøre, rett der du åpner en ny fane.", "Your to-dos, right where you open a new tab.")),
            ("☁", ("Vær og månefase", "Weather and moon"), ("Været ute og hvor langt månen har kommet.", "The weather outside and how far along the moon is.")),
            ("❝", ("En stemme", "A voice"), ("Den har meninger om dagen din — og sier dem.", "It has opinions about your day — and shares them.")),
        ],
        specs=[(("Type", "Type"), ("Ny fane-side", "New tab page")),
               (("Stil", "Style"), ("Pikselkunst", "Pixel art")),
               (("Plattform", "Platform"), ("Nettleser", "Browser")),
               (("Adresse", "Address"), ("start.vardir.no", "start.vardir.no"))],
        final=("Ny fane?", "New tab?"),
        fonts=fonts("Space+Mono:wght@400;700", "Silkscreen:wght@400;700"),
        theme="""
  --bg:#1B1A4A; --fg:#F6EFE6; --muted:#C9B8E8; --surface:#231B3A; --line:#3A2E6E;
  --accent:#E39A6E; --accent-ink:#1B1A4A; --hero-bg:#1B1A4A; --hero-fg:#F6EFE6; --hero-muted:#C9B8E8;
  --band-bg:#E39A6E; --band-fg:#1B1A4A;
  --font-display:'Silkscreen',monospace; --font-body:'Space Mono',monospace; --font-mono:'Space Mono',monospace;
  --display-weight:700; --display-tracking:0; --radius:0; --radius-sm:0; --shot-radius:0;
  --shot-shadow:10px 10px 0 #0E0B22;""",
        css="""
body { image-rendering:pixelated; }
.hero { background:linear-gradient(180deg,#1B1A4A 0%,#3A2E6E 45%,#9A5A7E 78%,#E39A6E 100%); }
.hero-name { font-size:clamp(32px,5vw,68px); line-height:1; text-shadow:5px 5px 0 #0E0B22; }
.feat h3, .spec dd { font-family:'Space Mono',monospace; font-weight:700; }
.hero-tagline { font-family:'Space Mono',monospace; }
.shot { border:4px solid #0E0B22; }
.px-moon { position:absolute; left:46%; top:7%; width:64px; height:64px; background:#F4EBD0; box-shadow:inset -20px 0 0 #D8CBA4; }
@media (max-width:900px) { .px-moon { display:none; } }
.px-stars { position:absolute; left:6%; top:12%; width:4px; height:4px; background:#fff; box-shadow:80px 30px #fff,200px -10px #fff,330px 60px #fff,460px 10px #fff,610px 80px #fff,140px 140px #fff,520px 170px #fff,760px 40px #fff,900px 120px #fff,1040px 30px #fff; animation:blink 2.6s steps(1) infinite; }
.px-hills { position:absolute; left:0; right:0; bottom:0; height:90px; background:#231B3A; clip-path:polygon(0 60%,8% 30%,16% 55%,26% 20%,36% 50%,46% 35%,58% 60%,70% 25%,82% 50%,92% 30%,100% 55%,100% 100%,0 100%); }
.btn { box-shadow:5px 5px 0 #0E0B22; border:2px solid #0E0B22; }
.btn:hover { transform:translate(2px,2px); box-shadow:3px 3px 0 #0E0B22; }
.btn-alt { background:#F6EFE6; color:#1B1A4A; }
.feat { border:2px solid #3A2E6E; box-shadow:6px 6px 0 #0E0B22; }
.feat-mark { font-size:20px; color:#E39A6E; }
.statement p { font-family:'Space Mono',monospace; font-weight:700; letter-spacing:-0.02em; }
.final { background:linear-gradient(180deg,#9A5A7E,#E39A6E); color:#1B1A4A; --accent-ink:#1B1A4A; }
.final h2 { font-size:clamp(48px,9vw,120px); }
.final .btn-main { color:#F6EFE6; background:#1B1A4A; }
.more-card { border:2px solid #3A2E6E; }
""",
        backdrop='<span class="px-stars"></span><span class="px-moon"></span><span class="px-hills"></span>',
    ),

    # -------------------------------------------------------------------- Geyma
    dict(
        slug="geyma", name="Geyma",
        tag=("Desktop · Filbehandler", "Desktop · File manager"),
        tagline=("Filbehandleren som husker.", "The file manager that remembers."),
        lead=("Aktivitetshistorikk, arbeidssett, SFTP og SMB som vanlige mapper — og lokal AI, uten sky.",
              "Activity history, working sets, SFTP and SMB as ordinary folders — and local AI, no cloud."),
        cta=("https://geyma.vardir.no", ("Besøk geyma.vardir.no", "Visit geyma.vardir.no")),
        alt=("../geyma-mobile/", ("Geyma for Android", "Geyma for Android")),
        statement=("Flyttet hit i går. Omdøpt 2. juli. Stjernemerket 28. juni. Hver fil har en historie.",
                   "Moved here yesterday. Renamed 2 July. Starred 28 June. Every file has a story."),
        statement_small=("foto.png · historikk", "foto.png · history"),
        features_title=("Mapper er bra. Hukommelse er bedre.", "Folders are good. Memory is better."),
        features=[
            ("◷", ("Aktivitetshistorikk", "Activity history"), ("Geyma husker hva som skjedde med filene dine: når de kom, ble flyttet og omdøpt.", "Geyma remembers what happened to your files: when they arrived, were moved and renamed.")),
            ("▤", ("Arbeidssett", "Working sets"), ("Samle filer fra hvor som helst i ett sett for oppgaven du jobber med nå.", "Gather files from anywhere into one set for the task you're working on now.")),
            ("⇄", ("SFTP og SMB", "SFTP and SMB"), ("Servere og NAS dukker opp som vanlige mapper, ved siden av alt annet.", "Servers and NAS drives show up as ordinary folders, next to everything else.")),
            ("✦", ("Lokal AI", "Local AI"), ("Smarte funksjoner som kjører på din egen maskin. Ingen sky.", "Smart features that run on your own machine. No cloud.")),
        ],
        specs=[(("Plattform", "Platform"), ("Desktop", "Desktop")),
               (("Nettverk", "Network"), ("SFTP · SMB", "SFTP · SMB")),
               (("AI", "AI"), ("Lokal, på enheten", "Local, on device")),
               (("Også for", "Also on"), ("Android", "Android"))],
        final=("Finn det igjen.", "Find it again."),
        fonts=fonts("Hanken+Grotesk:wght@400;500;600;700;800", "JetBrains+Mono:wght@400"),
        theme="""
  --bg:#F3EEE4; --fg:#211D17; --muted:#6F6551; --surface:#FBF8F2; --line:rgba(33,29,23,0.12);
  --accent:#2C6E49; --accent-ink:#FBF8F2; --accent-2:#B4562E; --hero-bg:#EFE9DE; --hero-fg:#211D17; --hero-muted:#5F5849;
  --band-bg:#211D17; --band-fg:#EFE9DE;
  --font-display:'Hanken Grotesk',sans-serif; --font-body:'Hanken Grotesk',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:800; --radius:14px; --radius-sm:10px; --shot-radius:12px;
  --shot-shadow:0 0 0 1px rgba(33,29,23,0.12), 0 40px 70px -32px rgba(33,29,23,0.45);""",
        css="""
.hero-backdrop { background-image:radial-gradient(rgba(33,29,23,0.13) 1px,transparent 1.5px); background-size:22px 22px; mask-image:linear-gradient(90deg,transparent,#000 60%); }
.eyebrow { color:#B4562E; }
.feat { border-left:3px solid #2C6E49; }
.feat:nth-child(even) { border-left-color:#B4562E; }
.feat-mark { font-size:18px; }
.feat:nth-child(even) .feat-mark { color:#B4562E; }
.statement p { font-weight:600; }
.statement small { color:#D9C79B; opacity:1; }
.final { background:#2C6E49; }
""",
        backdrop="",
    ),

    # ------------------------------------------------------------------ Fattern
    dict(
        slug="fattern", name="Fattern",
        tag=("Lokal-først · Faktura", "Local-first · Invoicing"),
        tagline=("Regnskap og faktura. Uten konto, uten sky.", "Accounting and invoicing. No account, no cloud."),
        lead=("Gratis regnskap og faktura for deg som driver for deg selv — og dataene blir hos deg.",
              "Free accounting and invoicing for people who work for themselves — and your data stays with you."),
        cta=(GH + "fattern", ("Se på GitHub", "View on GitHub")),
        alt=("#funksjoner", ("Funksjoner", "Features")),
        statement=("kr 32 000 fakturert. 0 kontoer opprettet.", "NOK 32,000 invoiced. 0 accounts created."),
        statement_small=("Faktura #014 · Sendt", "Invoice #014 · Sent"),
        features_title=("Bokføring som ikke krever et abonnement.", "Bookkeeping that doesn't need a subscription."),
        features=[
            ("kr", ("Faktura", "Invoices"), ("Lag fakturaer med linjer, sum og mva, og send dem rett fra appen.", "Create invoices with line items, totals and VAT, and send them straight from the app.")),
            ("§", ("Regnskap", "Accounting"), ("Hold oversikt over kunder og utgifter på ett sted.", "Keep track of customers and expenses in one place.")),
            ("⌂", ("Lokal-først", "Local-first"), ("Alt ligger på din maskin. Ingen konto å opprette, ingen sky å stole på.", "Everything lives on your machine. No account to create, no cloud to trust.")),
            ("0", ("Gratis", "Free"), ("Koster ingenting. Ikke nå, og ikke senere.", "Costs nothing. Not now, and not later.")),
        ],
        specs=[(("Pris", "Price"), ("Gratis", "Free")),
               (("Konto", "Account"), ("Ingen", "None")),
               (("Data", "Data"), ("Lokalt hos deg", "Local, with you")),
               (("Kildekode", "Source"), ("GitHub", "GitHub"))],
        final=("Send fakturaen.", "Send the invoice."),
        fonts=fonts("Inter:wght@400;500;600;700;800", "DM+Mono:wght@400;500"),
        theme="""
  --bg:#f0f8f5; --fg:#0d3e51; --muted:#4f7d84; --surface:#FFFFFF; --line:#d6ebe2;
  --accent:#2f8981; --accent-ink:#FFFFFF; --hero-bg:#f0f8f5; --hero-fg:#0d3e51; --hero-muted:#1b5c64;
  --band-bg:#0d3e51; --band-fg:#e1f1eb;
  --font-display:'Inter',sans-serif; --font-body:'Inter',sans-serif; --font-mono:'DM Mono',monospace;
  --display-weight:800; --radius:14px; --radius-sm:8px; --shot-radius:14px;
  --shot-shadow:0 40px 80px -34px rgba(13,62,81,0.55);""",
        css="""
.hero-backdrop::before { content:''; position:absolute; right:-140px; top:-120px; width:620px; height:620px; border-radius:50%; background:radial-gradient(closest-side,rgba(103,185,153,0.35),transparent); }
.hero-name { color:#0d3e51; }
.hero-name::after { content:''; display:inline-block; width:0.38em; height:0.38em; margin-left:0.08em; border-radius:0.1em; background:linear-gradient(135deg,#2f8981,#67b999); }
.feat-mark { font-family:'DM Mono',monospace; font-size:15px; width:40px; height:40px; justify-content:center; border-radius:8px; background:#e1f1eb; }
.statement p { font-family:'DM Mono',monospace; font-weight:500; letter-spacing:-0.04em; }
.spec { border-bottom-style:dashed; }
.spec dd { font-family:'DM Mono',monospace; font-weight:500; color:#2f8981; }
.final { background:linear-gradient(135deg,#2f8981,#67b999); }
""",
        backdrop="",
    ),

    # -------------------------------------------------------------------- Varde
    dict(
        slug="varde", name="Varde",
        tag=("Android · Utviklerverktøy", "Android · Developer tool"),
        tagline=("Kommandosentralen for agent-utvikling, i lomma.", "Mission control for agent-driven development, in your pocket."),
        lead=("For utviklere som jobber med AI-agenter: pull requests, CI, oppdrag og overleveringer rett fra GitHub.",
              "For developers who work with AI agents: pull requests, CI, missions and handovers, straight from GitHub."),
        cta=(GH + "varde", ("Se på GitHub", "View on GitHub")),
        alt=("#funksjoner", ("Funksjoner", "Features")),
        statement=("Agentene jobber. Du ser hva som trenger deg.", "The agents work. You see what needs you."),
        statement_small=("Checks failing · Review requested · Delegation done", "Checks failing · Review requested · Delegation done"),
        features_title=("Alt agentene dine gjør, sortert etter hva som haster.", "Everything your agents do, sorted by what's urgent."),
        features=[
            ('<span class="dot" style="background:#E0605A"></span>', ("CI som feiler", "Failing CI"), ("Se med en gang når sjekker feiler på en pull request.", "See right away when checks fail on a pull request.")),
            ('<span class="dot" style="background:#E8B84A"></span>', ("Pull requests", "Pull requests"), ("Gjennomganger som venter på deg, øverst i innboksen.", "Reviews waiting for you, at the top of the inbox.")),
            ('<span class="dot" style="background:#65C27C"></span>', ("Oppdrag og overleveringer", "Missions and handovers"), ("Følg arbeid du har delegert, til agenten åpner en PR.", "Follow work you've delegated, until the agent opens a PR.")),
            ('<span class="dot" style="background:#5856E0"></span>', ("Rett fra GitHub", "Straight from GitHub"), ("Ingen ny tjeneste å sette opp — Varde snakker med GitHub.", "No new service to set up — Varde talks to GitHub.")),
        ],
        specs=[(("Plattform", "Platform"), ("Android", "Android")),
               (("Kilde", "Source"), ("GitHub", "GitHub")),
               (("For", "For"), ("Utviklere med AI-agenter", "Developers with AI agents")),
               (("Kildekode", "Code"), ("GitHub", "GitHub"))],
        final=("Hold oversikten.", "Stay on top of it."),
        fonts=fonts("Inter:wght@400;500;600;700;800", "JetBrains+Mono:wght@400"),
        theme="""
  --bg:#12151B; --fg:#E6E8EC; --muted:#8A92A0; --surface:#1C2029; --line:#262B36;
  --accent:#5856E0; --accent-ink:#FFFFFF; --hero-bg:#171A24; --hero-fg:#F2F3F6; --hero-muted:#A3A9B6;
  --band-bg:#1C2029; --band-fg:#E6E8EC;
  --font-display:'Inter',sans-serif; --font-body:'Inter',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:800; --radius:18px; --radius-sm:12px;""",
        css="""
.hero { background:linear-gradient(135deg,#20232B,#2C2547); }
.hero-backdrop::before { content:''; position:absolute; left:55%; top:20%; width:700px; height:700px; border-radius:50%; background:radial-gradient(closest-side,rgba(88,86,224,0.4),transparent); filter:blur(10px); }
.dot { width:12px; height:12px; border-radius:50%; display:inline-block; }
.feat-mark .dot { width:14px; height:14px; box-shadow:0 0 0 6px color-mix(in srgb,currentColor 0%,rgba(255,255,255,0.05)); }
.feat:first-child .feat-mark .dot { animation:badgePulse 2.4s ease-in-out infinite; }
.statement { border-top:1px solid #262B36; border-bottom:1px solid #262B36; }
.statement p { color:#fff; }
.statement p::first-line { color:#9D9BF0; }
""",
        backdrop="",
    ),

    # --------------------------------------------------------------------- Spor
    dict(
        slug="spor", name="Spor",
        tag=("Android · Offline", "Android · Offline"),
        tagline=("Skru det fra hverandre. Spor viser veien tilbake.", "Take it apart. Spor shows you the way back."),
        lead=("Arbeidsjournal for fysisk arbeid: dokumenter reparasjoner steg for steg, så de er lette å gjenoppta, reversere og gjenta.",
              "A journal for physical work: record repairs step by step so they're easy to resume, reverse and repeat."),
        cta=(GH + "spor", ("Se på GitHub", "View on GitHub")),
        alt=("#funksjoner", ("Slik virker det", "How it works")),
        statement=("To bolter. Fjærklips til venstre. Den lille skiva først. Du trenger ikke huske det lenger.",
                   "Two bolts. Spring clip on the left. The small washer first. You don't have to remember any more."),
        statement_small=("Sykkel · bakbrems", "Bike · rear brake"),
        features_title=("Fire grep for alt du skrur på.", "Four moves for everything you fix."),
        features=[
            (None, ("Dokumenter", "Record"), ("Ta bilde og skriv et par ord for hvert steg mens du jobber.", "Take a photo and jot a few words for each step as you work.")),
            (None, ("Gjenoppta", "Resume"), ("Legg det fra deg midt i. Spor viser hvor du var og hva som er neste.", "Put it down halfway. Spor shows where you were and what's next.")),
            (None, ("Reverser", "Reverse"), ("Gå gjennom stegene baklengs når alt skal settes sammen igjen.", "Walk the steps backwards when it all goes back together.")),
            (None, ("Gjenta", "Repeat"), ("Neste gang vet du nøyaktig hvordan det gjøres.", "Next time you know exactly how it's done.")),
        ],
        specs=[(("Plattform", "Platform"), ("Android", "Android")),
               (("Nett", "Network"), ("Fungerer offline", "Works offline")),
               (("For", "For"), ("Reparasjoner og bygg", "Repairs and builds")),
               (("Kildekode", "Source"), ("GitHub", "GitHub"))],
        final=("Sett i gang.", "Get to work."),
        fonts=fonts("Inter:wght@400;500;600;700;800", "JetBrains+Mono:wght@400"),
        theme="""
  --bg:#FBF7F0; --fg:#2A241C; --muted:#7A6B57; --surface:#FFFFFF; --line:#EADFCD;
  --accent:#C77B3B; --accent-ink:#FFFFFF; --hero-bg:#EFE6D8; --hero-fg:#2A241C; --hero-muted:#5E5242;
  --band-bg:#2A241C; --band-fg:#F3E4CF;
  --font-display:'Inter',sans-serif; --font-body:'Inter',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:800; --radius:18px; --radius-sm:12px;""",
        css="""
.hero { background:linear-gradient(135deg,#EFE6D8,#E0D2BC); }
.trail { position:absolute; inset:0; width:100%; height:100%; }
.trail path { fill:none; stroke:#C77B3B; stroke-width:2; stroke-dasharray:2 10; stroke-linecap:round; opacity:0.55; }
.feat-grid { counter-reset:step; }
.feat { position:relative; }
.feat-mark { counter-increment:step; }
.feat-mark::before { content:counter(step); width:34px; height:34px; border-radius:50%; background:#C77B3B; color:#fff; display:flex; align-items:center; justify-content:center; font-weight:700; font-family:'Inter',sans-serif; font-size:14px; }
.feat:nth-child(3) .feat-mark::before { content:'↺'; }
.statement p { font-weight:700; color:#F3E4CF; }
.statement small { color:#C77B3B; opacity:1; }
""",
        backdrop='<svg class="trail" viewBox="0 0 1200 600" preserveAspectRatio="none"><path d="M-20 520 C 200 420, 320 560, 520 470 S 820 320, 980 380 S 1180 200, 1240 120"/><path d="M-20 140 C 160 100, 260 200, 420 160 S 700 60, 900 90"/></svg>',
    ),

    # ---------------------------------------------------------- Fallback Manual
    dict(
        slug="fallback-manual", name="Fallback Manual", mock="Fallback Manual",
        tag=("Android · Offline", "Android · Offline"),
        tagline=("Når nettet er borte, er håndboka der.", "When the network is gone, the manual is still there."),
        lead=("Nød- og overlevelseshåndbok som virker helt uten nett, med søk i hverdagsspråk. Under utvikling.",
              "An emergency and survival manual that works with no connection at all, with everyday-language search. In development."),
        cta=(GH + "fallback-manual", ("Følg utviklingen", "Follow development")),
        alt=("#funksjoner", ("Funksjoner", "Features")),
        statement=("Du skriver det du ser. Den finner det du trenger.", "You type what you see. It finds what you need."),
        statement_small=("«blør kraftig fra armen» → Stopp kraftig blødning", "“heavy bleeding from the arm” → Stop severe bleeding"),
        features_title=("Bygget for de verste minuttene.", "Built for the worst few minutes."),
        features=[
            ("●", ("Helt offline", "Fully offline"), ("Alt innholdet ligger på telefonen. Ingen dekning, ingen problem.", "All the content lives on the phone. No signal, no problem.")),
            ("⌕", ("Søk i hverdagsspråk", "Everyday-language search"), ("Beskriv situasjonen med dine egne ord — du trenger ikke kunne fagordene.", "Describe the situation in your own words — no need to know the right terms.")),
            ("▸", ("Steg for steg", "Step by step"), ("Korte, tydelige steg som er lette å følge under press.", "Short, clear steps that are easy to follow under pressure.")),
            ("◐", ("Under utvikling", "In development"), ("Prosjektet bygges i det åpne. Følg med på GitHub.", "The project is being built in the open. Follow along on GitHub.")),
        ],
        specs=[(("Plattform", "Platform"), ("Android", "Android")),
               (("Nett", "Network"), ("Trengs ikke", "Not needed")),
               (("Søk", "Search"), ("Hverdagsspråk", "Everyday language")),
               (("Status", "Status"), ("Under utvikling", "In development"))],
        final=("Vær forberedt.", "Be prepared."),
        note=("Fallback Manual er under utvikling og erstatter ikke nødetatene. Ring alltid 113 ved akutt sykdom eller skade.",
              "Fallback Manual is in development and is not a replacement for emergency services. Always call your local emergency number (113 in Norway)."),
        fonts=fonts("Inter:wght@400;500;600;700;800;900", "JetBrains+Mono:wght@400;700"),
        theme="""
  --bg:#161212; --fg:#EDE4E1; --muted:#9C8D89; --surface:#1F1919; --line:#3A2C2C;
  --accent:#E0605A; --accent-ink:#160E0E; --hero-bg:#1E1515; --hero-fg:#F4ECE9; --hero-muted:#B9A9A5;
  --band-bg:#E0605A; --band-fg:#160E0E;
  --font-display:'Inter',sans-serif; --font-body:'Inter',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:900; --radius:10px; --radius-sm:8px; --shot-radius:10px;""",
        css="""
.hero { background:linear-gradient(135deg,#2A1D1D,#3B2222); }
.hero::before { content:''; position:absolute; left:0; right:0; top:0; height:10px; background:repeating-linear-gradient(-45deg,#E0605A 0 14px,#1E1515 14px 28px); z-index:2; }
.hero-backdrop::after { content:''; position:absolute; right:-200px; bottom:-200px; width:700px; height:700px; border-radius:50%; background:radial-gradient(closest-side,rgba(224,96,90,0.25),transparent); }
.hero-name { text-transform:uppercase; font-size:clamp(44px,7vw,96px); letter-spacing:-0.05em; }
.eyebrow::before { content:'● '; color:#65C27C; }
.feat { border-left:3px solid #E0605A; border-radius:6px; }
.feat:first-child .feat-mark { color:#65C27C; }
.statement::before { content:''; position:absolute; left:0; right:0; top:0; height:10px; background:repeating-linear-gradient(-45deg,#160E0E 0 14px,transparent 14px 28px); }
.final { background:#1E1515; color:#F4ECE9; --accent-ink:#F4ECE9; border-top:10px solid #E0605A; }
.final .btn-main { color:#160E0E; background:#E0605A; }
""",
        backdrop="",
    ),

    # ------------------------------------------------------------- Geyma Mobile
    dict(
        slug="geyma-mobile", name="Geyma Mobile", mock="Geyma Mobile",
        tag=("Android · Filbehandler", "Android · File manager"),
        tagline=("Filene dine har et minne. Nå også i lomma.", "Your files have a memory. Now in your pocket too."),
        lead=("Geyma for Android: minne-journal, ankomsthistorikk, Sweep og Revisit — alt på enheten, ingen sky.",
              "Geyma for Android: memory journal, arrival history, Sweep and Revisit — all on the device, no cloud."),
        cta=("https://geyma.vardir.no", ("Besøk geyma.vardir.no", "Visit geyma.vardir.no")),
        alt=("../geyma/", ("Geyma for desktop", "Geyma for desktop")),
        statement=("skjøte.pdf dukket opp igjen i dag. Du hadde glemt den. Geyma hadde ikke det.",
                   "skjøte.pdf turned up again today. You'd forgotten it. Geyma hadn't."),
        statement_small=("Revisit", "Revisit"),
        features_title=("En filbehandler som følger med.", "A file manager that pays attention."),
        features=[
            ("✎", ("Minne-journal", "Memory journal"), ("En tidslinje over hva som har skjedd med filene på telefonen.", "A timeline of what has happened to the files on your phone.")),
            ("↓", ("Ankomsthistorikk", "Arrival history"), ("Se hvor hver fil kom fra — kamera, nedlasting eller en annen app.", "See where every file came from — the camera, a download or another app.")),
            ("⌫", ("Sweep", "Sweep"), ("Rydd unna det du ikke trenger, med oversikt før noe forsvinner.", "Clear out what you don't need, with an overview before anything goes.")),
            ("↺", ("Revisit", "Revisit"), ("Gamle filer dukker opp igjen når de kan være nyttige.", "Old files resurface when they might be useful.")),
        ],
        specs=[(("Plattform", "Platform"), ("Android", "Android")),
               (("Data", "Data"), ("Alt på enheten", "All on the device")),
               (("Sky", "Cloud"), ("Ingen", "None")),
               (("Også for", "Also on"), ("Desktop", "Desktop"))],
        final=("Tilbake for deg.", "Back for you."),
        fonts=fonts("Hanken+Grotesk:wght@400;500;600;700;800", "JetBrains+Mono:wght@400"),
        theme="""
  --bg:#F3EEE4; --fg:#211D17; --muted:#6F6551; --surface:#FBF8F2; --line:rgba(33,29,23,0.12);
  --accent:#2C6E49; --accent-ink:#FBF8F2; --hero-bg:#E3DACB; --hero-fg:#211D17; --hero-muted:#5F5849;
  --band-bg:#2C6E49; --band-fg:#FBF8F2;
  --font-display:'Hanken Grotesk',sans-serif; --font-body:'Hanken Grotesk',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:800; --radius:20px; --radius-sm:12px; --shot-radius:20px;
  --shot-shadow:0 40px 70px -30px rgba(33,29,23,0.45);""",
        css="""
.hero { background:linear-gradient(135deg,#EFE9DE,#E3DACB); }
.hero-backdrop::before { content:''; position:absolute; left:-120px; bottom:-160px; width:520px; height:520px; border-radius:50%; border:1px solid rgba(44,110,73,0.25); box-shadow:0 0 0 60px rgba(44,110,73,0.04), 0 0 0 120px rgba(44,110,73,0.03); }
.eyebrow { color:#B4562E; }
.feat-mark { width:42px; height:42px; border-radius:12px; justify-content:center; background:rgba(44,110,73,0.12); font-size:18px; }
.feat:nth-child(even) .feat-mark { background:rgba(180,86,46,0.12); color:#B4562E; }
.statement p { font-weight:600; }
.final { background:#211D17; color:#EFE9DE; --accent-ink:#EFE9DE; }
.final .btn-main { color:#FBF8F2; background:#2C6E49; }
""",
        backdrop="",
    ),

    # ---------------------------------------------------------------- Backlayer
    dict(
        slug="backlayer", name="Backlayer", layout="stack",
        tag=("Linux · Bakgrunner", "Linux · Wallpapers"),
        tagline=("Skrivebordet ditt, i bevegelse.", "Your desktop, in motion."),
        lead=("Animerte bakgrunner for Hyprland: en daemon, en scenekomponist og eget .backlayer-format — bilde, shader og partikkelscener.",
              "Animated wallpapers for Hyprland: a daemon, a scene composer and its own .backlayer format — image, shader and particle scenes."),
        cta=("https://backlayer.vardir.no", ("Besøk backlayer.vardir.no", "Visit backlayer.vardir.no")),
        alt=("#funksjoner", ("Funksjoner", "Features")),
        statement=("Himmel. Fjell. 120 partikler i sekundet. Bak alle vinduene dine.",
                   "Sky. Mountains. 120 particles a second. Behind all your windows."),
        statement_small=("aurora.backlayer · 60 fps · GPU", "aurora.backlayer · 60 fps · GPU"),
        features_title=("Tre deler, én levende bakgrunn.", "Three parts, one living wallpaper."),
        features=[
            ("◉", ("Daemon", "Daemon"), ("Kjører i bakgrunnen og tegner scenen bak vinduene dine i Hyprland.", "Runs in the background and draws the scene behind your windows in Hyprland.")),
            ("▤", ("Scenekomponist", "Scene composer"), ("Bygg scener lag for lag: himmel, fjell, partikler og tåke.", "Build scenes layer by layer: sky, mountains, particles and fog.")),
            ("✦", ("Bilde, shader, partikler", "Image, shader, particles"), ("Stillbilder, GPU-shadere og partikkelsystemer med egne emittere.", "Still images, GPU shaders and particle systems with their own emitters.")),
            (".b", (".backlayer", ".backlayer"), ("Et eget filformat, så en scene er én fil du kan dele.", "Its own file format, so a scene is one file you can share.")),
        ],
        specs=[(("Plattform", "Platform"), ("Linux", "Linux")),
               (("Kompositor", "Compositor"), ("Hyprland", "Hyprland")),
               (("Format", "Format"), (".backlayer", ".backlayer")),
               (("Rendering", "Rendering"), ("GPU", "GPU"))],
        final=("Gi skrivebordet liv.", "Bring your desktop to life."),
        fonts=fonts("Space+Grotesk:wght@500;600;700", "JetBrains+Mono:wght@400;700"),
        theme="""
  --bg:#0B0D12; --fg:#ECE8F6; --muted:#9A95B0; --surface:#13121F; --line:#262338;
  --accent:#F0A860; --accent-ink:#1a1550; --accent-2:#B0AEF5; --hero-bg:#1a1550; --hero-fg:#FFF5EA; --hero-muted:#E5CFE0;
  --band-bg:#0B0D12; --band-fg:#ECE8F6;
  --font-display:'Space Grotesk',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --radius:16px; --radius-sm:10px; --shot-radius:12px;
  --shot-shadow:0 0 0 1px rgba(255,255,255,0.08), 0 60px 120px -40px rgba(0,0,0,0.8);""",
        css="""
.hero { background:linear-gradient(180deg,#1a1550 0%,#3a2a6e 40%,#8a4a7a 72%,#c06a5a 100%); }
.bl-sun { position:absolute; left:80%; top:14%; width:150px; height:150px; margin-left:-75px; border-radius:50%; background:radial-gradient(circle,#FFE8B0,#F0A860); box-shadow:0 0 120px 40px rgba(240,168,96,0.45); animation:floatY 8s ease-in-out infinite; }
.bl-stars { position:absolute; left:8%; top:10%; width:3px; height:3px; border-radius:50%; background:#fff; box-shadow:120px 40px rgba(255,255,255,0.7),300px 10px #fff,520px 70px rgba(255,255,255,0.6),760px 20px #fff,940px 90px rgba(255,255,255,0.7),1100px 30px #fff,200px 140px rgba(255,255,255,0.5),860px 160px rgba(255,255,255,0.5); animation:twinkle 3s ease-in-out infinite; }
.bl-mtn { position:absolute; left:0; right:0; bottom:0; width:100%; height:45%; }
.hero-name { text-shadow:0 10px 50px rgba(26,21,80,0.6); }
.hero-shot { margin-top:10px; }
.feat-mark { color:#B0AEF5; font-size:18px; }
.statement { background:linear-gradient(180deg,#0B0D12,#1a1550); }
.statement p { color:#FFE8B0; }
.final { background:linear-gradient(180deg,#3a2a6e,#c06a5a); color:#FFF5EA; --accent-ink:#FFF5EA; }
.final h2 { font-size:clamp(48px,11vw,160px); }
.final .btn-main { color:#1a1550; background:#FFE8B0; }
""",
        backdrop='<span class="bl-stars"></span><span class="bl-sun"></span><svg class="bl-mtn" viewBox="0 0 120 40" preserveAspectRatio="none"><path d="M0 40 L0 20 L22 6 L44 22 L66 4 L92 24 L120 10 L120 40 Z" fill="#241a3e"/><path d="M0 40 L0 30 L30 16 L58 30 L84 14 L120 28 L120 40 Z" fill="#160f2a"/></svg>',
    ),

    # ------------------------------------------------------------------ Deploid
    dict(
        slug="deploid", name="Deploid",
        tag=("CLI · Android", "CLI · Android"),
        tagline=("Fra webapp til Play Store, i én kommando.", "From web app to Play Store, in one command."),
        lead=("Pakker Vite-, Next- og React-apper til signerte Android-pakker — ikoner, signering og Play Store i én flyt.",
              "Packages Vite, Next and React apps as signed Android builds — icons, signing and the Play Store in one flow."),
        cta=("https://deploid.vardir.no", ("Besøk deploid.vardir.no", "Visit deploid.vardir.no")),
        alt=("#funksjoner", ("Hva den gjør", "What it does")),
        statement=("deploid ship --patch", "deploid ship --patch"),
        statement_small=("✓ signert · ✓ publisert", "✓ signed · ✓ published"),
        features_title=("Alt det kjedelige mellom «det virker» og «det er ute».", "All the tedious bits between “it works” and “it's out”."),
        features=[
            ("➜", ("Vite, Next og React", "Vite, Next and React"), ("Finner rammeverket selv og bygger webappen før den pakkes for Android.", "Detects the framework and builds the web app before packaging it for Android.")),
            ("◫", ("Ikoner", "Icons"), ("Lager app-ikonene i alle størrelsene Android krever.", "Generates app icons in every size Android needs.")),
            ("✓", ("Signering", "Signing"), ("Signerte release-pakker, klare for butikken.", "Signed release builds, ready for the store.")),
            ("↑", ("Play Store", "Play Store"), ("Versjonsnummer, bygg og publisering i én og samme flyt.", "Version bump, build and publish in one single flow.")),
        ],
        specs=[(("Type", "Type"), ("Kommandolinje", "Command line")),
               (("Inn", "In"), ("Vite · Next · React", "Vite · Next · React")),
               (("Ut", "Out"), ("Signert Android-pakke", "Signed Android build")),
               (("Mål", "Target"), ("Google Play", "Google Play"))],
        final=("Ship it.", "Ship it."),
        fonts=fonts("JetBrains+Mono:wght@400;500;700;800", "Space+Grotesk:wght@400;500;600"),
        theme="""
  --bg:#0B0D12; --fg:#D9DEE5; --muted:#7D8693; --surface:#11141B; --line:#232838;
  --accent:#65C27C; --accent-ink:#07140B; --accent-2:#6CA8FF; --hero-bg:#0B0D12; --hero-fg:#E8ECF1; --hero-muted:#8A929C;
  --band-bg:#11141B; --band-fg:#65C27C;
  --font-display:'JetBrains Mono',monospace; --font-body:'Space Grotesk',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:800; --display-tracking:-0.06em; --radius:10px; --radius-sm:8px; --shot-radius:10px;
  --shot-shadow:0 0 0 1px #232838, 0 40px 90px -30px rgba(101,194,124,0.35);""",
        css="""
.hero-backdrop { background:repeating-linear-gradient(0deg,rgba(255,255,255,0.025) 0 1px,transparent 1px 3px); }
.hero-backdrop::after { content:''; position:absolute; right:-10%; top:10%; width:60%; height:80%; background:radial-gradient(closest-side,rgba(101,194,124,0.16),transparent); }
.hero-name { font-size:clamp(52px,7.4vw,104px); white-space:nowrap; }
.hero-name::before { content:'➜'; color:#65C27C; font-size:0.5em; vertical-align:0.25em; margin-right:0.25em; }
.hero-name::after { content:''; display:inline-block; width:0.42em; height:0.78em; margin-left:0.1em; vertical-align:-0.06em; background:#65C27C; animation:blink 1.1s steps(1) infinite; }
.eyebrow { color:#6CA8FF; }
.feat { font-family:'Space Grotesk',sans-serif; }
.feat-mark { color:#65C27C; }
.statement p { font-family:'JetBrains Mono',monospace; }
.statement p::before { content:'$ '; color:#6CA8FF; }
.final h2 { font-size:clamp(54px,10vw,150px); }
.final { background:#65C27C; }
""",
        backdrop="",
    ),

    # -------------------------------------------------------------------- Skald
    dict(
        slug="skald", name="Skald",
        tag=("Lokal-først · Notater", "Local-first · Notes"),
        tagline=("Notatene dine. Som vanlige filer.", "Your notes. As plain files."),
        lead=("Markdown-arbeidsbenk med wikilenker, oppgaver, kunnskapsgraf og full-tekst søk — notatene dine som vanlige .md-filer.",
              "A Markdown workbench with wikilinks, tasks, a knowledge graph and full-text search — your notes as plain .md files."),
        cta=("https://skald.vardir.no", ("Besøk skald.vardir.no", "Visit skald.vardir.no")),
        alt=("#funksjoner", ("Funksjoner", "Features")),
        statement=("Ingen database. Ingen innlåsing. Bare en mappe med tekstfiler som er dine.",
                   "No database. No lock-in. Just a folder of text files that are yours."),
        statement_small=("12 notater · 3 oppgaver", "12 notes · 3 tasks"),
        features_title=("Tenk i lenker, ikke i mapper.", "Think in links, not folders."),
        features=[
            ("[[", ("Wikilenker", "Wikilinks"), ("Skriv [[ og lenk til et hvilket som helst annet notat.", "Type [[ and link to any other note.")),
            ("☐", ("Oppgaver", "Tasks"), ("Sjekklister rett i notatene, samlet på tvers av hele hvelvet.", "Checklists right in your notes, gathered across the whole vault.")),
            ("⁂", ("Kunnskapsgraf", "Knowledge graph"), ("Se hvordan tankene dine henger sammen.", "See how your thoughts connect.")),
            ("⌕", ("Full-tekst søk", "Full-text search"), ("Finn alt du har skrevet, med en gang.", "Find everything you've written, instantly.")),
        ],
        specs=[(("Format", "Format"), ("Markdown (.md)", "Markdown (.md)")),
               (("Lagring", "Storage"), ("Lokale filer", "Local files")),
               (("Lenker", "Links"), ("[[Wikilenker]]", "[[Wikilinks]]")),
               (("Adresse", "Address"), ("skald.vardir.no", "skald.vardir.no"))],
        final=("Skriv det ned.", "Write it down."),
        fonts=fonts("Hanken+Grotesk:wght@400;500;600;700;800", "JetBrains+Mono:wght@400;700"),
        theme="""
  --bg:#0a0c10; --fg:#eaeef4; --muted:#8a95a4; --surface:#0f1218; --line:#1d2531;
  --accent:#6ae0c6; --accent-ink:#06140F; --accent-2:#f0a878; --hero-bg:#0a0c10; --hero-fg:#eaeef4; --hero-muted:#a7b1bf;
  --band-bg:#0d1015; --band-fg:#c3ccd8;
  --font-display:'Hanken Grotesk',sans-serif; --font-body:'Hanken Grotesk',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:800; --radius:12px; --radius-sm:8px; --shot-radius:10px;
  --shot-shadow:0 0 0 1px #1d2531, 0 50px 90px -40px rgba(106,224,198,0.35);""",
        css="""
.graph { position:absolute; right:-60px; top:40px; width:640px; height:520px; opacity:0.5; }
.graph line { stroke:#1d2531; stroke-width:1.5; }
.graph circle { fill:#0f1218; stroke:#2b3340; stroke-width:1.5; }
.graph circle.on { fill:#6ae0c6; stroke:none; animation:nodePulse 3s ease-in-out infinite; }
.graph circle.o { fill:#f0a878; stroke:none; }
.hero-tagline { color:#6ae0c6; }
.feat-mark { font-weight:700; color:#6ae0c6; background:rgba(106,224,198,0.13); border-radius:4px; padding:2px 8px; align-self:flex-start; display:inline-flex; }
.feat:nth-child(2) .feat-mark { color:#f0a878; background:rgba(240,168,120,0.13); }
.feat:nth-child(3) .feat-mark { color:#6cb2ff; background:rgba(108,178,255,0.13); }
.statement p span { color:#6ae0c6; }
.final { background:#6ae0c6; }
""",
        backdrop='<svg class="graph" viewBox="0 0 640 520"><line x1="120" y1="120" x2="300" y2="240"/><line x1="480" y1="90" x2="300" y2="240"/><line x1="300" y1="240" x2="520" y2="330"/><line x1="300" y1="240" x2="200" y2="420"/><line x1="520" y1="330" x2="600" y2="460"/><line x1="120" y1="120" x2="60" y2="260"/><circle cx="120" cy="120" r="9"/><circle class="o" cx="480" cy="90" r="9"/><circle cx="520" cy="330" r="9"/><circle cx="200" cy="420" r="9"/><circle cx="600" cy="460" r="7"/><circle cx="60" cy="260" r="7"/><circle class="on" cx="300" cy="240" r="14"/></svg>',
    ),

    # -------------------------------------------------------------------- Vitni
    dict(
        slug="vitni", name="Vitni",
        tag=("Desktop · Etterforskning", "Desktop · Investigation"),
        tagline=("Hver påstand har en kilde.", "Every claim has a source."),
        lead=("En lokal-først arbeidsbenk for strukturerte etterforskninger: entiteter, kildebelagte påstander og tidslinje.",
              "A local-first workbench for structured investigations: entities, sourced claims and a timeline."),
        cta=(GH + "vitni", ("Se på GitHub", "View on GitHub")),
        alt=("#funksjoner", ("Funksjoner", "Features")),
        statement=("Hvem. Hva. Når. Og hvordan vi vet det.", "Who. What. When. And how we know."),
        statement_small=("Glass Harbor · verifisert", "Glass Harbor · verified"),
        features_title=("Struktur for saker som ikke er enkle.", "Structure for cases that aren't simple."),
        features=[
            ('<span class="nd" style="background:#38bdf8"></span>', ("Entiteter", "Entities"), ("Personer, steder, organisasjoner og ting — og hvordan de henger sammen.", "People, places, organisations and things — and how they connect.")),
            ('<span class="nd" style="background:#fbbf24"></span>', ("Kildebelagte påstander", "Sourced claims"), ("Hver påstand knyttes til kilden sin, så du alltid vet hva den bygger på.", "Every claim is tied to its source, so you always know what it rests on.")),
            ('<span class="nd" style="background:#34d399"></span>', ("Tidslinje", "Timeline"), ("Se hendelsene i rekkefølge og hvor bildet har hull.", "See events in order, and where the picture has gaps.")),
            ('<span class="nd" style="background:#e2e8f0"></span>', ("Lokal-først", "Local-first"), ("Saken ligger på din maskin. Sensitive data forlater den ikke.", "The case lives on your machine. Sensitive data never leaves it.")),
        ],
        specs=[(("Plattform", "Platform"), ("Desktop", "Desktop")),
               (("Data", "Data"), ("Lokalt", "Local")),
               (("Modell", "Model"), ("Entiteter · påstander · kilder", "Entities · claims · sources")),
               (("Kildekode", "Source"), ("GitHub", "GitHub"))],
        final=("Følg kildene.", "Follow the sources."),
        fonts=fonts("Inter:wght@400;500;600;700;800", "JetBrains+Mono:wght@400;500"),
        theme="""
  --bg:#0f172a; --fg:#e2e8f0; --muted:#94a3b8; --surface:#111c33; --line:#1e293b;
  --accent:#38bdf8; --accent-ink:#0f172a; --accent-2:#fbbf24; --hero-bg:#0b1220; --hero-fg:#f1f5f9; --hero-muted:#94a3b8;
  --band-bg:#0b1220; --band-fg:#e2e8f0;
  --font-display:'Inter',sans-serif; --font-body:'Inter',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:800; --radius:12px; --radius-sm:8px; --shot-radius:10px;
  --shot-shadow:0 0 0 1px #1e293b, 0 50px 90px -40px rgba(56,189,248,0.35);""",
        css="""
.vgraph { position:absolute; left:-40px; bottom:-60px; width:560px; height:420px; opacity:0.45; }
.vgraph line { stroke:#334155; stroke-width:1.2; stroke-dasharray:3 4; }
.vgraph circle { fill:#1e293b; stroke:#475569; }
.nd { width:12px; height:12px; border-radius:999px; display:inline-block; }
.hero-name::after { content:'verified'; font-family:'Inter',sans-serif; font-size:13px; font-weight:700; letter-spacing:0.02em; color:#0f172a; background:#38bdf8; border-radius:5px; padding:3px 9px; margin-left:16px; vertical-align:0.6em; }
.statement { border-top:1px solid #1e293b; border-bottom:1px solid #1e293b; background-image:radial-gradient(#1e293b 1px,transparent 1.5px); background-size:26px 26px; }
.statement p { color:#f1f5f9; }
.final { background:#38bdf8; }
""",
        backdrop='<svg class="vgraph" viewBox="0 0 560 420"><line x1="80" y1="80" x2="260" y2="200"/><line x1="420" y1="60" x2="260" y2="200"/><line x1="260" y1="200" x2="460" y2="300"/><line x1="260" y1="200" x2="140" y2="340"/><circle cx="80" cy="80" r="10"/><circle cx="420" cy="60" r="10" style="fill:#38bdf8;stroke:none"/><circle cx="460" cy="300" r="10"/><circle cx="140" cy="340" r="10" style="fill:#fbbf24;stroke:none"/><circle cx="260" cy="200" r="16" style="fill:#38bdf8;stroke:none"/></svg>',
    ),

    # ------------------------------------------------------------------- Nuvibe
    dict(
        slug="nuvibe", name="Nuvibe",
        tag=("Desktop · Musikk", "Desktop · Music"),
        tagline=("Ditt eget bibliotek, spilt vakkert.", "Your own library, played beautifully."),
        lead=("Musikkspiller for lokalt bibliotek med spillelister, kø og visualisering — bygget på Electron og SQLite.",
              "A music player for your local library with playlists, a queue and visualisation — built on Electron and SQLite."),
        cta=("https://nuvibe.vardir.no", ("Besøk nuvibe.vardir.no", "Visit nuvibe.vardir.no")),
        alt=("#funksjoner", ("Funksjoner", "Features")),
        statement=("Filene du eier. Albumene du har samlet. Endelig i en spiller som tar dem på alvor.",
                   "The files you own. The albums you've collected. Finally in a player that takes them seriously."),
        statement_small=("Nå spilles · Nattlys — Aurora", "Now playing · Nattlys — Aurora"),
        features_title=("Laget for musikk du faktisk har.", "Made for music you actually own."),
        features=[
            ("♪", ("Lokalt bibliotek", "Local library"), ("Sanger, album og artister fra dine egne filer, raskt indeksert.", "Songs, albums and artists from your own files, quickly indexed.")),
            ("≡", ("Spillelister og kø", "Playlists and queue"), ("Lag spillelister og bygg køen akkurat slik du vil ha den.", "Make playlists and build the queue exactly how you want it.")),
            ("◠", ("Visualisering", "Visualisation"), ("Se musikken mens den spilles.", "See the music as it plays.")),
            ("◆", ("Electron og SQLite", "Electron and SQLite"), ("Et skrivebordsprogram med en ekte database under panseret.", "A desktop app with a real database under the hood.")),
        ],
        specs=[(("Plattform", "Platform"), ("Desktop", "Desktop")),
               (("Bibliotek", "Library"), ("Lokale filer", "Local files")),
               (("Bygget med", "Built with"), ("Electron · SQLite", "Electron · SQLite")),
               (("Adresse", "Address"), ("nuvibe.vardir.no", "nuvibe.vardir.no"))],
        final=("Trykk play.", "Press play."),
        fonts=fonts("Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700", "IBM+Plex+Sans:wght@400;500;600", "IBM+Plex+Mono:wght@400"),
        theme="""
  --bg:#070810; --fg:#F4F4F5; --muted:#a1a1aa; --surface:rgba(255,255,255,0.04); --line:rgba(255,255,255,0.08);
  --accent:#6366f1; --accent-ink:#FFFFFF; --accent-2:#ec4899; --hero-bg:#070810; --hero-fg:#FFFFFF; --hero-muted:#a1a1aa;
  --band-bg:#0d1020; --band-fg:#F4F4F5;
  --font-display:'Fraunces',serif; --font-body:'IBM Plex Sans',sans-serif; --font-mono:'IBM Plex Mono',monospace;
  --display-weight:700; --display-tracking:-0.035em; --radius:18px; --radius-sm:999px; --shot-radius:16px;
  --shot-shadow:0 50px 100px -40px rgba(99,102,241,0.7);""",
        css="""
.blob { position:absolute; border-radius:50%; filter:blur(80px); opacity:0.55; animation:drift 16s ease-in-out infinite; }
.hero-name { background:linear-gradient(120deg,#fff 20%,#a5a8ff 55%,#ec4899); -webkit-background-clip:text; background-clip:text; color:transparent; font-style:italic; }
.btn-main { background:linear-gradient(135deg,#6366f1,#ec4899); }
.feat { backdrop-filter:blur(10px); background:linear-gradient(180deg,rgba(255,255,255,0.06),rgba(255,255,255,0.015)); }
.feat-mark { width:42px; height:42px; border-radius:50%; justify-content:center; font-size:18px; color:#fff; background:linear-gradient(135deg,#6366f1,#ec4899); }
.eq { display:inline-flex; align-items:flex-end; gap:3px; height:22px; margin-left:12px; vertical-align:middle; }
.eq i { width:4px; border-radius:2px; background:#ec4899; }
.eq i:nth-child(1) { animation:eq1 0.9s ease-in-out infinite; }
.eq i:nth-child(2) { animation:eq2 0.7s ease-in-out infinite; background:#6366f1; }
.eq i:nth-child(3) { animation:eq3 1.1s ease-in-out infinite; }
.statement { background:linear-gradient(135deg,#0d1020,#1a1035); }
.statement p { font-weight:600; font-style:italic; }
.final { background:linear-gradient(135deg,#6366f1,#ec4899); }
.final h2 { font-style:italic; }
""",
        backdrop='<span class="blob" style="width:480px;height:480px;right:5%;top:10%;background:#6366f1"></span><span class="blob" style="width:380px;height:380px;right:-6%;top:40%;background:#ec4899;animation-delay:-7s"></span><span class="blob" style="width:300px;height:300px;left:-6%;bottom:-10%;background:#4338ca;animation-delay:-3s"></span>',
    ),

    # ------------------------------------------------------------- Sindri Pixel
    dict(
        slug="sindri-pixel", name="Sindri Pixel", mock="Sindri Pixel",
        tag=("Desktop · Pixel art", "Desktop · Pixel art"),
        tagline=("Pikselkunst, én rute om gangen.", "Pixel art, one square at a time."),
        lead=("Pikselkunst-studio med lag, animasjonstidslinje, innebygde leksjoner og AI-komponerte rammer — bygget på Tauri.",
              "A pixel art studio with layers, an animation timeline, built-in lessons and AI-composed frames — built on Tauri."),
        cta=("https://sindri.vardir.no", ("Besøk sindri.vardir.no", "Visit sindri.vardir.no")),
        alt=("../sindri/", ("Sindri-motoren", "The Sindri engine")),
        statement=("32 × 32 piksler. 4 rammer. 120 ms. Én liten drone som lever.",
                   "32 × 32 pixels. 4 frames. 120 ms. One small drone, alive."),
        statement_small=("drone.sindri", "drone.sindri"),
        features_title=("Alt du trenger for å tegne — og lære å tegne.", "Everything you need to draw — and to learn to draw."),
        features=[
            ("▦", ("Lag", "Layers"), ("Bygg opp figurer i lag, med egne paletter.", "Build up sprites in layers, with your own palettes.")),
            ("▭▭", ("Animasjons\u00adtidslinje", "Animation timeline"), ("Ramme for ramme, med timing per ramme og forhåndsvisning.", "Frame by frame, with per-frame timing and preview.")),
            ("✎", ("Innebygde leksjoner", "Built-in lessons"), ("Lær pikselkunst inne i verktøyet du tegner i.", "Learn pixel art inside the tool you draw in.")),
            ("✦", ("AI-komponerte rammer", "AI-composed frames"), ("Få forslag til neste rammer i animasjonen.", "Get suggestions for the next frames of your animation.")),
        ],
        specs=[(("Plattform", "Platform"), ("Desktop", "Desktop")),
               (("Bygget med", "Built with"), ("Tauri", "Tauri")),
               (("Familie", "Family"), ("Sindri", "Sindri")),
               (("Adresse", "Address"), ("sindri.vardir.no", "sindri.vardir.no"))],
        final=("Plasser første piksel.", "Place the first pixel."),
        fonts=fonts("Silkscreen:wght@400;700", "Inter:wght@400;500;600;700", "JetBrains+Mono:wght@400"),
        theme="""
  --bg:#0d1117; --fg:#e6e1d4; --muted:#a8a298; --surface:#10151c; --line:#262d38;
  --accent:#f0c050; --accent-ink:#1a1a1a; --accent-2:#6dbcdb; --hero-bg:#141a22; --hero-fg:#e6e1d4; --hero-muted:#a8a298;
  --band-bg:#d4541e; --band-fg:#1a1a1a;
  --font-display:'Silkscreen',monospace; --font-body:'Inter',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:700; --display-tracking:-0.01em; --radius:4px; --radius-sm:4px; --shot-radius:6px;
  --shot-shadow:8px 8px 0 #000;""",
        css="""
.hero-backdrop { background-image:linear-gradient(rgba(110,105,96,0.18) 1px,transparent 1px),linear-gradient(90deg,rgba(110,105,96,0.18) 1px,transparent 1px); background-size:24px 24px; }
.hero-name { font-size:clamp(44px,7.5vw,104px); line-height:1; text-shadow:5px 5px 0 #d4541e; }
.btn { border:2px solid #000; box-shadow:4px 4px 0 #000; }
.btn:hover { transform:translate(2px,2px); box-shadow:2px 2px 0 #000; }
.btn-alt { background:#1c232d; }
.feat { border:2px solid #262d38; box-shadow:5px 5px 0 #000; }
.feat-mark { font-family:'Silkscreen',monospace; font-size:16px; color:#6dbcdb; }
.feat:nth-child(2) .feat-mark { color:#9bb070; }
.feat:nth-child(3) .feat-mark { color:#d4541e; }
.statement p { font-family:'Silkscreen',monospace; font-weight:400; font-size:clamp(26px,4.2vw,56px); line-height:1.2; letter-spacing:0; }
.final { background:#6dbcdb; color:#1a1a1a; --accent-ink:#1a1a1a; }
.final h2 { font-size:clamp(36px,7vw,96px); line-height:1.05; }
.final .btn-main { color:#f0c050; background:#1a1a1a; }
.final .btn-alt { color:var(--fg); }
.palette { position:absolute; right:3%; bottom:6%; display:grid; grid-template-columns:repeat(4,22px); gap:6px; opacity:0.7; }
.palette span { width:22px; height:22px; }
""",
        backdrop='<div class="palette"><span style="background:#6dbcdb"></span><span style="background:#3a6e8a"></span><span style="background:#9bb070"></span><span style="background:#5a7038"></span><span style="background:#d4541e"></span><span style="background:#e05555"></span><span style="background:#a8a298"></span><span style="background:#e6e1d4;animation:swatchCycle 5s steps(1) infinite"></span></div>',
    ),

    # -------------------------------------------------------------------- Tunga
    dict(
        slug="tunga", name="Tunga",
        tag=("Utviklerverktøy · i18n", "Developer tool · i18n"),
        tagline=("Finn hver hardkodede streng. Oversett resten.", "Find every hard-coded string. Translate the rest."),
        lead=("Finner hardkodede UI-strenger og automatiserer i18n-migrering med trygge, lesbare kodeendringer.",
              "Finds hard-coded UI strings and automates i18n migration with safe, readable code changes."),
        cta=(GH + "tunga", ("Se på GitHub", "View on GitHub")),
        alt=("#funksjoner", ("Slik virker det", "How it works")),
        statement=('- <button>Save</button>\n+ {t("ui.header.save")}', '- <button>Save</button>\n+ {t("ui.header.save")}'),
        statement_small=("Header.tsx:12", "Header.tsx:12"),
        features_title=("Internasjonalisering uten en uke med søk-og-erstatt.", "Internationalisation without a week of find-and-replace."),
        features=[
            ("⌕", ("Skann", "Scan"), ("Finner tekst i JSX og i attributter som placeholder og title.", "Finds text in JSX and in attributes like placeholder and title.")),
            ("+", ("Migrer", "Migrate"), ("Bytter strengene ut med oversettelsesnøkler automatisk.", "Swaps the strings for translation keys automatically.")),
            ("✓", ("Trygge endringer", "Safe changes"), ("Endringer som ikke ødelegger koden din.", "Changes that don't break your code.")),
            ("≡", ("Lesbare diffs", "Readable diffs"), ("Resultatet er kode du gjerne vil lese og gjennomgå.", "The result is code you're happy to read and review.")),
        ],
        specs=[(("Type", "Type"), ("Utviklerverktøy", "Developer tool")),
               (("Gjør", "Does"), ("i18n-migrering", "i18n migration")),
               (("Finner", "Finds"), ("JSX-tekst · attributter", "JSX text · attributes")),
               (("Kildekode", "Source"), ("GitHub", "GitHub"))],
        final=("tunga scan", "tunga scan"),
        fonts=fonts("JetBrains+Mono:wght@400;500;700;800", "Space+Grotesk:wght@400;500;600;700"),
        theme="""
  --bg:#0E1016; --fg:#DDE1E8; --muted:#7E8696; --surface:#151821; --line:#232838;
  --accent:#9D9BF0; --accent-ink:#0E1016; --accent-2:#65C27C; --hero-bg:#0E1016; --hero-fg:#EEF0F4; --hero-muted:#8A929C;
  --band-bg:#151821; --band-fg:#DDE1E8;
  --font-display:'Space Grotesk',sans-serif; --font-body:'Space Grotesk',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:700; --radius:10px; --radius-sm:8px; --shot-radius:10px;
  --shot-shadow:0 0 0 1px #232838, 0 40px 90px -30px rgba(157,155,240,0.35);""",
        css="""
.codebg { position:absolute; right:4%; bottom:4%; text-align:right; font-family:'JetBrains Mono',monospace; font-size:14px; line-height:2; color:#1B1F2A; white-space:pre; }
.hero-name { font-family:'JetBrains Mono',monospace; letter-spacing:-0.06em; }
.hero-tagline { font-family:'Space Grotesk',sans-serif; }
.feat-mark { font-weight:700; font-size:16px; }
.feat:nth-child(1) { border-left:3px solid #9D9BF0; }
.feat:nth-child(2) { border-left:3px solid #65C27C; }
.feat:nth-child(2) .feat-mark { color:#65C27C; }
.feat:nth-child(3) { border-left:3px solid #65C27C; }
.feat:nth-child(3) .feat-mark { color:#65C27C; }
.feat:nth-child(4) { border-left:3px solid #E8B84A; }
.feat:nth-child(4) .feat-mark { color:#E8B84A; }
.statement p { font-family:'JetBrains Mono',monospace; font-weight:500; white-space:pre-wrap; font-size:clamp(20px,3.6vw,46px); line-height:1.6; letter-spacing:-0.03em; }
.statement p { background:linear-gradient(180deg,rgba(224,96,90,0.14) 0 50%,rgba(101,194,124,0.14) 50% 100%); padding:6px 18px; border-radius:8px; display:inline-block; }
.final h2 { font-family:'JetBrains Mono',monospace; font-size:clamp(40px,9vw,128px); }
.final h2::before { content:'➜ '; }
""",
        backdrop='<div class="codebg" aria-hidden="true">&lt;h1&gt;Welcome back&lt;/h1&gt;\n&lt;input placeholder="Search" /&gt;\n&lt;button title="Close"&gt;×&lt;/button&gt;\n&lt;p&gt;No results found&lt;/p&gt;\n&lt;span&gt;Loading…&lt;/span&gt;\n&lt;label&gt;Email&lt;/label&gt;</div>',
    ),

    # ------------------------------------------------------------------- Friskr
    dict(
        slug="friskr", name="friskr", mock="Friskr",
        tag=("Android · Web", "Android · Web"),
        tagline=("Spis maten før den går ut.", "Eat it before it expires."),
        lead=("Delt husholdnings-app for matlager og utløpsdatoer, med strekkode- og datoskanning. Norsk først.",
              "A shared household app for food storage and expiry dates, with barcode and date scanning. Norwegian first."),
        cta=(GH + "friskr", ("Se på GitHub", "View on GitHub")),
        alt=("#funksjoner", ("Funksjoner", "Features")),
        statement=("Melk: 5 dager. Kylling: i dag. Osten … ja, den skulle vært spist.",
                   "Milk: 5 days. Chicken: today. The cheese … yes, that should have been eaten."),
        statement_small=("Kjøl · Frys · Skap", "Fridge · Freezer · Pantry"),
        features_title=("Hele husstanden, samme kjøleskap.", "The whole household, the same fridge."),
        features=[
            ('<b class="pill ok">5 d</b>', ("Utløpsdatoer", "Expiry dates"), ("Se hva som må spises først, sortert etter dato.", "See what needs eating first, sorted by date.")),
            ('<b class="pill warn">Skann</b>', ("Strekkode og dato", "Barcode and date"), ("Skann strekkoden og datoen på pakken i stedet for å taste.", "Scan the barcode and the date on the pack instead of typing.")),
            ('<b class="pill ok">Delt</b>', ("For hele husstanden", "For the whole household"), ("Alle ser det samme lageret, så ingen kjøper melk nummer tre.", "Everyone sees the same stock, so nobody buys a third carton of milk.")),
            ('<b class="pill no">NO</b>', ("Norsk først", "Norwegian first"), ("Laget for norske varer og norske kjøkken.", "Made for Norwegian groceries and Norwegian kitchens.")),
        ],
        specs=[(("Plattform", "Platform"), ("Android · Web", "Android · Web")),
               (("Skanning", "Scanning"), ("Strekkode · dato", "Barcode · date")),
               (("Lager", "Storage"), ("Kjøl · frys · skap", "Fridge · freezer · pantry")),
               (("Språk", "Language"), ("Norsk først", "Norwegian first"))],
        final=("Mindre matsvinn.", "Less food waste."),
        fonts=fonts("Inter:wght@400;500;600;700;800;900", "JetBrains+Mono:wght@400"),
        theme="""
  --bg:#F6FBF8; --fg:#16241B; --muted:#56665C; --surface:#FFFFFF; --line:#DCEBE1;
  --accent:#15a05a; --accent-ink:#FFFFFF; --hero-bg:#E7F4EC; --hero-fg:#16241B; --hero-muted:#3A463E;
  --band-bg:#15a05a; --band-fg:#FFFFFF;
  --font-display:'Inter',sans-serif; --font-body:'Inter',sans-serif; --font-mono:'JetBrains Mono',monospace;
  --display-weight:900; --display-tracking:-0.05em; --radius:24px; --radius-sm:999px; --shot-radius:22px;
  --shot-shadow:0 40px 80px -30px rgba(21,160,90,0.45);""",
        css="""
.hero { background:linear-gradient(135deg,#E7F4EC,#CFE7D7); }
.hero-backdrop::before { content:''; position:absolute; right:-120px; top:-80px; width:520px; height:520px; border-radius:50%; background:#fff; opacity:0.45; }
.hero-name { color:#15a05a; }
.pill { font-family:'Inter',sans-serif; font-size:12px; font-weight:700; border-radius:999px; padding:4px 11px; }
.pill.ok { color:#15a05a; background:#E3F4EA; }
.pill.warn { color:#C2722C; background:#FBEFDF; }
.pill.no { color:#D35D50; background:#FBE7E5; }
.feat { border:none; box-shadow:0 14px 34px -22px rgba(21,80,50,0.35); }
.feat:nth-child(2) .pill { animation:badgePulse 2.4s ease-in-out infinite; }
.statement p { font-weight:800; }
.final { background:linear-gradient(135deg,#E7F4EC,#CFE7D7); color:#16241B; --accent-ink:#16241B; }
.final .btn-main { color:#fff; background:#15a05a; }
""",
        backdrop="",
    ),
]


# ── Page template ───────────────────────────────────────────────────────────

HEAD_SCRIPT = """<script>
// Language: an explicit choice wins, then ?lang=, then the browser. Norwegian is the default.
(function () {
  var lang = 'no';
  try {
    var q = new URLSearchParams(location.search).get('lang');
    var saved = localStorage.getItem('vardirLang');
    if (q === 'en' || q === 'no') lang = q;
    else if (saved === 'en' || saved === 'no') lang = saved;
    else if (!/^(nb|nn|no)\\b/i.test(navigator.language || '')) lang = 'en';
  } catch (e) { /* keep Norwegian */ }
  document.documentElement.setAttribute('data-lang', lang);
})();
</script>"""


def ext(url):
    return url.startswith("http")


def link_attrs(url):
    return ' target="_blank" rel="noopener"' if ext(url) else ""


def render(p, mocks, others):
    name = p["name"]
    slug = p["slug"]
    title_no = f"{name} — {p['tagline'][0]} · Vardir"
    title_en = f"{name} — {p['tagline'][1]} · Vardir"
    desc_no, desc_en = p["lead"]
    layout = p.get("layout", "split")
    cta_url, cta_label = p["cta"]
    alt_url, alt_label = p["alt"]
    mock = mocks[p.get("mock", name)]

    feats = []
    for i, (mark, title, text) in enumerate(p["features"], 1):
        mark_html = mark if mark is not None else ""
        if mark is None:
            mark_html = ""
        elif not mark.startswith("<"):
            mark_html = esc(mark)
        feats.append(
            f'      <div class="feat">\n'
            f'        <div class="feat-mark" aria-hidden="true">{mark_html}</div>\n'
            f'        {t("h3", title)}\n'
            f'        {t("p", text)}\n'
            f'      </div>')

    specs = "\n".join(
        f'      <div class="spec">{t("dt", k)}{t("dd", v)}</div>' for k, v in p["specs"])

    more = "\n".join(
        f'      <a class="more-card" href="../{o["slug"]}/">{t("span", o["tag"])}<strong>{esc(o["name"])}</strong></a>'
        for o in others)

    note = ""
    if p.get("note"):
        note = "\n    " + t("div", p["note"], "pfoot-note")

    statement = t("p", p["statement"])
    if slug == "nuvibe":
        statement = statement.replace("</p>", '<span class="eq" aria-hidden="true"><i></i><i></i><i></i></span></p>')

    return f"""<!DOCTYPE html>
<html lang="nb" data-title-en="{esc(title_en)}" data-desc-en="{esc(desc_en)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title_no)}</title>
<meta name="description" content="{esc(desc_no)}">
<link rel="icon" type="image/svg+xml" href="../../assets/img/favicon.svg">
<link rel="icon" type="image/png" href="../../assets/img/appicon.png">
<link rel="apple-touch-icon" href="../../assets/img/appicon.png">
<link rel="canonical" href="https://vardir.no/prosjekter/{slug}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Vardir">
<meta property="og:locale" content="nb_NO">
<meta property="og:url" content="https://vardir.no/prosjekter/{slug}/">
<meta property="og:title" content="{esc(name)} — {esc(p['tagline'][0])}">
<meta property="og:description" content="{esc(desc_no)}">
<meta property="og:image" content="https://vardir.no/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600&family=Space+Mono:wght@400&display=swap" rel="stylesheet">
<link href="{esc(p['fonts'])}" rel="stylesheet">
<link rel="stylesheet" href="../../assets/css/project.css">
<style>
:root {{{p['theme']}
}}
{p['css'].strip()}
</style>
{HEAD_SCRIPT}
</head>
<body class="p-{slug} layout-{layout}">

<header class="pbar">
  <div class="pbar-in">
    <a class="pbar-home" href="../../">{HEX.format(s=26)}<span>Vardir</span></a>
    <a class="pbar-back" href="../../#arbeid" data-en="← All projects">← Alle prosjekter</a>
    <span class="pbar-sp"></span>
    <button class="lang-toggle" id="langToggle" type="button" aria-label="View this page in English" lang="en">EN</button>
    <a class="pbar-cta" href="{esc(cta_url)}"{link_attrs(cta_url)}>{esc(name)} ↗</a>
  </div>
</header>

<main>
<section class="hero">
  <div class="hero-backdrop" aria-hidden="true">{p.get('backdrop', '')}</div>
  <div class="hero-inner wrap">
    <div class="hero-copy">
      {t("div", p["tag"], "eyebrow")}
      <h1 class="hero-name">{esc(name)}</h1>
      {t("p", p["tagline"], "hero-tagline")}
      {t("p", p["lead"], "hero-lead")}
      <div class="hero-actions">
        <a class="btn btn-main" href="{esc(cta_url)}"{link_attrs(cta_url)}>{t("span", cta_label)} <span aria-hidden="true">→</span></a>
        <a class="btn btn-alt" href="{esc(alt_url)}"{link_attrs(alt_url)}>{t("span", alt_label)}</a>
      </div>
    </div>
    <div class="hero-shot" aria-hidden="true"><div class="shot"><div class="shot-zoom">{mock}</div></div></div>
  </div>
</section>

<section class="statement">
  <div class="wrap">
    {statement}
    {t("small", p["statement_small"])}
  </div>
</section>

<section class="features" id="funksjoner">
  <div class="wrap">
    <div class="section-head">
      {t("div", ("Funksjoner", "Features"), "eyebrow")}
      {t("h2", p["features_title"])}
    </div>
    <div class="feat-grid">
{chr(10).join(feats)}
    </div>
  </div>
</section>

<section class="specs">
  <div class="wrap">
    <dl class="spec-list">
{specs}
    </dl>
  </div>
</section>

<section class="final">
  <div class="wrap">
    {t("h2", p["final"])}
    {t("p", (f"{name} er laget av Vardir, et uavhengig utviklingsstudio i Halden.", f"{name} is made by Vardir, an independent software studio in Halden, Norway."))}
    <div class="hero-actions">
      <a class="btn btn-main" href="{esc(cta_url)}"{link_attrs(cta_url)}>{t("span", cta_label)} <span aria-hidden="true">→</span></a>
      <a class="btn btn-alt" href="../../#kontakt" data-en="Work with me">Jobb med meg</a>
    </div>
  </div>
</section>

<section class="more">
  <div class="wrap">
    <div class="more-head">
      {t("h2", ("Mer fra Vardir", "More from Vardir"))}
      <a href="../../#arbeid" data-en="All projects →">Alle prosjekter →</a>
    </div>
    <div class="more-grid">
{more}
    </div>
  </div>
</section>
</main>

<footer class="pfoot">
  <div class="pfoot-in wrap">
    <a class="pbar-home" href="../../">{HEX.format(s=24)}<span>Vardir</span></a>
    {t("span", ("Halden, Norge · © 2026 Vardir", "Halden, Norway · © 2026 Vardir"))}
    <a href="mailto:chris@vardir.no">chris@vardir.no</a>{note}
  </div>
</footer>

<script src="../../assets/js/project.js"></script>
</body>
</html>
"""


def main():
    mocks = read_mocks()
    n = len(PROJECTS)
    for i, p in enumerate(PROJECTS):
        others = [PROJECTS[(i + k) % n] for k in (1, 2, 3)]
        page = render(p, mocks, others)
        d = os.path.join(OUT, p["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(page)
        print("wrote prosjekter/%s/index.html" % p["slug"])


if __name__ == "__main__":
    main()
