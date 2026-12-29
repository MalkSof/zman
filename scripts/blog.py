"""The blog of the website. Used by build_site.py.

Posts live in site/blog as `<name>.<lang>.html`: a few `key: value` lines
(title, description, slug, date and, optionally, home: the address of the
site of ours a post belongs to, topic: the group it is listed under, see
TOPICS, and weight: a number that puts it before lighter posts), a line
with `---`, and the article as HTML. The two languages of a post share
`<name>`, which is how each page links to its translation.
"""
import html, io, json, os, re

REPO = "https://github.com/MalkSof/zman"
TEXT = {
    "en": {"prefix": "", "blog": "Blog", "lead": "Numbers, guides and comparisons about time, focus and working with AI.",
           "title": "zman blog · time tracking, focus and AI", "read": "Read", "home": "Home",
           "cta_title": "See where your own time goes", "cta_text": "zman is a free, open source automatic time tracker for Windows. Your data stays on your computer.",
           "cta": "Download zman free", "get": "Download", "by": "By the MalkaDigital team", "updated": "updated", "more": "Keep reading", "try": "You can also %s.", "maker": "Made by MalkaDigital · custom websites and software", "back": "All articles", "footer": "free and open source time tracker",
           "minutes": "%d min read",
           "date": lambda d: "%s %d, %s" % (["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][int(d[5:7]) - 1], int(d[8:10]), d[:4])},
    "es": {"prefix": "es/", "blog": "Blog", "lead": "Datos, guías y comparativas sobre tiempo, foco y trabajo con IA.",
           "title": "Blog de zman · registro de tiempo, foco e IA", "read": "Leer", "home": "Inicio",
           "cta_title": "Mirá a dónde se va tu propio tiempo", "cta_text": "zman es un time tracker automático, gratis y open source para Windows. Tus datos quedan en tu computadora.",
           "cta": "Descargar zman gratis", "get": "Descargar", "by": "Por el equipo de MalkaDigital", "updated": "actualizado el", "more": "Seguí leyendo", "try": "También podés %s.", "maker": "Hecho por MalkaDigital · sitios y software a medida", "back": "Todos los artículos", "footer": "time tracker gratis y open source",
           "minutes": "%d min de lectura",
           "date": lambda d: "%d de %s de %s" % (int(d[8:10]), ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"][int(d[5:7]) - 1], d[:4])},
}

PAGE = """<!doctype html>
<html lang="{lang}" data-lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical}">
{alternates}
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="zman">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{site}og-{lang}.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{title}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{site}og-{lang}.png">
  <meta name="theme-color" content="#14161c">
{structured}
  <link rel="alternate" type="application/rss+xml" title="zman" href="{site}{prefix}blog/feed.xml">
  <link rel="icon" href="{root}favicon.ico" sizes="48x48">
  <link rel="icon" type="image/png" sizes="512x512" href="{root}icon.png">
  <link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
  <link rel="stylesheet" href="{root}site.css">
</head>
<body>
  <header class="nav">
    <a class="brand" href="{home}"><img src="{root}icon-64.png" alt="zman" width="28" height="28">zman</a>
    <nav>
      <a href="{home}">{home_label}</a>
      <a href="{blog}">Blog</a>
{nav}    </nav>
    <div class="nav-right">
      <span class="lang-toggle">{toggle}</span>
      <a class="btn small" href="{home}#download">{get}</a>
    </div>
  </header>
  <main>
{body}
    <section class="post-cta">
      <h2>{cta_title}</h2>
      <p>{cta_text}</p>
      <a class="btn" href="{home}#download">{cta}</a>{cta_trial}
    </section>
  </main>
  <footer>
    <span>zman · {footer} · MIT</span>
    <a href="https://malkadigital.com/">{maker}</a>
{legal}    <a href="%s">github.com/MalkSof/zman</a>
  </footer>
</body>
</html>
""" % REPO


# Set by `only`: the address of the site being built, when it carries just
# the posts that belong to it.
OWN = None
# Links for the footer of every page, as (label, path from the root of the site).
LEGAL = []
# Where a post invites to try the paid plan, as (address, what the link says).
TRIAL = None
# A second button for the invitation that closes every page, as HTML.
CTA_TRIAL = ""
# More links for the top of every page, as (label, path from the root of the site).
NAV = []
# The groups the index lists the posts under, as (key, title, what it is about).
# Without them the index is one list.
TOPICS = []
MAKER = {"@type": "Organization", "name": "MalkaDigital", "url": "https://malkadigital.com/"}


def only(lang, site):
    """Makes this a single-language blog at the root of `site`, holding only
    the posts whose header says `home: <site>`."""
    global OWN
    OWN = site
    for code in list(TEXT):
        if code != lang:
            del TEXT[code]
    TEXT[lang]["prefix"] = ""


def load(src):
    """All posts as {name: {lang: post}}."""
    posts = {}
    folder = os.path.join(src, "blog")
    for file in sorted(os.listdir(folder)):
        name, lang, _ = file.rsplit(".", 2)
        if lang not in TEXT:
            continue
        header, body = io.open(os.path.join(folder, file), encoding="utf-8").read().split("\n---\n", 1)
        post = dict(line.split(": ", 1) for line in header.strip().splitlines())
        post.update(body=body.strip(), lang=lang, name=name, path="%sblog/%s/" % (TEXT[lang]["prefix"], post["slug"]))
        post["words"] = len(re.sub(r"<[^>]+>", " ", post["body"]).split())
        if OWN and post.get("home") != OWN:
            continue
        posts.setdefault(name, {})[lang] = post
    # A site in several languages carries the posts written in all of them.
    return {name: versions for name, versions in posts.items() if len(versions) == len(TEXT)}


def render(lang, path, site, title, description, body, others, og_type="website", structured=None, canonical=None):
    """One page of the blog. `others` maps each language to the path of this page in it.
    `canonical` is the address search engines should keep, when it is not this page's own."""
    t = TEXT[lang]
    root = "../" * path.count("/")
    esc = lambda value: html.escape(value, quote=True)
    alternates = ['  <link rel="alternate" hreflang="%s" href="%s%s">' % (code, site, other) for code, other in others.items()]
    alternates.append('  <link rel="alternate" hreflang="x-default" href="%s%s">' % (site, others.get("en", others[lang])))
    toggle = "".join(
        '<a data-code="%s" hreflang="%s" href="%s%s">%s</a>' % (code, code, root, other, code.upper()) for code, other in others.items()
    )
    return PAGE.format(
        lang=lang, title=esc(title), description=esc(description), url=site + path, canonical=canonical or site + path, site=site, root=root,
        prefix=t["prefix"], alternates="\n".join(alternates), og_type=og_type,
        structured="\n".join('  <script type="application/ld+json">%s</script>' % json.dumps(item, ensure_ascii=False)
                             for item in (structured if isinstance(structured, list) else [structured] if structured else [])),
        get=t["get"], nav="".join('      <a href="%s%s">%s</a>\n' % (root, to, label) for label, to in NAV), legal="".join('    <a href="%s%s">%s</a>\n' % (root, to, label) for label, to in LEGAL),
        home=root + t["prefix"] if root + t["prefix"] else "./", home_label=t["home"], blog=root + t["prefix"] + "blog/",
        toggle=toggle, body=body, cta_title=t["cta_title"], cta_text=t["cta_text"], cta=t["cta"], cta_trial=CTA_TRIAL, footer=t["footer"], maker=t["maker"],
    )


def cards(posts, lang, root, limit=None, heading="h3", skip=None, near=None, topic=None):
    """Links to the posts of one language: the heaviest first, then the newest.
    With `near`, the posts of that topic come before the rest; with `topic`,
    only the posts of that topic are listed ("" for those that have none)."""
    known = {key for key, _, _ in TOPICS}
    listed = [p[lang] for p in posts.values() if lang in p and p[lang]["name"] != skip]
    if topic is not None:
        listed = [p for p in listed if (p.get("topic") if p.get("topic") in known else "") == topic]
    listed.sort(key=lambda p: p["name"])
    listed.sort(key=lambda p: (bool(near) and p.get("topic") == near, int(p.get("weight", 0)), p["date"]), reverse=True)
    listed = listed[:limit]
    return "\n".join(
        '        <a class="post-card" href="%s%s"><time datetime="%s">%s</time><%s>%s</%s><p>%s</p></a>'
        % (root, p["path"], p["date"], TEXT[lang]["date"](p["date"]), heading, html.escape(p["title"]), heading, html.escape(p["description"]))
        for p in listed
    )


def breadcrumbs(site, lang, trail):
    """The path from the home page to a page, for search engines. `trail` is (name, path) after the home."""
    steps = [(TEXT[lang]["home"], TEXT[lang]["prefix"])] + trail
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n, "name": name, "item": site + path} for n, (name, path) in enumerate(steps, 1)]}


def build(src, out, site, write):
    """Writes every blog page and feed. Returns the posts and the paths written, for the sitemap."""
    posts = load(src)
    paths = []
    for lang, t in TEXT.items():
        index = t["prefix"] + "blog/"
        up = "../" * index.count("/")
        groups = [(title, lead, cards(posts, lang, up, topic=key)) for key, title, lead in TOPICS + [("", "", "")]] if TOPICS else []
        if groups:
            listing = "\n".join('      <h2 class="post-topic">%s</h2>\n      <p class="section-lead">%s</p>\n      <div class="post-list">\n%s\n      </div>' % (title, lead, found)
                                if title else '      <div class="post-list">\n%s\n      </div>' % found for title, lead, found in groups if found)
        else:
            listing = '      <div class="post-list">\n%s\n      </div>' % cards(posts, lang, up, heading="h2")
        body = '    <section class="post-index">\n      <h1>%s</h1>\n      <p class="section-lead">%s</p>\n%s\n    </section>' % (t["blog"], t["lead"], listing)
        others = {code: other["prefix"] + "blog/" for code, other in TEXT.items()}
        write(os.path.join(out, index, "index.html"),
              render(lang, index, site, t["title"], t["lead"], body, others, structured=breadcrumbs(site, lang, [(t["blog"], index)])))
        paths.append((index, others))

        items = []
        for versions in posts.values():
            if lang not in versions:
                continue
            post = versions[lang]
            others = {code: version["path"] for code, version in versions.items()}
            home = "../" * post["path"].count("/") + t["prefix"]
            article = post["body"].replace("{{home}}", home or "./")
            updated = post.get("updated", post["date"])
            meta = '<time datetime="%s">%s</time> · %s · %s' % (post["date"], t["date"](post["date"]), t["by"], t["minutes"] % max(1, round(post["words"] / 200)))
            if updated != post["date"]:
                meta += ' · %s <time datetime="%s">%s</time>' % (t["updated"], updated, t["date"](updated))
            more = cards(posts, lang, "../" * post["path"].count("/"), 3, skip=post["name"], near=post.get("topic"))
            if TRIAL:
                article += '\n      <p class="post-note">%s</p>' % (t["try"] % ('<a href="%s">%s</a>' % TRIAL))
            if more:
                article += '\n      <h2>%s</h2>\n      <div class="post-list">\n%s\n      </div>' % (t["more"], more)
            body = '    <article class="post">\n      <a class="post-back" href="../">← %s</a>\n      <h1>%s</h1>\n      <p class="post-meta">%s</p>\n%s\n    </article>' % (
                t["back"], html.escape(post["title"]), meta, article)
            structured = [{
                "@context": "https://schema.org", "@type": "BlogPosting", "headline": post["title"],
                "description": post["description"], "datePublished": post["date"], "dateModified": updated,
                "inLanguage": lang, "wordCount": post["words"], "mainEntityOfPage": {"@type": "WebPage", "@id": site + post["path"]}, "image": "%sog-%s.png" % (site, lang),
                "author": MAKER,
                "publisher": {"@type": "Organization", "name": "zman", "url": site, "logo": {"@type": "ImageObject", "url": site + "icon.png"}},
            }, breadcrumbs(site, lang, [(t["blog"], t["prefix"] + "blog/"), (post["title"], post["path"])])]
            # A post whose home is another site of ours is shown here too, but
            # search engines are pointed at its home.
            home_site = post.get("home")
            canonical = "%sblog/%s/" % (home_site, post["slug"]) if home_site and home_site != site else None
            write(os.path.join(out, post["path"], "index.html"),
                  render(lang, post["path"], site, post["title"], post["description"], body, others, "article", structured, canonical))
            paths.append((post["path"], others))
            items.append((post["date"], "    <item><title>%s</title><link>%s</link><guid>%s</guid><description>%s</description><pubDate>%s</pubDate></item>" % (
                html.escape(post["title"]), site + post["path"], site + post["path"], html.escape(post["description"]), post["date"])))
        feed = '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n  <channel>\n    <title>%s</title>\n    <link>%s</link>\n    <description>%s</description>\n    <language>%s</language>\n%s\n  </channel>\n</rss>\n' % (
            html.escape(t["title"]), site + index, html.escape(t["lead"]), lang, "\n".join(item for _, item in sorted(items, reverse=True)))
        write(os.path.join(out, index, "feed.xml"), feed)
    return posts, paths
