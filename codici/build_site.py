#!/usr/bin/env python3
"""Genera le pagine HTML del sito Collegium Caronensis.

Uso, dalla cartella del sito:   python3 codici/build_site.py
Rigenera tutte le pagine .html nella cartella del sito (index.html, associazione.html, ...).
Gli elenchi dei documenti si aggiornano da soli: basta mettere il PDF nel posto indicato in DOCS / LIBRI
(cartella documenti/) e rilanciare lo script. Un documento il cui file non esiste viene semplicemente saltato.
La galleria si aggiorna in base ai file in foto/ (le versioni piccole terminano con -mini.jpg).
"""
import html
import os
from urllib.parse import quote

CODICI = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(CODICI)
os.chdir(ROOT)

SITE = "Collegium Caronensis"
TAGLINE = "Associazione della Svizzera Italiana per la Santa Messa cattolica latino-gregoriana"
ADDRESS = ("Chiesa di Santa Marta", "Via Santa Marta, 6914 Carona", "Lugano, Canton Ticino – Svizzera")
EMAILS = ["info@collegiumcaronensis.org", "messacarona@gmail.com"]
SOCIAL = [
    ("Telegram", "https://t.me/collegium_caronensis", "M9.8 15.6l-.4 4.2c.6 0 .9-.3 1.2-.6l2.9-2.7 6 4.4c1.1.6 1.9.3 2.2-1l3.9-18.3c.4-1.6-.6-2.3-1.7-1.9L1.3 9.6c-1.6.6-1.6 1.5-.3 1.9l5.9 1.8L20.6 5c.6-.4 1.2-.2.7.2z"),
    ("Instagram", "https://www.instagram.com/collegium_caronensis/", "M12 7a5 5 0 100 10 5 5 0 000-10zm0 8.2a3.2 3.2 0 110-6.4 3.2 3.2 0 010 6.4zM17.3 5.5a1.2 1.2 0 100 2.4 1.2 1.2 0 000-2.4zM7.5 2h9A5.5 5.5 0 0122 7.5v9a5.5 5.5 0 01-5.5 5.5h-9A5.5 5.5 0 012 16.5v-9A5.5 5.5 0 017.5 2zm0 1.8A3.7 3.7 0 003.8 7.5v9a3.7 3.7 0 003.7 3.7h9a3.7 3.7 0 003.7-3.7v-9a3.7 3.7 0 00-3.7-3.7z"),
    ("Facebook", "https://www.facebook.com/collegiumcaronensis/", "M13.5 22v-8.2h2.8l.4-3.2h-3.2V8.6c0-.9.3-1.5 1.6-1.5h1.7V4.2c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.2v2.3H7.4v3.2h2.8V22z"),
    ("TikTok", "https://www.tiktok.com/@collegiumcaronensis", "M16.6 2h-3.2v13.3a2.9 2.9 0 11-2.9-2.9c.3 0 .6 0 .8.1V9.2a6.2 6.2 0 106.3 6.2V8.7a7.6 7.6 0 004.4 1.4V6.9a4.5 4.5 0 01-4.4-4.9z"),
    ("LinkedIn", "https://www.linkedin.com/company/collegium-caronensis/", "M4.98 3.5a2.5 2.5 0 11-.02 5 2.5 2.5 0 01.02-5zM3 9.8h4V21H3zM9.5 9.8h3.8v1.6c.6-1 1.9-1.9 3.9-1.9 4 0 4.8 2.6 4.8 6V21h-4v-4.9c0-1.2 0-2.7-1.7-2.7s-1.9 1.3-1.9 2.6V21h-4z"),
]
MAILTO_ALL = "mailto:" + ",".join(EMAILS)
LINKTREE = "https://linktr.ee/collegiumcaronensis"
PAYPAL = "https://www.paypal.com/qrcodes/managed/f8662b40-afc5-4894-bc83-cdfc5653720a?utm_source=old_merchant_lp"
MAP_EMBED = "https://www.openstreetmap.org/export/embed.html?bbox=8.9255%2C45.9535%2C8.9405%2C45.9585&layer=mapnik&marker=45.956124%2C8.932965"
MAP_LINK = "https://www.google.com/maps/search/?api=1&query=45.956124,8.932965"


def e(s):
    return html.escape(s, quote=True)


def u(path):
    return quote(path, safe="/")


def size_of(path):
    n = os.path.getsize(path)
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f} MB".replace(".", ",")
    return f"{max(1, round(n / 1000))} kB"


# ---------------------------------------------------------------- menu
MENU = [
    ("Home", "index.html", []),
    ("Associazione", "associazione.html", []),
    ("Strumenti", "strumenti.html", [
        ("Sussidi liturgici", "sussidi-liturgici.html"),
        ("Letture consigliate", "letture-consigliate.html"),
    ]),
    ("Calendario celebrazioni", "calendario-celebrazioni.html", []),
    ("Galleria", "galleria.html", []),
    ("Donazioni", "donazioni.html", []),
    ("Contatti", "contatti.html", []),
]


def nav(active):
    items = []
    for label, href, subs in MENU:
        cls = "nav-link" + (" active" if active == href or any(active == s[1] for s in subs) else "")
        if subs:
            drop = "".join(f'<a class="dropdown-link" href="{s[1]}">{e(s[0])}</a>' for s in subs)
            items.append(f'<div class="nav-item has-dropdown"><a class="{cls}" href="{href}">{e(label)}</a><div class="dropdown">{drop}</div></div>')
        else:
            items.append(f'<div class="nav-item"><a class="{cls}" href="{href}">{e(label)}</a></div>')
    side = []
    for label, href, subs in MENU:
        side.append(f'<a class="sidebar-link" href="{href}">{e(label)}</a>')
        for s in subs:
            side.append(f'<a class="sidebar-link sidebar-sub" href="{s[1]}">{e(s[0])}</a>')
    return (
        '<header class="top-header"><div class="nav-bar">'
        f'<a class="brand" href="index.html"><span class="badge"><img src="immagini/stemma.png" alt=""></span>{SITE}</a>'
        f'<nav class="nav-links" aria-label="Menu principale">{"".join(items)}</nav>'
        '<button class="menu-toggle" aria-label="Apri il menu" aria-expanded="false">☰</button>'
        '</div></header>'
        f'<div class="scrim"></div><aside class="sidebar" aria-label="Menu">{"".join(side)}</aside>'
    )


def social_links():
    out = []
    for name, url, path in SOCIAL:
        out.append(f'<a class="social" href="{url}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{path}"/></svg>{name}</a>')
    return "".join(out)


def footer():
    return (
        '<footer><div class="wrap">'
        f'<div><div class="brandline">{SITE}®</div><p>Via Santa Marta 6914 Carona</p><p>Lugano, Canton Ticino - Svizzera</p>'
        f'<p style="margin-top:10px"><a class="social" href="{MAILTO_ALL}">✉ Scrivici</a></p></div>'
        f'<div class="socials">{social_links()}</div>'
        f'<div class="footer-bottom">© <span data-year>2026</span> {SITE}. Associazione pubblica di fedeli «Santa Messa Cattolica in Rito Antico San Salvatore».</div>'
        '</div></footer>'
    )


def page(fname, title, body, active=None, hero=None, desc=""):
    """hero = dict(img=..., title=..., sub=..., home=bool, crumb=(label, href))"""
    h = hero or {}
    if h.get("home"):
        hero_html = (
            f'<div class="hero" style="background-image:url(\'{u(h["img"])}\');background-position:center 82%"><div class="wrap">'
            '<div class="seal"><img src="immagini/stemma.png" alt="Stemma di Collegium Caronensis"></div>'
            f'<div><h1>{e(h["title"])}</h1><p>{e(h["sub"])}</p></div></div></div>'
        )
    else:
        crumb = f'<a class="crumb" href="{h["crumb"][1]}">← {e(h["crumb"][0])}</a>' if h.get("crumb") else ""
        hero_html = (
            f'<div class="hero small" style="background-image:url(\'{u(h["img"])}\')"><div class="wrap">'
            f'<div>{crumb}<h1>{e(h["title"])}</h1></div></div></div>'
        )
    full_title = SITE if fname == "index.html" else f"{title} – {SITE}"
    return f"""<!doctype html>
<html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc or TAGLINE)}">
<link rel="icon" type="image/png" href="immagini/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="codici/style.css">
</head><body>
{nav(active or fname)}
{hero_html}
<main><div class="wrap">
{body}
</div></main>
{footer()}
<script src="codici/site.js"></script>
</body></html>
"""


def write(fname, html_text):
    with open(fname, "w", encoding="utf-8") as f:
        f.write(html_text)
    print("scritto", fname)


# ---------------------------------------------------------------- documenti
def doc_list(items):
    """items: (titolo, percorso file, nota opzionale). Salta i file mancanti."""
    lis = []
    for it in items:
        title, path = it[0], it[1]
        note = it[2] if len(it) > 2 else ""
        external = path.startswith("http")
        if not external and not os.path.exists(path):
            print("  (manca)", path)
            continue
        ext = os.path.splitext(path)[1][1:].upper()
        small = f"<small>{e(note)}</small>" if note else ""
        href = path if external else u(path)
        size = "338 MB" if external else size_of(path)
        lis.append(
            f'<li><a href="{href}" target="_blank" rel="noopener"><span class="ico">{ext}</span>'
            f'<span class="name">{e(title)}{small}</span><span class="size">{size}</span></a></li>'
        )
    return f'<ul class="doc-list">{"".join(lis)}</ul>' if lis else ""


def group(title, items, open_=False):
    lst = doc_list(items)
    if not lst:
        return ""
    return f'<details class="group"{" open" if open_ else ""}><summary>{e(title)}</summary>{lst}</details>'


D = "documenti/"
DOCS = {
    "laus": [
        ("Laus Deo – indice completo", D + "sussidi/laus-deo-indice.pdf"),
    ],
    "complementi": [
        ("Benedizione dell'acqua (Epifania)", D + "sussidi/benedizione-acqua-epifania.pdf"),
        ("Corpus Domini", D + "sussidi/corpus-domini.pdf"),
    ],
    "romano": [
        ("Ordo 2027 – Rito Romano", D + "sussidi/rito-romano/ordo-2027.pdf"),
        ("Ordo 2026 – Rito Romano", D + "sussidi/rito-romano/ordo-2026.pdf"),
        ("Ordinario – Rito Romano", D + "sussidi/rito-romano/ordinario-rito-romano.pdf"),
        ("Missale Romanum", D + "sussidi/rito-romano/missale-romanum.pdf"),
        ("Pontificale Romanum", D + "sussidi/rito-romano/pontificale-romanum.pdf"),
        ("Rituale Romanum", D + "sussidi/rito-romano/rituale-romanum.pdf"),
        ("Caeremoniale Episcoporum", D + "sussidi/rito-romano/caeremoniale-episcoporum.pdf"),
        ("Martyrologium Romanum", D + "sussidi/rito-romano/martyrologium-romanum.pdf"),
        ("Liber Usualis", D + "sussidi/rito-romano/liber-usualis.pdf"),
    ],
    "settimana-santa": [
        ("Settimana Santa – completo", D + "sussidi/settimana-santa/settimana-santa-completo.pdf"),
        ("Domenica delle Palme", D + "sussidi/settimana-santa/palme.pdf"),
        ("Feria II, III, IV", D + "sussidi/settimana-santa/feria-ii-iii-iv.pdf"),
        ("Giovedì Santo e Venerdì Santo", D + "sussidi/settimana-santa/giovedi-venerdi-santo.pdf"),
        ("Sabato Santo", D + "sussidi/settimana-santa/sabato-santo.pdf"),
    ],
    "domenicano": [
        ("Ordo 2027 – Rito Domenicano", D + "sussidi/rito-domenicano/ordo-2027.pdf"),
        ("Ordo 2026 – Rito Domenicano", D + "sussidi/rito-domenicano/ordo-2026.pdf"),
        ("Ordinario – Rito Domenicano", D + "sussidi/rito-domenicano/ordinario-rito-domenicano.pdf"),
        ("Missale Ordinis Praedicatorum (1939)", "https://github.com/CollegiumCaronensis/site/releases/download/documenti-grandi/messale-domenicano-1939.pdf", "File molto grande: il download può richiedere tempo"),
    ],
}

# (autore, titolo, nota, copertina, [(etichetta, url)])
LIBRI_CARTACEI = [
    ("Arciconfraternita del Gonfalone Maggiore di Santa Marta, Misia Bernasconi, Paola Capozzi",
     "La Chiesa di Santa Marta a Carona, Lugano", "Fontana Edizioni", "immagini/copertina-chiesa-santa-marta.jpg",
     [("Acquista il libro", "https://www.fontanaedizioni.ch/prodotto/la-chiesa-di-santa-marta-a-carona-lugano/"),
      ("Scrivi per ordinarlo", "mailto:restaurochiesasantamarta@gmail.com")],
     "Acquistabile online, direttamente in chiesa oppure scrivendo a restaurochiesasantamarta@gmail.com."),
    ("Archdale A. King", "Il rito domenicano. Storia e liturgia",
     "Traduzione di Padre Didier Baccianti, Edizioni Radio Spada", "immagini/copertina-rito-domenicano.jpg",
     [("Acquista il libro", "https://www.radiospada.org/2022/09/il-rito-domenicano-storia-e-liturgia-di-a-a-king-curatore-padre-didier-pietro-maria-baccianti-o-p/")],
     "Acquistabile online o direttamente in chiesa."),
    ("Padre Didier Pietro Maria Baccianti O.P.", "Confitemini Domino",
     "Celebrare e servire la Santa Messa in Rito Domenicano – Edizioni Radio Spada", "",
     [("Acquista il libro", "https://www.edizioniradiospada.com/component/virtuemart/ecommerce/magistero/confitemini-domino-celebrare-e-servire-la-santa-messa-in-rito-domenicano-detail.html?Itemid=0")],
     "Acquistabile online o direttamente in chiesa."),
]
LIBRI_EBOOK = [
    ("", "Biblia Sacra", "juxta Vulgatam Clementinam", "immagini/copertina-bibbia-vulgata.jpg", D + "letture/biblia-sacra-vulgata-clementina.pdf"),
    ("Giuseppe Ricciotti", "La Sacra Bibbia", "Ed. Salani", "immagini/copertina-bibbia-ricciotti.jpg", D + "letture/la-sacra-bibbia-ricciotti.pdf"),
    ("", "Catechismo del Concilio di Trento", "", "immagini/copertina-catechismo-tridentino.jpg", D + "letture/catechismo-del-concilio-di-trento.pdf"),
    ("San Pio X", "Catechismo maggiore", "", "immagini/copertina-catechismo-maggiore-pio-x.jpg", D + "letture/catechismo-maggiore-di-san-pio-x.pdf"),
    ("San Pio X", "Catechismo della dottrina cristiana", "", "immagini/copertina-catechismo-della-dottrina-cristiana-pio-x.jpg", D + "letture/catechismo-della-dottrina-cristiana-di-san-pio-x.pdf"),
    ("San Tommaso d'Aquino", "Summa Teologica", "Nuova edizione in lingua italiana a cura di P. Tito S. Centi e P. Angelo Z. Belloni, 2009", "immagini/copertina-somma-teologica.jpg", D + "letture/summa-teologica.pdf"),
    ("San Tommaso d'Aquino", "Summa Theologiae", "Edizione digitale in lingua latina a cura di Ricardo M. Rom, S. R. E. Presbyterus Bonis Auris, MCMXCVIII", "immagini/copertina-summa-theologiae.jpg", D + "letture/summa-theologiae.pdf"),
    ("", "Codex Iuris Canonici, 1917", "in lingua latina", "immagini/copertina-cic-1917.jpg", D + "letture/cic-1917-latino.pdf"),
    ("", "Codice di diritto canonico, 1917", "in lingua italiana", "immagini/copertina-cic-1917.jpg", D + "letture/cic-1917-italiano.pdf"),
    ("", "Codex Iuris Canonici, 1983", "in lingua latina e italiana", "immagini/copertina-cic-1983.jpg", D + "letture/cic-1983-latino-italiano.pdf"),
]


def book_card(author, title, meta, cover, actions, extra=""):
    cov = f'<div class="cover"><img src="{u(cover)}" alt="Copertina: {e(title)}" loading="lazy"></div>' if cover else '<div class="cover none" aria-hidden="true">✠</div>'
    a = f'<div class="author">{e(author)}</div>' if author else ""
    m = f'<div class="meta">{e(meta)}</div>' if meta else ""
    x = f'<div class="meta">{e(extra)}</div>' if extra else ""
    btns = "".join(f'<a class="btn{" ghost" if i else ""}" href="{u(href) if not href.startswith(("http", "mailto")) else href}" target="_blank" rel="noopener">{e(lbl)}</a> ' for i, (lbl, href) in enumerate(actions))
    return f'<article class="book">{cov}<div class="info">{a}<div class="title">{e(title)}</div>{m}{x}<div class="go">{btns}</div></div></article>'


# ---------------------------------------------------------------- pagine
def build_home():
    tile = lambda href, img, t, s: (f'<a class="tile" href="{href}"><img src="{img}" alt="" loading="lazy">'
                                    f'<div class="body"><b>{t}</b><span>{s}</span></div></a>')
    body = f"""
<section class="split">
  <div class="split-img"><img src="foto/arca-san-domenico-4.jpg" alt="Santa Messa in rito antico all'altare dell'Arca di San Domenico"></div>
  <div class="split-text">
    <span class="kicker">Chi siamo</span><h2>Associazione</h2><hr class="rule">
    <p class="lead">Collegium [Urbis] Caronensis è l’associazione della Svizzera Italiana di fedeli, sostenitori, amici e simpatizzanti della Santa Messa cattolica latino-gregoriana, celebrata in Rito Romano, Ambrosiano, Domenicano o altri riti.</p>
    <p>Siamo a Carona (Lugano, Canton Ticino) e ci ritroviamo per celebrare in Rito Antico la Santa Messa e i Sacramenti.</p>
    <a class="btn" href="associazione.html">Leggi tutto</a>
  </div>
</section>
<section class="split rev">
  <div class="split-img"><img src="foto/letture.jpg" alt="" loading="lazy"></div>
  <div class="split-text">
    <span class="kicker">Per pregare e studiare</span><h2>Strumenti</h2><hr class="rule">
    <p class="lead">Qui puoi trovare tutti quegli strumenti utili per poter pregare, cantare e partecipare alla liturgia.</p>
    <p>Nelle sezioni dedicate, troverai i libri liturgici e canonici e altre buone letture per approfondire la fede.</p>
    <a class="btn" href="strumenti.html">Scopri gli strumenti</a>
  </div>
</section>
<section class="split">
  <div class="split-img"><img src="foto/celebrazione-3.jpg" alt="" loading="lazy"></div>
  <div class="split-text">
    <span class="kicker">Quando e dove</span><h2>Calendario celebrazioni</h2><hr class="rule">
    <p class="lead">Qui puoi trovare il calendario annuale delle nostre celebrazioni e le date delle feste più importanti per la Chiesa Cattolica.</p>
    <p>Celebrazioni aggiuntive verranno comunicate tramite i nostri canali social.</p>
    <a class="btn" href="calendario-celebrazioni.html">Vai al calendario</a>
  </div>
</section>
<section class="split rev">
  <div class="split-img"><img src="foto/donazioni.jpg" alt="" loading="lazy"></div>
  <div class="split-text">
    <span class="kicker">Sostienici</span><h2>Donazioni</h2><hr class="rule">
    <p class="lead">L’associazione, non ricevendo alcun sussidio né da enti civili, né da enti religiosi, vive esclusivamente di donazioni.</p>
    <p>Queste garantiscono il sostentamento dei sacerdoti, l’acquisto del materiale liturgico necessario e la manutenzione della chiesa.</p>
    <a class="btn" href="donazioni.html">Come donare</a>
  </div>
</section>
<section class="split">
  <div class="split-img"><img src="foto/acquarello-2.jpg" alt="Acquerello della chiesa di Santa Marta a Carona" loading="lazy"></div>
  <div class="split-text">
    <span class="kicker">Vieni a trovarci</span><h2>Contatti</h2><hr class="rule">
    <p class="lead">Per contattarci, scoprire dove siamo, seguirci sui social e trovarci sulla mappa.</p>
    <div class="socials" style="margin-bottom:18px">{social_links()}</div>
    <a class="btn" href="contatti.html">Contatti e mappa</a>
  </div>
</section>
"""
    write("index.html", page("index.html", "Home", body, hero=dict(home=True, img="foto/associazione-1.jpg", title=SITE, sub=TAGLINE),
                             desc="Collegium Caronensis: associazione della Svizzera Italiana per la Santa Messa cattolica in Rito Antico, a Carona (Lugano)."))


def build_associazione():
    body = """
<section class="split">
  <div class="split-img"><img src="foto/arca-san-domenico-4.jpg" alt="Santa Messa all'altare dell'Arca di San Domenico"></div>
  <div class="prose split-text">
    <p class="lead">Collegium [Urbis] Caronensis è l’associazione della Svizzera Italiana di fedeli, sostenitori, amici e simpatizzanti della Santa Messa cattolica latino-gregoriana, celebrata in Rito Romano, Ambrosiano, Domenicano o altri riti.</p>
    <p>Siamo a Carona (Lugano, Canton Ticino) e ci ritroviamo per celebrare in Rito Antico la Santa Messa e i Sacramenti.</p>
    <p>Le celebrazioni si svolgono in via ordinaria a Lugano nella Chiesa di Santa Marta a Carona, sede dell’omonima Arciconfraternita, con il benestare dell’Ordinario Diocesano, che nel 2017 ha eretto l’Associazione pubblica di fedeli <em>Santa Messa Cattolica in Rito Antico San Salvatore</em>.</p>
  </div>
</section>
<section class="cols">
  <div class="card"><h3>La nostra finalità</h3><p style="font-size:20px;font-family:'Cormorant Garamond',Georgia,serif;margin:0"><b>La salvezza delle anime.</b></p>
    <p>In questo ci sono di aiuto i nostri sacerdoti che, amministrando i Sacramenti, si dedicano alla cura umana e spirituale dei fedeli.</p></div>
  <div class="card"><h3>Le nostre attività</h3><p>Tra le attività dell’associazione: ritiri spirituali, pellegrinaggi e momenti conviviali.</p>
    <a class="btn ghost" href="galleria.html">Guarda la galleria</a></div>
  <div class="card" style="text-align:center"><img src="immagini/san-salvatore.jpg" alt="Logo dell'Associazione Santa Messa Cattolica in Rito Antico San Salvatore" style="width:170px;margin:0 auto 10px;border-radius:50%"><p style="margin:0;color:var(--muted);font-size:14.5px">Associazione pubblica di fedeli<br>Santa Messa Cattolica in Rito Antico San Salvatore</p></div>
</section>
"""
    write("associazione.html", page("associazione.html", "Associazione", body, hero=dict(img="foto/associazione-1.jpg", title="Associazione"),
                                     desc="Chi siamo: l'associazione Collegium Caronensis e l'Associazione Santa Messa Cattolica in Rito Antico San Salvatore."))


def build_strumenti():
    body = f"""
<section class="tiles">
  <a class="tile" href="sussidi-liturgici.html"><img src="foto/celebrazione-o-p-3.jpg" alt="" loading="lazy"><div class="body"><b>Sussidi liturgici</b><span>Ordinari, messali, rituali e calendari</span></div></a>
  <a class="tile" href="letture-consigliate.html"><img src="foto/letture.jpg" alt="" loading="lazy"><div class="body"><b>Letture consigliate</b><span>Bibbia, catechismi, Summa, diritto canonico</span></div></a>
  <a class="tile" href="https://www.latinmassdir.org/" target="_blank" rel="noopener"><img src="foto/cattedrale.jpg" alt="" loading="lazy"><div class="body"><b>Messa in latino nel mondo</b><span>Elenco internazionale delle Messe in rito antico</span></div></a>
  <a class="tile" href="https://dominicanrite.com/" target="_blank" rel="noopener"><img src="foto/celebrazione-o-p-1.jpg" alt="" loading="lazy"><div class="body"><b>Dominican Rite</b><span>Risorse sul rito domenicano</span></div></a>
  <a class="tile" href="https://www.divinumofficium.com/" target="_blank" rel="noopener"><img src="foto/preghiera.jpg" alt="" loading="lazy"><div class="body"><b>Divinum Officium</b><span>La Liturgia delle Ore secondo i libri tradizionali</span></div></a>
</section>
<section class="split">
  <div class="split-img"><img src="immagini/laus-deo.jpg" alt="Copertina di Laus Deo" style="aspect-ratio:auto;object-fit:contain"></div>
  <div class="split-text">
    <span class="kicker">Il nostro libro di preghiera e di canto</span><h2>Laus Deo</h2><hr class="rule">
    <p class="lead">Laus Deo vuole essere uno strumento di aiuto per vivere e pregare la fede cattolica celebrata nella liturgia, mediante i suoi riti, gesti e canti della tradizione universale e locale.</p>
    <p>In questo volume si possono trovare l’ordinario della Santa Messa secondo il Rito Romano e il Rito Domenicano, alcune parti del Rituale Romanum e preghiere devozionali. Ma in particolare il Kyriale completo e molti altri canti per i vari tempi liturgici e feste dei santi.</p>
    <p>Augurandoci che possa essere un vero sussidio pratico e spirituale, non resta che lodare il Signore. <em>Laus Deo.</em></p>
    <p>È possibile acquistare il libro direttamente presso la chiesa di Santa Marta a Carona o <a href="contatti.html">contattandoci</a>.</p>
    <a class="btn" href="{D}sussidi/laus-deo-indice.pdf" target="_blank" rel="noopener">Scarica l’indice completo</a>
  </div>
</section>
<section>
  <h2>Altri link utili</h2><hr class="rule">
  <div class="socials">
    <a class="social" href="https://www.vatican.va/content/vatican/it.html" target="_blank" rel="noopener">Santa Sede</a>
    <a class="social" href="https://www.diocesilugano.ch/" target="_blank" rel="noopener">Diocesi di Lugano</a>
  </div>
</section>
"""
    write("strumenti.html", page("strumenti.html", "Strumenti", body, hero=dict(img="foto/celebrazione-o-p-3.jpg", title="Strumenti"),
                                  desc="Strumenti per pregare, cantare e partecipare alla liturgia: sussidi liturgici, letture consigliate e link utili."))


def build_sussidi():
    body = '<p class="prose lead">Libri liturgici, ordinari e calendari da consultare e scaricare.</p>'
    body += group("Complementi a Laus Deo", DOCS["laus"] + DOCS["complementi"], True)
    body += group("Rito Romano", DOCS["romano"])
    body += group("Rito Romano – Settimana Santa", DOCS["settimana-santa"])
    body += group("Rito Domenicano", DOCS["domenicano"])
    body += '<p class="note" style="margin-top:28px">Alcuni file sono molto grandi (Liber Usualis, messali): il caricamento può richiedere qualche istante.</p>'
    write("sussidi-liturgici.html", page("sussidi-liturgici.html", "Sussidi liturgici", body,
                                          hero=dict(img="foto/celebrazione-o-p-3.jpg", title="Sussidi liturgici", crumb=("Strumenti", "strumenti.html")),
                                          desc="Sussidi liturgici in rito romano e domenicano: ordinari, messali, rituali, Settimana Santa."))


def build_letture():
    body = '<h2 class="books-title" style="margin-top:0">Libri da acquistare</h2><hr class="rule"><div class="books">'
    for a, t, m, c, acts, extra in LIBRI_CARTACEI:
        body += book_card(a, t, m, c, acts, extra)
    body += '</div><h2 class="books-title">E-book e testi da scaricare</h2><hr class="rule"><div class="books">'
    for a, t, m, c, path in LIBRI_EBOOK:
        if not os.path.exists(path):
            print("  (manca)", path)
            continue
        body += book_card(a, t, m, c, [(f"Scarica il PDF ({size_of(path)})", path)])
    body += "</div>"
    write("letture-consigliate.html", page("letture-consigliate.html", "Letture consigliate", body,
                                            hero=dict(img="foto/letture.jpg", title="Letture consigliate", crumb=("Strumenti", "strumenti.html")),
                                            desc="Letture consigliate: Bibbia, catechismi, Summa Theologiae, diritto canonico e libri sulla liturgia."))


def build_calendario():
    cal = D + "calendari/calendario-2026.pdf"
    old = D + "calendari/calendario-2024.pdf"
    ordo_r = D + "sussidi/rito-romano/ordo-2026.pdf"
    ordo_o = D + "sussidi/rito-domenicano/ordo-2026.pdf"
    body = """
<section class="split">
  <div class="split-img wide"><img src="foto/celebrazione-3.jpg" alt="Celebrazione nella chiesa di Santa Marta" loading="lazy"></div>
  <div class="split-text prose">
    <p class="lead">Qui puoi trovare il calendario delle celebrazioni annuale, dal quale puoi accedere al canale Telegram (per scaricare sussidi liturgici), ai canali social (per vedere foto e brevi video delle celebrazioni), a Google Maps (per localizzare i luoghi di celebrazione) e ai dati bancari (per le donazioni).</p>
    <p>Altre celebrazioni oltre a quelle già indicate potrebbero essere aggiunte in seguito. Eventuali aggiornamenti saranno segnalati sui canali social, in particolare sul canale Telegram.</p>
    <div class="socials"><a class="social" href="https://t.me/collegium_caronensis" target="_blank" rel="noopener">Canale Telegram</a>
    <a class="social" href="contatti.html">Dove siamo</a></div>
  </div>
</section>
"""
    lst = doc_list([("Calendario delle celebrazioni 2027", D + "calendari/calendario-2027.pdf", "Messe in rito antico nella Svizzera Italiana"),
                    ("Calendario delle celebrazioni 2026", cal, "Messe in rito antico nella Svizzera Italiana"),
                    ("Ordo 2027 – Rito Romano", D + "sussidi/rito-romano/ordo-2027.pdf"),
                    ("Ordo 2027 – Rito Domenicano", D + "sussidi/rito-domenicano/ordo-2027.pdf"),
                    ("Ordo 2026 – Rito Romano", ordo_r), ("Ordo 2026 – Rito Domenicano", ordo_o)])
    arch = doc_list([("Calendario celebrazioni 2024", old),
                     ("Calendario 2024 – Rito Romano", D + "sussidi/rito-romano/calendario-2024-rito-romano.pdf"),
                     ("Calendario 2024 – Rito Domenicano", D + "sussidi/rito-domenicano/calendario-2024-rito-domenicano.pdf")])
    if lst:
        body += f'<section><h2>Scarica il calendario</h2><hr class="rule"><div class="card" style="padding:12px">{lst}</div></section>'
    if arch:
        body += f'<section><h2>Archivio</h2><hr class="rule"><div class="card" style="padding:12px">{arch}</div></section>'
    write("calendario-celebrazioni.html", page("calendario-celebrazioni.html", "Calendario celebrazioni", body,
                                                hero=dict(img="foto/celebrazione-3.jpg", title="Calendario celebrazioni"),
                                                desc="Calendario annuale delle celebrazioni in rito antico a Carona (Lugano)."))


def build_donazioni():
    bill = "immagini/bollettino-pro-rito-antico.jpg"
    twint = "immagini/qr-twint.png"
    bill_html = f'<a href="{bill}" target="_blank" rel="noopener"><img class="bill" src="{bill}" alt="Polizza di versamento con codice QR" loading="lazy"></a>' if os.path.exists(bill) else ""
    twint_html = (f'<div class="card"><h3>Donazione tramite Twint</h3><p style="color:var(--muted)">(valida solo in Svizzera)</p>'
                  f'<img class="qr" src="{twint}" alt="Codice QR Twint"><p>Inquadra il codice con l’app Twint.</p></div>') if os.path.exists(twint) else ""
    body = f"""
<section class="split">
  <div class="split-img wide"><img src="foto/donazioni.jpg" alt="" loading="lazy"></div>
  <div class="split-text prose">
    <p class="lead">L’associazione vive esclusivamente di donazioni, non ricevendo alcun sussidio né da enti civili, né da enti religiosi.</p>
    <p>Queste garantiscono il sostentamento dei sacerdoti, l’acquisto del materiale liturgico necessario e la manutenzione della chiesa.</p>
    <p>Inoltre, per chi lo desidera, è possibile far celebrare delle Sante Messe comunicando l’intenzione dell’offerente.</p>
  </div>
</section>
<section class="pay">
  <div class="card"><h3>Donazione su conto corrente</h3>
    <div class="iban">CH87 0900 0000 6955 1312 1</div>
    <p style="margin:6px 0">Associazione Santa Messa cattolica in rito antico San Salvatore<br>Via Maistra 11<br>6914 Carona</p>
    {bill_html}
    <a class="btn" href="{D}donazioni/bollettino-pro-rito-antico.pdf" target="_blank" rel="noopener">Scarica il bollettino</a></div>
  {twint_html}
  <div class="card"><h3>Donazione tramite PayPal</h3><p style="color:var(--muted)">(valida ovunque)</p>
    <p>Puoi donare con carta o conto PayPal dalla pagina sicura dell’associazione.</p>
    <a class="btn" href="{PAYPAL}" target="_blank" rel="noopener">Dona con PayPal</a></div>
</section>
<section>
  <h2>Restauri della chiesa di Santa Marta</h2><hr class="rule">
  <div class="card"><p style="margin-top:0">Per sostenere i restauri della Chiesa di Santa Marta, di proprietà dell’Arciconfraternita di Santa Marta, è disponibile anche un bollettino dedicato.</p>
  <div class="iban">CH94 0900 0000 6900 4888 8</div>
  <p style="margin:6px 0">Arciconfraternita di Santa Marta · Chiesa di Santa Marta · 6914 Carona</p>
  <a class="btn ghost" href="{D}donazioni/bollettino-pro-restauri-santa-marta.pdf" target="_blank" rel="noopener">Scarica il bollettino</a></div>
</section>
"""
    write("donazioni.html", page("donazioni.html", "Donazioni", body, hero=dict(img="foto/donazioni.jpg", title="Donazioni"),
                                  desc="Sostieni Collegium Caronensis con una donazione: conto corrente, Twint o PayPal."))


def build_contatti():
    body = f"""
<section class="cols" style="align-items:start">
  <div class="card"><h3>Dove siamo</h3>
    <p style="font-size:20px;line-height:1.5;margin:0 0 14px"><b>{ADDRESS[0]}</b><br>{ADDRESS[1]}<br>{ADDRESS[2]}</p>
    <a class="btn" href="{MAP_LINK}" target="_blank" rel="noopener">Apri in Google Maps</a></div>
  <div class="card"><h3>Scrivici</h3>
    <p style="margin:0 0 12px">{" · ".join(EMAILS)}</p>
    <a class="btn" href="{MAILTO_ALL}">Scrivi a entrambi gli indirizzi</a>
    <h3 style="margin-top:18px">Seguici</h3><div class="socials">{social_links()}</div>
    <p style="margin:16px 0 0"><a class="btn ghost" href="{LINKTREE}" target="_blank" rel="noopener">Tutti i nostri link</a></p></div>
</section>
<section style="margin-top:30px">
  <h2>Sulla mappa</h2><hr class="rule">
  <iframe class="map" title="Mappa della Chiesa di Santa Marta a Carona" loading="lazy" src="{MAP_EMBED}"></iframe>
</section>
"""
    write("contatti.html", page("contatti.html", "Contatti", body, hero=dict(img="foto/acquarello-2.jpg", title="Contatti"),
                                 desc="Contatti e indirizzo: Chiesa di Santa Marta, Via Santa Marta, 6914 Carona (Lugano)."))


def build_galleria():
    files = sorted(f for f in os.listdir("foto") if f.endswith("-mini.jpg"))
    skip = {"schema-generale-mini.jpg"}
    btns = []
    for f in files:
        if f in skip:
            continue
        full = f.replace("-mini", "")
        alt = "Fotografia: " + os.path.splitext(full)[0].replace("-", " ")
        btns.append(f'<button type="button" data-full="foto/{u(full)}"><img src="foto/{u(f)}" alt="{e(alt)}" loading="lazy"></button>')
    body = (f'<p class="prose lead">Alcuni momenti delle nostre celebrazioni, dei pellegrinaggi e dei ritrovi. Clicca su una foto per ingrandirla.</p>'
            f'<div class="gallery">{"".join(btns)}</div>'
            '<div class="lightbox" role="dialog" aria-label="Foto ingrandita"><button class="lb-close" aria-label="Chiudi">×</button>'
            '<button class="lb-prev" aria-label="Precedente">‹</button><img alt=""><button class="lb-next" aria-label="Successiva">›</button></div>')
    write("galleria.html", page("galleria.html", "Galleria", body, hero=dict(img="foto/celebrazione-o-p-3.jpg", title="Galleria"),
                                 desc="Fotografie delle celebrazioni, dei pellegrinaggi e dei momenti di vita di Collegium Caronensis."))


if __name__ == "__main__":
    build_home()
    build_associazione()
    build_strumenti()
    build_sussidi()
    build_letture()
    build_calendario()
    build_donazioni()
    build_contatti()
    build_galleria()
