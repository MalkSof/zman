"""Builds the website.

    SITE=tuhoravale python scripts/build_site.py

writes the site of the app, https://tuhoravale.com/, into dist/tuhoravale:
the landing page in Spanish, the blog (see blog.py), the pages around them
(see pages.py and features.py), the script behind the install command (site/install.ps1),
sitemap.xml, robots.txt, llms.txt and the file that proves to IndexNow that
the site is ours (scripts/indexnow.py tells the search engines what changed).

After a release, VERSION and INSTALLER_SHA256 change together: the install
command refuses a file that is not the one named here.

Without SITE it writes docs/, which GitHub Pages serves at the address the
project had while the app was called zman. That site moved (see MOVED_TO):
each of its pages is now a short note that sends to the same page of the
new one.

site/index.html is in Spanish, the only language of the site.

The address of the site is https://malksof.github.io/zman/ unless the file
site/CNAME exists; then it is the domain written there (for example
zman.example.com), and GitHub Pages serves the site on that domain.

    python scripts/build_site.py

The dashboard demo under docs/demo is rebuilt separately by demo_site.py.
"""
import html, io, json, os, re, shutil

import blog
import features
import pages

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "site")
OUT = os.path.join(ROOT, "docs")
URL = "https://malksof.github.io/zman/"
if os.path.exists(os.path.join(SRC, "CNAME")):
    URL = "https://%s/" % io.open(os.path.join(SRC, "CNAME"), encoding="utf-8").read().strip()
REPO = "https://github.com/MalkSof/zman"
VERSION = "0.7.1"
# The installer of that version, as the release workflow names it.
INSTALLER = "%s/releases/download/v%s/TuHoraVale_%s_x64-setup.exe" % (REPO, VERSION, VERSION)
# The SHA-256 of that file, as its release page shows it.
INSTALLER_SHA256 = "a2e41f91204a25359a12be46491b786ca2da8acdd491abb75905d9febff8755b"
# The day the landing page and the install page last changed, and the day
# the privacy and terms pages did.
UPDATED = "2026-12-29"
LEGAL_UPDATED = "2026-12-27"
# The day the page that explains the app and the rate calculator last changed.
GUIDES_UPDATED = "2026-12-29"
# What scripts/indexnow.py shows the search engines that take part in
# IndexNow. It is public: the site serves it at /<key>.txt.
INDEXNOW_KEY = "ad54d0c6edf3e9a0133c1efee574235f"
# What Google Search Console gives to prove the site is ours, from its "HTML
# tag" method: only the value of `content`. Empty until its owner has it.
GOOGLE_VERIFICATION = ""
MAKER = {"@type": "Organization", "name": "MalkaDigital", "url": "https://malkadigital.com/"}
# Written where the old name of the app has to stay as it is; see RENAME.
OLD_NAME = "ZMAN_OLD"
# The hosted service, sold as Tu Hora Vale. With CLOUD_URL empty the plan's
# button leads to the waitlist instead of the sign-up page.
CLOUD_URL = "https://app.tuhoravale.com"
PRICE_ARS = "9.900"
TRIAL_DAYS = 15
# Whether any account can invoice through ARCA. Until then the site says it
# is coming, and the page about it is not built.
INVOICES_OPEN = True
INVOICES = {
    True: {"short": "desde tus horas", "tag": "", "plan": "Facturas de ARCA desde tus horas",
           "text": "Elegís el cliente y el mes, ponés tu precio por hora y la factura sale armada con las horas que registraste. Por ahora hay cupo limitado para conectar tu CUIT."},
    False: {"short": "muy pronto", "tag": ' <span class="soon">Muy pronto</span>', "plan": "Muy pronto: facturas de ARCA desde tus horas",
            "text": "Vas a elegir el cliente y el mes, poner tu precio por hora y la factura va a salir armada con las horas que registraste."},
}[INVOICES_OPEN]
CLOUD = {
    "en": {"price": "ARS " + PRICE_ARS.replace(".", ","), "open": "Try it %d days free" % TRIAL_DAYS, "open_note": "No card needed. Cancel any time.",
           "closed": "Tell me when it opens", "closed_note": "Opening soon. %d days free when it does." % TRIAL_DAYS},
    "es": {"price": "$" + PRICE_ARS, "open": "Probar %d días gratis" % TRIAL_DAYS, "open_note": "Sin tarjeta. Cancelás cuando quieras.",
           "closed": "Avisame cuando abra", "closed_note": "Abre muy pronto, con %d días gratis." % TRIAL_DAYS},
}
# Where "Join the waitlist" leads. Put the address of a form here (one that
# collects an email) to replace the default, which opens a GitHub issue.
WAITLIST = {
    "cloud": REPO + "/issues/new?title=Waitlist%3A+zman+Cloud&body=I+want+to+know+when+zman+Cloud+opens.",
    "teams": REPO + "/issues/new?title=Waitlist%3A+zman+for+teams&body=I+want+to+know+when+zman+for+teams+opens.%0A%0AHow+many+people%3A+",
}

PAGES = {
    "en": {
        "path": "",
        "locale": "en_US",
        "title": "zman · Hours per client and your real hourly rate, for freelancers",
        "description": "Free automatic time tracker for freelancers. zman splits your hours by client without timers, "
                       "crosses them with what you get paid and shows your real rate per hour. Open source, for Windows.",
        "card_title": "Know what you earn per hour with each client.",
        "faq_title": "Questions people ask",
        "posts_title": "From the blog",
        "posts_more": "All articles",
        "faq": [
            ("Is zman free?",
             "The app is free and open source under the MIT license, with no account needed: you download it and it works, including hours per client and your rate per hour. Tu Hora Vale is our optional paid service on top of it: it adds a web panel, your phone and several computers."),
            ("How does it know which client I am working for?",
             "You add each client once, with a word that shows up in the window title (usually the project folder your editor or terminal displays), the client's website or an app. From then on zman assigns the time by itself, and it suggests the project folders it saw that have no client yet. You can change the rules at any time."),
            ("How does it compute my rate per hour?",
             "You enter what each client paid, in pesos, dollars or euros, or you tell your AI assistant and it saves it. zman divides what was paid in the month by the hours it tracked for that client. Your own projects count hours but have no rate."),
            ("Is it an alternative to RescueTime?",
             "Yes. Like RescueTime, zman tracks the apps and websites you use automatically and gives you a productivity score, categories and focus time. The difference is that zman is open source and keeps your data in a file on your own computer instead of in someone else's cloud."),
            ("How does it work with Claude and ChatGPT?",
             "zman speaks MCP, the protocol AI assistants use to reach tools. Press Connect in the app and Claude Desktop can answer questions like \"where did my week go?\" from your real numbers. With your own zman server, ChatGPT and Claude on the web connect too. Assistants only receive totals, never window titles."),
            ("Can it block distracting websites?",
             "Yes. Start a focus session to block entertainment and social media for 25, 50 or 90 minutes, set daily limits such as \"YouTube, 30 minutes a day\", or block sites during your working hours. Blocking uses the zman browser extension."),
            ("What does zman record? Is it private?",
             "Only the name of the app in use, the window title, the address of the site in your browser and for how long. It never records keystrokes, screenshots or the content of pages, and it skips private browser windows. Nothing leaves your computer unless you sign in to a server you run yourself."),
            ("Which systems does it support?",
             "Windows 10 and 11 today, with an Android companion app for phone usage. macOS and Linux are not supported yet."),
        ],
    },
    "es": {
        "path": "es/",
        "locale": "es_AR",
        "title": "zman · Horas por cliente y tu tarifa real por hora, para freelancers",
        "description": "Time tracker automático y gratis para freelancers. zman separa tus horas por cliente sin cronómetros, "
                       "las cruza con lo que cobrás y te muestra tu tarifa real por hora. Open source, para Windows.",
        "card_title": "Sabé cuánto ganás por hora con cada cliente.",
        "faq_title": "Preguntas frecuentes",
        "posts_title": "Del blog",
        "posts_more": "Todos los artículos",
        "faq": [
            ("¿zman es gratis?",
             "La app es gratis y open source, con licencia MIT, y no pide cuenta: la descargás y funciona, con las horas por cliente y tu tarifa por hora incluidas. Tu Hora Vale es nuestro servicio pago opcional arriba de la app: suma el panel web, el celular y varias computadoras."),
            ("¿Cómo sabe para qué cliente estoy trabajando?",
             "Cargás cada cliente una sola vez, con una palabra que aparece en el título de la ventana (casi siempre la carpeta del proyecto que muestran tu editor o tu terminal), el sitio del cliente o una app. Desde ahí zman asigna el tiempo solo, y te sugiere las carpetas de proyecto que vio y todavía no tienen cliente. Las reglas se pueden cambiar cuando quieras."),
            ("¿Cómo calcula mi tarifa por hora?",
             "Cargás lo que te pagó cada cliente, en pesos, dólares o euros, o se lo decís a tu asistente de IA y lo anota. zman divide lo cobrado en el mes por las horas que registró para ese cliente. Tus proyectos propios cuentan horas pero no tienen tarifa."),
            ("¿Puedo facturar en ARCA desde zman?",
             "Todavía no. Estamos trabajando para que Tu Hora Vale arme la factura de ARCA a partir de las horas del mes. Hoy zman mide las horas y calcula tu tarifa; la factura la seguís haciendo donde la hacés siempre."),
            ("¿Es una alternativa a RescueTime?",
             "Sí. Igual que RescueTime, zman registra solo las apps y los sitios que usás y te da un puntaje de productividad, categorías y tiempo de foco. La diferencia es que zman es open source y guarda tus datos en un archivo en tu propia computadora, no en la nube de otro."),
            ("¿Cómo funciona con Claude y ChatGPT?",
             "zman habla MCP, el protocolo que usan los asistentes de IA para conectarse a herramientas. Tocás Conectar en la app y Claude Desktop puede responder preguntas como \"¿en qué se me fue la semana?\" con tus números reales. Con tu propio servidor zman también se conectan ChatGPT y Claude en la web. Los asistentes solo reciben totales, nunca títulos de ventanas."),
            ("¿Puede bloquear sitios que distraen?",
             "Sí. Iniciá una sesión de foco para bloquear entretenimiento y redes sociales por 25, 50 o 90 minutos, poné límites diarios como \"YouTube, 30 minutos por día\", o bloqueá sitios en tu horario de trabajo. El bloqueo usa la extensión de navegador de zman."),
            ("¿Qué registra zman? ¿Es privado?",
             "Solo el nombre de la app en uso, el título de la ventana, la dirección del sitio en tu navegador y por cuánto tiempo. Nunca registra teclas, capturas de pantalla ni el contenido de las páginas, y saltea las ventanas privadas del navegador. Nada sale de tu computadora salvo que inicies sesión en un servidor tuyo."),
            ("¿En qué sistemas funciona?",
             "Hoy en Windows 10 y 11, con una app Android complementaria para el uso del teléfono. macOS y Linux todavía no están soportados."),
        ],
    },
}

ALL_LANGS = tuple(PAGES)
BRAND = "zman"
# Exact pieces of text to change on every page written, and sections to drop.
REPLACE = []
DROP = []
# A pattern for the name of the app where the site calls it something else.
RENAME = None
# Where the Spanish home page really lives, when it is not this site.
HOME_CANONICAL = {"es": "https://tuhoravale.com/"}
# The site this one moved to. Every page written here becomes a note that
# sends visitors and search engines to its Spanish version over there.
MOVED_TO = "https://tuhoravale.com/"
MOVED = """<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Tu Hora Vale</title>
  <link rel="canonical" href="{target}">
  <meta http-equiv="refresh" content="0; url={target}">
</head>
<body>
  <p>zman ahora se llama Tu Hora Vale y su sitio se mudó. zman is now called Tu Hora Vale and its site has moved: <a href="{target}">{target}</a></p>
</body>
</html>
"""

# `SITE=tuhoravale python scripts/build_site.py` builds, from these same
# sources, the site of the hosted product into dist/tuhoravale: Spanish
# only, under its own name, with the posts written for freelancers.
if os.environ.get("SITE") == "tuhoravale":
    BRAND = "Tu Hora Vale"
    URL = "https://tuhoravale.com/"
    OUT = os.path.join(ROOT, "dist", "tuhoravale")
    HOME_CANONICAL = {}
    MOVED_TO = None
    page = PAGES["es"]
    page.update(
        path="",
        title="Tu Hora Vale: control de horas por cliente y tu tarifa real",
        description="Control de horas automático para freelancers: mide tu trabajo sin cronómetro, lo separa por cliente "
                    "y te muestra cuánto ganás por hora. App gratis para Windows.",
        card_title="Sabé cuánto ganás por hora con cada cliente",
    )
    keep = {q: a for q, a in page["faq"]}
    page["faq"] = [
        ("¿Tu Hora Vale es gratis?",
         "La app de escritorio es gratis y open source: la descargás y funciona sin cuenta, con las horas por cliente "
         "y tu tarifa por hora incluidas. El plan Freelancer suma el panel web, el celular y varias computadoras: cuesta $%s pesos argentinos por mes, "
         "con %d días de prueba sin tarjeta." % (PRICE_ARS, TRIAL_DAYS)),
        ("¿Cómo sabe para qué cliente estoy trabajando?", keep["¿Cómo sabe para qué cliente estoy trabajando?"]),
        ("¿Cómo calcula mi tarifa por hora?", keep["¿Cómo calcula mi tarifa por hora?"]),
        ("¿Puedo facturar en ARCA desde Tu Hora Vale?",
         "Sí, con el plan Freelancer. Conectás tu CUIT una vez y hacés facturas A, B o C y notas de crédito a partir de las horas del mes, con CAE y código QR. Por ahora hay cupo limitado para conectar CUIT: si te interesa sobre todo por esto, escribinos antes de suscribirte."
         if INVOICES_OPEN else
         "Muy pronto. Estamos terminando de habilitarlo: la factura va a salir armada con las horas del mes, con CAE. Hoy mide las horas y calcula tu tarifa."),
        ("¿Qué registra la app? ¿Es privado?",
         "Solo el nombre de la app en uso, el título de la ventana, la dirección del sitio en tu navegador y por cuánto tiempo. Nunca registra "
         "teclas, capturas de pantalla ni el contenido de las páginas, y saltea las ventanas privadas del navegador. Sin cuenta, nada sale de tu "
         "computadora. Con el plan Freelancer tus registros se sincronizan con nuestros servidores para que los veas en la web; si preferís, "
         "podés usar un servidor tuyo."),
        ("¿Cómo funciona con Claude y ChatGPT?",
         "La app habla MCP, el protocolo que usan los asistentes de IA para conectarse a herramientas. Tocás Conectar y Claude Desktop puede "
         "responder preguntas como \"¿cuánto gané por hora con este cliente?\" con tus números reales. Con el plan Freelancer también se conectan "
         "ChatGPT y Claude en la web. Los asistentes solo reciben totales, nunca títulos de ventanas."),
        ("¿En qué sistemas funciona?",
         "La app que registra las horas funciona en Windows 10 y 11. El panel web se abre desde cualquier computadora o celular. macOS y Linux todavía no están soportados."),
        ("¿Tu Hora Vale es lo mismo que %s?" % OLD_NAME,
         "Sí. Es la misma app, que hasta noviembre de 2026 se llamaba %s. El código sigue en GitHub con ese nombre y licencia MIT, "
         "y si la tenías instalada, la versión nueva la reemplaza y conserva tus datos." % OLD_NAME),
    ]
    PAGES = {"es": page}
    blog.only("es", URL)
    blog.TEXT["es"].update(
        lead="Guías para freelancers sobre cuánto cobrar, qué cliente te conviene y cómo medir las horas de cada cliente sin cronómetro.",
        cta_title="Mirá cuánto te deja cada cliente",
        cta_text="Tu Hora Vale es un control de horas automático, gratis y open source para Windows. Sin cuenta, tus datos quedan en tu computadora.",
        cta="Descargar Tu Hora Vale gratis",
    )
    blog.NAV = [("Cómo funciona", "como-funciona/"), ("Calculadora", "calculadora-tarifa-freelance/")]
    blog.LEGAL = [("Cómo funciona", "como-funciona/"), ("Calculadora de tarifa", "calculadora-tarifa-freelance/"),
                  ("Descargar", "descargar/"), ("Privacidad", "privacidad/"), ("Términos", "terminos/")]
    blog.TOPICS = [
        ("cobrar", "Cuánto cobrar", "Cómo poner tu tarifa, presupuestar, subir el precio y saber qué cliente te deja más."),
        ("horas", "Horas por cliente", "Cómo medir las horas de cada cliente, con planilla, con cronómetro o en automático, y qué hacer con el dato."),
        ("foco", "Foco y herramientas", "Interrupciones, sitios que distraen y programas para ver a dónde se va el día."),
    ]
    blog.TRIAL = (CLOUD_URL + "/signup", "probar el panel web %d días gratis" % TRIAL_DAYS)
    blog.CTA_TRIAL = ' <a class="btn ghost" href="%s/signup">Probar %d días gratis</a>' % (CLOUD_URL, TRIAL_DAYS)
    WAITLIST["teams"] = REPO + ("/issues/new?title=Lista+de+espera%3A+Tu+Hora+Vale+para+equipos"
                                "&body=Quiero+saber+cuando+abre+Tu+Hora+Vale+para+equipos.%0A%0ACu%C3%A1ntas+personas+somos%3A+")
    REPLACE = [
        ('alt="zman" width="28" height="28">zman</a>', 'alt="Tu Hora Vale" width="28" height="28">Tu Hora Vale</a>'),
        ('<meta property="og:site_name" content="zman">', '<meta property="og:site_name" content="Tu Hora Vale">'),
        ('"name": "zman"', '"name": "Tu Hora Vale"'),
        ('title="zman" href=', 'title="Tu Hora Vale" href='),
        ("<span>zman · ", "<span>Tu Hora Vale · "),
        ("Blog de zman · registro de tiempo, foco e IA", "Blog de Tu Hora Vale · horas, clientes y cuánto cobrar"),
        ("levantás tu propio servidor zman chico e iniciás sesión en él desde el asistente",
         "usás el plan Freelancer, o levantás tu propio servidor, e iniciás sesión desde el asistente"),
    ]
    # The app is called Tu Hora Vale; zman is only the name of its source
    # code. What stays: addresses, and the commands of the terminal tool.
    RENAME = re.compile(r"(?<![\w/.@+%-])zman(?![\w/+-])(?!\.\w)(?! (?:today|week|export|status|daemon)\b)")
used = {old: 0 for old, _ in REPLACE}
# Whether this is the site of the app and not the one of its source code.
other_site = BRAND != "zman"


def one_language(text, lang):
    """Keeps the spans of `lang` (unwrapped) and drops the other language's."""
    for other in ALL_LANGS:
        if other != lang:
            text = re.sub(r'<span lang="%s">.*?</span>' % other, "", text, flags=re.S)
    return re.sub(r'<span lang="%s">(.*?)</span>' % lang, r"\1", text, flags=re.S)


def head(lang):
    page = PAGES[lang]
    esc = lambda value: html.escape(value, quote=True)
    url = URL + page["path"]
    image = "%sog-%s.png" % (URL, lang)
    organization = {"@id": URL + "#organization"}
    offers = [{"@type": "Offer", "name": "App", "price": "0", "priceCurrency": "ARS", "availability": "https://schema.org/InStock", "url": INSTALLER}]
    if CLOUD_URL:
        offers.append({"@type": "Offer", "name": "Freelancer", "price": PRICE_ARS.replace(".", ""), "priceCurrency": "ARS",
                       "availability": "https://schema.org/InStock", "url": CLOUD_URL + "/signup"})
    structured = [
        {
            "@context": "https://schema.org",
            "@graph": [
                {"@type": "Organization", "@id": organization["@id"], "name": BRAND, "alternateName": OLD_NAME, "url": URL,
                 "logo": {"@type": "ImageObject", "url": URL + "icon.png", "width": 512, "height": 512},
                 "parentOrganization": MAKER, "sameAs": [REPO]},
                {"@type": "WebSite", "@id": URL + "#website", "name": BRAND, "url": URL, "inLanguage": lang, "publisher": organization},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "@id": URL + "#software",
            "name": BRAND,
            "alternateName": OLD_NAME,
            "description": page["description"],
            "url": url,
            "image": image,
            "applicationCategory": "BusinessApplication",
            "operatingSystem": "Windows 10, Windows 11",
            "softwareVersion": VERSION,
            "downloadUrl": INSTALLER,
            "installUrl": URL + "descargar/",
            "license": "https://opensource.org/licenses/MIT",
            "isAccessibleForFree": True,
            "inLanguage": lang,
            "offers": offers,
            "codeRepository": REPO,
            "author": organization,
            "publisher": organization,
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "inLanguage": lang,
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in page["faq"]
            ],
        },
    ]
    lines = [
        "<title>%s</title>" % esc(page["title"]),
        '<meta name="description" content="%s">' % esc(page["description"]),
        '<link rel="canonical" href="%s">' % HOME_CANONICAL.get(lang, url),
    ]
    if GOOGLE_VERIFICATION:
        lines.append('<meta name="google-site-verification" content="%s">' % esc(GOOGLE_VERIFICATION))
    lines += ['<link rel="alternate" hreflang="%s" href="%s">' % (code, URL + other["path"]) for code, other in PAGES.items()]
    lines += [
        '<link rel="alternate" hreflang="x-default" href="%s">' % URL,
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="zman">',
        '<meta property="og:url" content="%s">' % url,
        '<meta property="og:title" content="%s">' % esc(page["card_title"]),
        '<meta property="og:description" content="%s">' % esc(page["description"]),
        '<meta property="og:image" content="%s">' % image,
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="%s">' % esc(page["card_title"]),
        '<meta property="og:locale" content="%s">' % page["locale"],
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:title" content="%s">' % esc(page["card_title"]),
        '<meta name="twitter:description" content="%s">' % esc(page["description"]),
        '<meta name="twitter:image" content="%s">' % image,
        '<meta name="theme-color" content="#14161c">',
    ]
    lines += ['<script type="application/ld+json">%s</script>' % json.dumps(item, ensure_ascii=False) for item in structured]
    return "\n".join("  " + line for line in lines)


def faq(lang):
    page = PAGES[lang]
    items = "\n".join(
        "        <details><summary>%s</summary><p>%s</p></details>" % (html.escape(q), html.escape(a)) for q, a in page["faq"]
    )
    return '    <section id="faq" class="faq">\n      <h2>%s</h2>\n      <div class="faq-list">\n%s\n      </div>\n    </section>' % (
        html.escape(page["faq_title"]), items)


def write(path, text):
    if MOVED_TO and path.endswith("index.html"):
        # Each page names its Spanish version, which is the one the new site has.
        spanish = re.search(r'hreflang="es" href="([^"]+)"', text).group(1)
        text = MOVED.format(target=MOVED_TO + spanish.split(URL + "es/", 1)[1])
    elif path.endswith((".html", ".xml")):
        for old, new in REPLACE:
            used[old] += text.count(old)
            text = text.replace(old, new)
        for pattern in DROP:
            text = re.sub(pattern, "\n", text, flags=re.S)
        if RENAME:
            text = RENAME.sub(BRAND, text)
        text = text.replace(OLD_NAME, "zman")
        if len(PAGES) == 1:
            # One language: nothing to switch to.
            text = re.sub(r'<span class="lang-toggle".*?</span>', "", text, flags=re.S)
            text = re.sub(r"\n  <script>\s*// Each language has its own page.*?</script>", "", text, flags=re.S)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if OUT.endswith("tuhoravale"):
    shutil.rmtree(OUT, ignore_errors=True)
posts, blog_paths = blog.build(SRC, OUT, URL, write)


def latest(lang, root):
    page = PAGES[lang]
    more = '<a class="btn ghost" href="%s%sblog/">%s</a>' % (root, page["path"], page["posts_more"])
    if other_site:
        more += ' <a class="btn ghost" href="%scalculadora-tarifa-freelance/">Calculadora de tarifa por hora</a>' % root
    return ('    <section class="from-blog">\n      <h2>%s</h2>\n      <div class="post-list three">\n%s\n      </div>\n'
            '      <div class="cta center">%s</div>\n    </section>') % (page["posts_title"], blog.cards(posts, lang, root, 3), more)


# What installs the app from PowerShell: it runs the script written below.
# `powershell -c` so that it also works pasted in the old command prompt.
INSTALL_COMMAND = 'powershell -c "irm %sinstall.ps1 | iex"' % URL

def picture_size(path):
    """Width and height of a WebP, as its header says them."""
    data = open(path, "rb").read(30)
    if data[12:16] == b"VP8X":
        return tuple(int.from_bytes(data[at:at + 3], "little") + 1 for at in (24, 27))
    assert data[12:16] == b"VP8 ", "%s: unknown kind of WebP" % path
    return tuple(int.from_bytes(data[at:at + 2], "little") & 0x3FFF for at in (26, 28))


# The pictures of the app, taken by site_shots.js.
IMG = os.path.join(SRC, "img")
PICTURES = {name[:-5]: picture_size(os.path.join(IMG, name)) for name in sorted(os.listdir(IMG)) if name.endswith(".webp")}

template = io.open(os.path.join(SRC, "index.html"), encoding="utf-8").read()
for lang, page in PAGES.items():
    root = "../" * page["path"].count("/")
    text = one_language(template, lang)
    values = {
        "lang": lang,
        "root": root,
        "head": head(lang),
        "faq": faq(lang),
        "posts": latest(lang, root),
        "price": CLOUD[lang]["price"],
        "cloud_link": html.escape(CLOUD_URL.rstrip("/") + "/signup" if CLOUD_URL else WAITLIST["cloud"], quote=True),
        "cloud_label": CLOUD[lang]["open" if CLOUD_URL else "closed"],
        "cloud_note": CLOUD[lang]["open_note" if CLOUD_URL else "closed_note"],
        "invoices_short": INVOICES["short"],
        "invoices_tag": INVOICES["tag"],
        "invoices_text": INVOICES["text"],
        "invoices_plan": INVOICES["plan"],
        "installer": INSTALLER,
        "install_command": html.escape(INSTALL_COMMAND),
        "send_mail": html.escape(pages.send_links(URL)[0], quote=True),
        "send_whatsapp": html.escape(pages.send_links(URL)[1], quote=True),
        "blog": root + page["path"] + "blog/",
        "en": root or "./",
        "es": root + PAGES["es"]["path"],
    }
    for name, (width, height) in PICTURES.items():
        values.update({name + "_width": str(width), name + "_height": str(height)})
    for key, value in values.items():
        text = text.replace("{{%s}}" % key, value)
    if not INVOICES_OPEN:
        text = re.sub(r'\n *<a class="more" href="[^"]*factura-arca-desde-tus-horas/">.*?</a>', "", text)
    assert "{{" not in text and 'lang="en">' not in text.split("</head>")[1].replace('hreflang="en">', ""), lang
    write(os.path.join(OUT, page["path"], "index.html"), text)

# Files only the site of the app carries: what its own pages use.
OWN_FILES = {"og-tuhoravale.png", "copy.js", "calc.js", "planilla-horas-por-cliente.xlsx"}
skip = {"index.html", "install.ps1"} | ({"CNAME", "og-en.png", "og-es.png"} if other_site else OWN_FILES)
for name in os.listdir(SRC):
    if name not in skip and os.path.isfile(os.path.join(SRC, name)):
        shutil.copyfile(os.path.join(SRC, name), os.path.join(OUT, "og-es.png" if name == "og-tuhoravale.png" else name))
if other_site:
    # The live demo of the dashboard, built by demo_site.py into docs/demo.
    shutil.copytree(os.path.join(ROOT, "docs", "demo"), os.path.join(OUT, "demo"), dirs_exist_ok=True)
    shutil.copytree(IMG, os.path.join(OUT, "img"), dirs_exist_ok=True)
    # The typeface of the app.
    for name in ("jakarta.woff2", "jakarta-LICENSE.txt"):
        shutil.copyfile(os.path.join(ROOT, "crates", "desktop", "ui", name), os.path.join(OUT, name))

extra = []
if other_site:
    # The pages around the landing: what the app is, the rate calculator,
    # how to install, privacy and terms.
    own_posts = sorted((p["es"] for p in posts.values() if "es" in p), key=lambda p: (int(p.get("weight", 0)), p["date"]), reverse=True)
    calculator = pages.calculator(GUIDES_UPDATED)
    feature_pages = [(path, title, description, pages.article(title, features.UPDATED, body))
                     for path, title, description, body in features.every(PICTURES, INVOICES_OPEN)]
    # What search engines are told a page is, besides where it sits.
    more = {calculator[0]: [{
        "@context": "https://schema.org", "@type": "WebApplication", "name": calculator[1], "description": calculator[2],
        "url": URL + calculator[0], "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "inLanguage": "es",
        "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "ARS"},
        "publisher": {"@id": URL + "#organization"},
    }]}
    for path, title, description, body in (
            pages.how_it_works(REPO, CLOUD_URL, PRICE_ARS, TRIAL_DAYS, GUIDES_UPDATED),
            calculator,
            pages.download(URL, REPO, INSTALLER, VERSION, INSTALL_COMMAND, CLOUD_URL, TRIAL_DAYS, UPDATED),
            pages.privacy(REPO, CLOUD_URL, LEGAL_UPDATED),
            pages.terms(REPO, CLOUD_URL, PRICE_ARS, TRIAL_DAYS, LEGAL_UPDATED),
            *feature_pages):
        crumbs = blog.breadcrumbs(URL, "es", [(title.split(" · ")[0], path)])
        write(os.path.join(OUT, path, "index.html"),
              blog.render("es", path, URL, title, description, body, {"es": path}, structured=[crumbs] + more.get(path, [])))
        extra.append(path)
    write(os.path.join(OUT, INDEXNOW_KEY + ".txt"), INDEXNOW_KEY)
    path, title, description, body = pages.not_found()
    missing = blog.render("es", path, URL, title, description, body, {"es": path})
    # Shown at any address, so nothing in it can be relative to its own.
    missing = re.sub(r'(href|src)="(?!https?:|/|#|mailto:)(\./)?', r'\1="/', missing)
    missing = re.sub(r'\s*<link rel="(?:canonical|alternate)"[^>]*>', "", missing).replace("</title>", '</title>\n  <meta name="robots" content="noindex">', 1)
    write(os.path.join(OUT, path), missing)
    write(os.path.join(OUT, "llms.txt"), pages.llms(URL, REPO, INSTALLER, INSTALL_COMMAND, CLOUD_URL, TRIAL_DAYS, PAGES["es"]["description"], own_posts))
    # The script the install command runs, with the version it installs.
    script = io.open(os.path.join(SRC, "install.ps1"), encoding="utf-8").read()
    for key, value in {"command": INSTALL_COMMAND, "version": VERSION, "installer": INSTALLER, "sha256": INSTALLER_SHA256, "repo": REPO, "site": URL}.items():
        script = script.replace("{{%s}}" % key, value)
    assert "{{" not in script
    write(os.path.join(OUT, "install.ps1"), script)

# The last day each page changed: a post says its own, the rest follow the landing.
changed = {post["path"]: post.get("updated", post["date"]) for versions in posts.values() for post in versions.values()}
newest = max(changed.values()) if changed else UPDATED
changed.update({"privacidad/": LEGAL_UPDATED, "terminos/": LEGAL_UPDATED,
                "como-funciona/": GUIDES_UPDATED, "calculadora-tarifa-freelance/": GUIDES_UPDATED})
many = len(PAGES) > 1


def entry(path, others):
    index = path.rstrip("/").endswith("blog")
    alternates = "".join('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>\n' % (code, URL + other) for code, other in others.items()) if many else ""
    return "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n%s  </url>\n" % (
        URL + path, changed.get(path, newest if index else UPDATED), alternates)


write(os.path.join(OUT, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n'
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"%s>\n' % (' xmlns:xhtml="http://www.w3.org/1999/xhtml"' if many else "")
      + "".join(entry(page["path"], {code: other["path"] for code, other in PAGES.items()}) for page in PAGES.values())
      + "".join(entry(path, {}) for path in extra)
      + "".join(entry(path, others) for path, others in blog_paths)
      + "</urlset>\n")
# Only read by crawlers when the site sits at the root of its domain.
write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % URL)
if MOVED_TO:
    # A site that moved has no pages of its own to list.
    os.remove(os.path.join(OUT, "sitemap.xml"))
    write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\n")
write(os.path.join(OUT, ".nojekyll"), "")
unused = [old for old, count in used.items() if not count]
assert not unused, "text to replace was not found: %r" % unused
print("site built:", ", ".join(URL + page["path"] for page in PAGES.values()))
