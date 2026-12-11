# Generátor stránek webu Klaudov (napsala AI, Claude Opus 5.5).
# Všechny HTML stránky vznikají z tohoto jednoho souboru: texty aktualit, akcí,
# fotek, míst na mapě i návodů jsou tady. Upravíš text tady a spustíš:
#     python nastroje/build.py
# Skript přepíše všechny *.html v kořeni repozitáře. CSS, JS a obrázky nemění.
# Potřebuješ jen Python 3, nic dalšího se neinstaluje.
# Pomocny skript: sklada HTML stranky ze spolecne hlavicky a paticky.
# Do repozitare se nedava, vystupem jsou hotove .html soubory.
import os
# Stránky se ukládají o složku výš (do kořene repozitáře), ať je skript spuštěn odkudkoli.
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "")

NAV = [
    ("index.html", "Úvod"),
    ("aktuality.html", "Aktuality"),
    ("akce.html", "Kalendář akcí"),
    ("galerie.html", "Galerie"),
    ("historie.html", "Historie"),
    ("mista.html", "Místa a plánek"),
    ("kviz.html", "Kvíz"),
    ("kontakt.html", "Kontakt"),
]

LOGO = '''<svg viewBox="0 0 32 32" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M16 2v4M14 4h4"/><path d="M13 13l3-7 3 7"/><path d="M13 13h6v4"/><path d="M8 30V19l8-6 8 6v11z"/><path d="M14 30v-5a2 2 0 0 1 4 0v5"/><circle cx="16" cy="19.5" r="1.4"/><path d="M3 30h26"/></svg>'''
SUN = '<svg class="sun" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg>'
MOON = '<svg class="moon" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>'
MENU = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

THEME_JS = ('<script>(function(){var t;try{t=localStorage.getItem("klaudov-theme")}catch(e){}'
            'if(!t){t=window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"}'
            'document.documentElement.setAttribute("data-theme",t)})();</script>')


def page(fname, title, desc, body, wide_header=False, scripts=""):
    nav = "\n".join(
        f'          <li><a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a></li>'
        for h, t in NAV)
    fnav = "\n".join(f'            <li><a href="{h}">{t}</a></li>' for h, t in NAV + [("server.html", "Domácí server s AI")])
    full_title = "Klaudov – smyšlená ves na Vysočině" if fname == "index.html" else f"{title} | Klaudov"
    html = f'''<!DOCTYPE html>
<html lang="cs">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full_title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#3e5c43">
  <meta property="og:title" content="{full_title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="https://aleschmelicek.github.io/klaudov-fiktivni/assets/img/og-klaudov.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:url" content="https://aleschmelicek.github.io/klaudov-fiktivni/{fname if fname != "index.html" else ""}">
  <meta name="twitter:card" content="summary_large_image">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="cs_CZ">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/style.css?v=9">
  {THEME_JS}
</head>
<body>
  <a class="skip" href="#obsah">Přeskočit na obsah</a>
  <aside class="demo-note" aria-label="Upozornění">Smyšlená ves – ukázkový web vytvořený s pomocí AI.</aside>

  <header class="site-header">
    <div class="wrap header-inner">
      <a class="logo" href="index.html">{LOGO}Klaudov</a>
      <button class="icon-btn theme-toggle" type="button" aria-label="Přepnout tmavý režim">{SUN}{MOON}</button>
      <button class="icon-btn nav-toggle" type="button" aria-expanded="false" aria-controls="menu" aria-label="Menu">{MENU}</button>
      <nav class="main-nav" id="menu" aria-label="Hlavní menu">
        <ul>
{nav}
        </ul>
      </nav>
    </div>
  </header>

  <main id="obsah">
{body}
  </main>

  <footer class="site-footer">
    <div class="wrap footer-inner">
      <div>
        <strong>Klaudov</strong>
        <p>Smyšlená ves na Vysočině. Ukázkový web vytvořený s pomocí AI, 2026.</p>
        <p>Všechna jména, místa, události i fotografie jsou vymyšlené.</p>
        <p class="credits">Připravil <strong>Aleš Chmelíček</strong> s pomocí AI: <strong>Claude Opus 5.5</strong> – kód · <strong>Google Gemini</strong> – ilustrační fotografie</p>
      </div>
      <nav class="footer-nav" aria-label="Odkazy v patičce">
        <ul>
{fnav}
        </ul>
      </nav>
    </div>
  </footer>

  <script src="assets/js/main.js?v=9" defer></script>{scripts}
</body>
</html>
'''
    with open(OUT + fname, "w", encoding="utf-8") as f:
        f.write(html)


def img(name, alt, sizes="(min-width: 52rem) 50vw, 100vw", lazy=True):
    return (f'<img src="assets/img/{name}-1600.webp" '
            f'srcset="assets/img/{name}-800.webp 800w, assets/img/{name}-1600.webp 1600w" '
            f'sizes="{sizes}" width="1600" height="1073" alt="{alt}"'
            f'{" loading=\"lazy\"" if lazy else ""} decoding="async">')


# ---------------- Aktuality (spolecna data) ----------------
NEWS = [
    ("2026-11-28", "28. 11. 2026", "Lávka přes Klaudovku je zase v pořádku",
     "Dřevěná lávka u mlýna dostala nová prkna i zábradlí.",
     ["Dřevěná lávka pod mlýnem dostala nová prkna i pevnější zábradlí. Práci zvládli hasiči a sousedé za dvě listopadové soboty, dřevo darovala obecní pila.",
      "Přes lávku se zase dá bezpečně dojít na stezku k vyhlídce Na Skalce i s kočárkem. Děkujeme všem, kdo přiložili ruku k dílu – a kdo nosil čaj."]),
    ("2026-11-20", "20. 11. 2026", "Na jaře vysadíme nové stromořadí",
     "Podél cesty ke Skalce přibude 24 ovocných stromů starých odrůd.",
     ["Podél polní cesty ke Skalce přibude na jaře 24 ovocných stromů – jabloně, hrušně a švestky starých odrůd, které se na Vysočině pěstovaly odjakživa.",
      "Sázet budeme v sobotu dopoledne v dubnu, přesný termín ještě oznámíme. Kdo má rýč a chuť, je vítaný. Každý strom dostane jmenovku a svého kmotra."]),
    ("2026-11-05", "5. 11. 2026", "Sběr velkoobjemového odpadu",
     "V sobotu 12. 12. bude u hasičské zbrojnice přistavený kontejner.",
     ["V sobotu 12. prosince od 8 do 11 hodin bude u hasičské zbrojnice přistavený velký kontejner na starý nábytek, koberce a jiný objemný odpad.",
      "Elektrospotřebiče, pneumatiky a nebezpečný odpad do kontejneru nepatří – na ty bude vedle vyhrazené místo. Prosíme, nenechávejte nic u kontejneru den předem."]),
]

# ---------------- Akce ----------------
EVENTS = [
    ("2026-12-23", "23", "pro", "2026", "Zpívání u stromu na návsi",
     "Náves u kaple, 17:00",
     "Koledy u rozsvíceného smrku, svařák pro dospělé a čaj pro děti. Kdo má zvoneček, ať ho vezme s sebou."),
    ("2027-04-30", "30", "dub", "2027", "Pálení čarodějnic",
     "Louka u Klaudovky, od 18:00",
     "Hranice postavená hasiči, opékání buřtů a soutěž o nejhezčí čarodějnici. Za tmy ohňostroj nebude – bude ticho a hvězdy."),
    ("2027-08-08", "8", "srp", "2027", "Pouť u kaple",
     "Náves, celý den",
     "Pouť ke svátku Panny Marie Sněžné: dopoledne slavnost v kapli, odpoledne kolotoč, perníky a muzika pod lípou."),
    ("2027-10-16", "16", "říj", "2027", "Drakiáda na stráni",
     "Stráň pod Skalkou, 14:00",
     "Kdo vypustí draka nejvýš? Ceny pro všechny děti, pro dospělé teplý čaj a výhled na podzimní lesy."),
]


def event_html(e, head="h3"):
    iso, d, m, y, title, where, text = e
    return f'''        <li class="event" data-date="{iso}">
          <div class="event-date" aria-hidden="true"><span class="d">{d}</span><span class="m">{m}</span><span class="y">{y}</span></div>
          <div>
            <{head}>{title}</{head}>
            <p class="where"><time datetime="{iso}">{int(d)}. {MONTHS[iso[5:7]]} {y}</time> · {where}</p>
            <p>{text}</p>
          </div>
        </li>'''


MONTHS = {"01": "ledna", "02": "února", "03": "března", "04": "dubna", "05": "května", "06": "června",
          "07": "července", "08": "srpna", "09": "září", "10": "října", "11": "listopadu", "12": "prosince"}

# ================= UVOD =================
cards = "\n".join(f'''        <article class="card">
          <time class="date" datetime="{iso}">{dt}</time>
          <h3>{t}</h3>
          <p>{short}</p>
          <a class="more" href="aktuality.html#zprava-{i+1}">Číst dál</a>
        </article>''' for i, (iso, dt, t, short, _) in enumerate(NEWS))

events_all = "\n".join(event_html(e) for e in EVENTS)
events_page = "\n".join(event_html(e, "h2") for e in EVENTS)

index_body = f'''    <section class="hero" aria-label="Úvod">
      <img src="assets/img/01-uvod-1600.webp"
           srcset="assets/img/01-uvod-960.webp 960w, assets/img/01-uvod-1600.webp 1600w, assets/img/01-uvod-2400.webp 2400w"
           sizes="100vw" width="2400" height="1340" fetchpriority="high"
           alt="Náves v Klaudově za letního rána: bílá kaple se šindelovou věžičkou, vedle ní stará lípa a kolem venkovská stavení">
      <div class="wrap hero-text">
        <h1>Klaudov</h1>
        <p>Malá ves v údolí říčky Klaudovky, kde čas odměřuje zvonek z kaple a roky stará lípa na návsi.</p>
        <p class="meta">Vysočina · 540 m n. m. · asi 150 obyvatel</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <p class="intro">Klaudov leží v zeleném údolí obklopeném smrkovými a bukovými lesy. Najdete tu travnatou náves s barokní kaplí, starý vodní mlýn, lávku přes říčku a vyhlídku, ze které je celá ves jako na dlani.</p>
      </div>
    </section>

    <section class="section" aria-labelledby="h-aktuality">
      <div class="wrap">
        <div class="section-head">
          <h2 id="h-aktuality">Aktuality</h2>
          <a class="more" href="aktuality.html">Všechny zprávy</a>
        </div>
        <div class="cards">
{cards}
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="h-akce">
      <div class="wrap">
        <div class="section-head">
          <h2 id="h-akce">Nejbližší akce</h2>
          <a class="more" href="akce.html">Celý kalendář</a>
        </div>
        <ul class="events" data-next-event>
{events_all}
        </ul>
      </div>
    </section>

    <section class="section" aria-labelledby="h-poznejte">
      <div class="wrap">
        <div class="section-head">
          <h2 id="h-poznejte">Poznejte Klaudov</h2>
        </div>
        <div class="tiles">
          <a class="tile" href="historie.html">{img("02-kaple-jaro", "", "(min-width: 64rem) 33vw, (min-width: 40rem) 50vw, 100vw")}<span>Historie vsi</span></a>
          <a class="tile" href="mista.html">{img("05-vyhlidka", "", "(min-width: 64rem) 33vw, (min-width: 40rem) 50vw, 100vw")}<span>Místa a plánek</span></a>
          <a class="tile" href="galerie.html">{img("06-naves-snih", "", "(min-width: 64rem) 33vw, (min-width: 40rem) 50vw, 100vw")}<span>Galerie</span></a>
        </div>
      </div>
    </section>

    <section class="section" aria-label="Pro zvídavé">
      <div class="wrap cta-grid">
        <a class="quiz-cta" href="kviz.html">
          <span class="eyebrow">Kvíz</span>
          <span class="quiz-cta-title">Znáte Vysočinu?</span>
          <span class="quiz-cta-text">Klaudov je smyšlený, ale Vysočina je skutečná. Vyzkoušejte si přes 50 otázek o kraji, kde by Klaudov mohl ležet.</span>
          <span class="more">Hrát kvíz</span>
        </a>
        <a class="quiz-cta" href="server.html">
          <span class="eyebrow">Návod</span>
          <span class="quiz-cta-title">Domácí server s AI</span>
          <span class="quiz-cta-text">Jak si člověk, který neumí programovat, postavil s pomocí AI vlastní domácí server. Včetně živé ukázky monitoringu.</span>
          <span class="more">Číst návod</span>
        </a>
      </div>
    </section>'''

page("index.html", "Úvod",
     "Klaudov je smyšlená ves na Vysočině s kaplí, mlýnem a vyhlídkou. Ukázkový web vytvořený s pomocí AI.",
     index_body)

# ================= AKTUALITY =================
news_full = "\n".join(f'''        <article id="zprava-{i+1}">
          <time class="date" datetime="{iso}">{dt}</time>
          <h2>{t}</h2>
          {"".join(f"<p>{p}</p>" for p in paras)}
        </article>''' for i, (iso, dt, t, _, paras) in enumerate(NEWS))

page("aktuality.html", "Aktuality", "Co je nového v Klaudově – smyšlené vsi na Vysočině.", f'''    <div class="wrap page-head">
      <span class="eyebrow">Ze vsi</span>
      <h1>Aktuality</h1>
      <p>Co se v Klaudově děje, co se chystá a co je dobré vědět.</p>
    </div>
    <div class="wrap narrow">
      <div class="news">
{news_full}
      </div>
    </div>''')

# ================= AKCE =================
page("akce.html", "Kalendář akcí", "Kalendář akcí v Klaudově: zpívání u stromu, čarodějnice, pouť a drakiáda.", f'''    <div class="wrap page-head">
      <span class="eyebrow">Během roku</span>
      <h1>Kalendář akcí</h1>
      <p>Čtyři akce, na které se v Klaudově těší celá ves. Většinu z nich pořádají místní hasiči.</p>
    </div>
    <div class="wrap narrow">
      <ul class="events">
{events_page}
      </ul>
    </div>''')

# ================= HISTORIE =================
page("historie.html", "Historie", "Krátká historie smyšlené vsi Klaudov na Vysočině – od první zmínky v roce 1352 po dnešek.", f'''    <div class="wrap page-head">
      <span class="eyebrow">Od roku 1352</span>
      <h1>Historie Klaudova</h1>
      <p>Malá ves, dlouhý příběh. Všechno níže je vymyšlené – ale takhle nějak by to klidně mohlo být.</p>
    </div>

    <section class="section" style="padding-top:0">
      <div class="wrap split">
        <div>
          <h2>Odkud se vzalo jméno</h2>
          <p>Podle místní pověsti dostal Klaudov jméno podle klád, které kdysi ležely přes brod na Klaudovce. Kdo chtěl na druhý břeh, musel po nich přejít – a kdo spadl do vody, prý měl celý rok štěstí.</p>
          <p>Historici jsou střízlivější: jméno nejspíš vzniklo od staročeského slova pro místo, kde se skládalo dřevo z okolních lesů. Pověst se ale vypráví dál.</p>
        </div>
        <figure class="photo">
          {img("04-reka-mlha", "Říčka Klaudovka v ranní podzimní mlze, v dálce věžička kaple")}
          <figcaption>Říčka Klaudovka za podzimního rána</figcaption>
        </figure>
      </div>
    </section>

    <section class="section">
      <div class="wrap narrow">
        <h2>Důležité roky</h2>
        <ol class="timeline">
          <li><span class="year">1352</span><p>První písemná zmínka o vsi – v listině o prodeji mlýna na Klaudovce. Ves tehdy měla devět usedlostí.</p></li>
          <li><span class="year">1716</span><p>Po morové ráně si obyvatelé na návsi postavili kapli Panny Marie Sněžné se šindelovou zvoničkou. Lípa vedle ní je prý stejně stará.</p></li>
          <li><span class="year">1834</span><p>Vodní mlýn byl přestavěn do dnešní podoby. Mlel obilí pro celé okolí až do roku 1951.</p></li>
          <li><span class="year">1862</span><p>U lípy byl postaven kamenný kříž, který na návsi stojí dodnes.</p></li>
          <li><span class="year">1905</span><p>Vznikl sbor dobrovolných hasičů. Dodnes pořádá většinu akcí ve vsi.</p></li>
          <li><span class="year">2019</span><p>Kaple dostala novou omítku a opravenou věžičku, na vyhlídce Na Skalce přibyla lavička.</p></li>
        </ol>
      </div>
    </section>

    <section class="section">
      <div class="wrap split flip">
        <div>
          <h2>Mlýn na Klaudovce</h2>
          <p>Mlýn je nejstarší doloženou stavbou vsi. Dnešní budova z roku 1834 stojí na kamenných základech středověkého mlýna. Vodní kolo se točí dodnes, i když už jen pro radost.</p>
          <p>Po roce 1951 sloužil mlýn jako sklad, dnes je v soukromých rukou a zvenku si ho můžete prohlédnout z cesty k lávce.</p>
        </div>
        <figure class="photo">
          {img("03-mlyn", "Starý kamenný mlýn s vodním kolem u říčky za letního večera")}
          <figcaption>Mlýn z roku 1834 s vodním kolem</figcaption>
        </figure>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div>
          <h2>Klaudov dnes</h2>
          <p>Ve vsi žije asi 150 lidí. Většina dojíždí za prací do okolních měst, ale o víkendech se na návsi potkává skoro každý. Hasiči, sousedské brigády a pár tradičních akcí během roku drží ves pohromadě.</p>
          <p>Klaudov nemá obchod ani hospodu – zato má klid, lesy na dosah a výhled, kvůli kterému se sem lidé rádi vracejí.</p>
        </div>
        <figure class="photo">
          {img("09-pole-nad-vsi", "Pohled z pole s balíky slámy na ves s kaplí za zlatého večera")}
          <figcaption>Klaudov z polí nad vsí na konci léta</figcaption>
        </figure>
      </div>
    </section>''')


# ================= GALERIE =================
PHOTOS = [
    ("01-uvod", "Náves za letního rána", "Náves za letního rána – kaple, lípa a kamenný kříž", "Bílá kaple se šindelovou věžičkou na travnaté návsi, vedle stará lípa a kolem venkovská stavení, letní ráno"),
    ("02-kaple-jaro", "Kaple na jaře", "Kaple Panny Marie Sněžné mezi kvetoucími třešněmi", "Bílá kaple na návsi, v popředí kvetoucí třešně a pampelišky v trávě"),
    ("03-mlyn", "Mlýn na Klaudovce", "Mlýn z roku 1834 s vodním kolem za letního večera", "Starý kamenný mlýn s dřevěným vodním kolem u říčky"),
    ("04-reka-mlha", "Klaudovka v mlze", "Klaudovka za podzimního rána, v mlze věžička kaple", "Meandrující říčka v ranní mlze, žluté stromy na břehu a v dálce kaple"),
    ("05-vyhlidka", "Výhled ze Skalky", "Výhled z vyhlídky Na Skalce na podzimní ves", "Pohled z kamenité vyhlídky s lavičkou na ves v údolí obklopenou barevnými lesy"),
    ("06-naves-snih", "Zasněžená náves", "Zimní ráno na návsi", "Zasněžená náves s kaplí, holou lípou a kouřícími komíny"),
    ("07-lavka", "Lávka v zimě", "Dřevěná lávka přes zamrzající Klaudovku", "Zasněžená dřevěná lávka přes říčku, za ní venkovská stavení"),
    ("08-studanka", "Studánka v lese", "Lesní studánka pod šindelovou stříškou", "Studánka obložená kameny se šindelovou stříškou v jarním bukovém lese"),
    ("09-pole-nad-vsi", "Pole nad vsí", "Po žních na polích nad Klaudovem", "Strniště s balíky slámy a polní cesta vedoucí dolů k vesnici za zlatého večera"),
    ("10-advent", "Advent na návsi", "Rozsvícený strom u kaple v prosinci", "Rozsvícený smrk vedle kaple na zasněžené návsi za soumraku"),
]
def thumb(n):
    return "960" if n == "01-uvod" else "800"
items = "\n".join(f'''          <li>
            <a href="assets/img/{n}-{"2400" if n=="01-uvod" else "1600"}.webp" data-caption="{cap}">
              <img src="assets/img/{n}-{thumb(n)}.webp" width="800" height="533" alt="{alt}" loading="lazy" decoding="async">
              <span>{short}</span>
            </a>
          </li>''' for n, short, cap, alt in PHOTOS)

page("galerie.html", "Galerie", "Fotogalerie smyšlené vsi Klaudov – deset fotografií ze všech ročních období.", f'''    <div class="wrap page-head">
      <span class="eyebrow">Fotografie</span>
      <h1>Galerie</h1>
      <p>Klaudov v každém ročním období. Klikněte na fotku a prohlížejte ji přes celou obrazovku – na mobilu přejíždějte prstem.</p>
    </div>
    <div class="wrap">
      <ul class="gallery">
{items}
      </ul>
      <p class="note">Ilustrační fotografie vygeneroval Google Gemini. Klaudov neexistuje.</p>
    </div>''')

# ================= MISTA A PLANEK =================
PLACES = [
    ("kaple", 400, 160, "Kaple Panny Marie Sněžné", "02-kaple-jaro",
     "Barokní kaple z roku 1716 se šindelovou zvoničkou. Postavili ji obyvatelé po morové ráně. Otevírá se o pouti v srpnu a na Štědrý den, jinak ji můžete obdivovat zvenku."),
    ("lipa", 456, 166, "Lípa a kamenný kříž", "06-naves-snih",
     "Stará lípa na návsi je prý stejně stará jako kaple – obvod kmene má přes pět metrů. Kamenný kříž vedle ní stojí od roku 1862. Pod lípou jsou lavičky, nejlepší místo na odpočinek."),
    ("mlyn", 292, 300, "Mlýn na Klaudovce", "03-mlyn",
     "Vodní mlýn z roku 1834 s dřevěným kolem. Mlel obilí až do roku 1951. Je v soukromých rukou, ale z cesty k lávce je na něj krásný pohled."),
    ("lavka", 214, 352, "Lávka přes Klaudovku", "07-lavka",
     "Dřevěná lávka pod mlýnem, letos v listopadu opravená hasiči a sousedy. Vede přes říčku k lesní cestě a ke studánce."),
    ("vyhlidka", 664, 58, "Vyhlídka Na Skalce", "05-vyhlidka",
     "Žulové balvany na kopci nad vsí s lavičkou z roku 2019. Je odsud vidět celý Klaudov i lesy kolem. Z návsi asi 20 minut pěšky po polní cestě."),
    ("studanka", 160, 444, "Studánka v lese", "08-studanka",
     "Malá studánka obložená kameny pod šindelovou stříškou. Voda se pravidelně nekontroluje, takže ji pít nedoporučujeme – ale na osvěžení rukou v létě je ideální."),
]

def house(x, y, w=26, h=16, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<rect class="m-wall" x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="1.5"/>'
            f'<rect class="m-roof" x="{-w/2}" y="{-h/2}" width="{w}" height="{h/2}" rx="1.5"/>'
            f'<line class="m-ridge" x1="{-w/2}" y1="0" x2="{w/2}" y2="0"/></g>')

houses = "".join(house(*h) for h in [
    (318, 168, 26, 16, -18), (350, 146, 26, 16, -10), (390, 136, 28, 16, -3), (436, 136, 26, 16, 4),
    (478, 148, 26, 16, 12), (506, 172, 24, 15, 24), (316, 238, 26, 16, 16), (350, 262, 26, 16, 8),
    (395, 272, 28, 16, 0), (442, 270, 26, 16, -6), (484, 256, 26, 16, -14), (512, 232, 24, 15, -24),
    (560, 198, 22, 14, -6), (600, 192, 22, 14, -4), (250, 222, 22, 14, 6)])

trees = lambda pts: "".join(f'<circle class="m-tree" cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in pts)

pins = "\n".join(f'''          <a class="pin" href="#misto-{pid}" data-place="{pid}" aria-label="{i+1}. {name}">
            <circle class="pin-ring" cx="{x}" cy="{y}" r="17"/>
            <circle class="pin-dot" cx="{x}" cy="{y}" r="13"/>
            <text class="pin-num" x="{x}" y="{y+5}">{i+1}</text>
          </a>''' for i, (pid, x, y, name, _, _) in enumerate(PLACES))

MAP = f'''<svg class="village-map" viewBox="0 0 800 520" role="group" aria-labelledby="map-title map-desc">
          <title id="map-title">Kreslený plánek vsi Klaudov</title>
          <desc id="map-desc">Ves leží na návsi kolem kaple a lípy. Jižně protéká říčka Klaudovka se mlýnem a lávkou, za ní je les se studánkou. Na severovýchodě je vyhlídka Na Skalce, na východě pole.</desc>
          <rect class="m-bg" width="800" height="520"/>
          <!-- lesy -->
          <path class="m-forest" d="M0 0H800V60C720 90 690 40 610 70S520 40 470 62 360 50 300 72 160 50 90 80 30 70 0 86Z"/>
          <path class="m-forest" d="M0 410C60 396 120 420 180 400S290 420 330 446 360 500 380 520H0Z"/>
          <path class="m-forest" d="M640 520C660 480 720 470 760 440S800 420 800 420V520Z"/>
          {trees([(40,40,16),(90,30,14),(140,44,15),(200,28,16),(260,46,14),(320,30,15),(380,40,14),(440,26,15),(500,44,14),(560,30,16),(720,30,15),(770,48,14),(30,450,15),(80,480,16),(130,450,14),(210,470,15),(260,492,14),(310,480,15),(40,500,13),(700,490,14),(760,470,15)])}
          <!-- pole -->
          <path class="m-field" d="M560 112L800 96V160L566 182Z"/>
          <path class="m-field m-field-2" d="M570 226L800 206V300L608 322Z"/>
          <path class="m-furrow" d="M575 125L800 110M572 140L800 124M569 155L800 138M576 240L800 222M584 258L800 240M592 276L800 258M600 294L800 276"/>
          <!-- Skalka -->
          <g class="m-rock"><ellipse cx="640" cy="82" rx="20" ry="12"/><ellipse cx="672" cy="88" rx="16" ry="10"/><ellipse cx="692" cy="76" rx="12" ry="8"/></g>
          <text class="m-label" x="700" y="112">Na Skalce</text>
          <!-- reka -->
          <path id="reka" class="m-river" d="M-10 360C110 336 190 378 300 356S500 316 620 360 760 418 810 396"/>
          <text class="m-river-label"><textPath href="#reka" startOffset="62%">Klaudovka</textPath></text>
          <!-- cesty -->
          <path class="m-road" d="M-10 226C100 232 220 214 318 208M482 204C560 196 690 172 810 158"/>
          <ellipse class="m-road" cx="400" cy="206" rx="92" ry="54"/>
          <path class="m-path" d="M384 258C360 286 316 296 300 312M286 322C262 334 236 342 226 350M218 370C200 400 180 420 166 448"/>
          <path class="m-path" d="M560 196C590 170 620 130 650 96"/>
          <!-- naves -->
          <ellipse class="m-green" cx="400" cy="206" rx="80" ry="44"/>
          <text class="m-label m-label-soft" x="360" y="236">náves</text>
          {houses}
          <!-- kaple -->
          <g class="m-chapel"><rect class="m-wall-white" x="391" y="190" width="18" height="24" rx="1"/><path class="m-tower" d="M395 190V180L400 170L405 180V190Z"/></g>
          <!-- lipa a kriz -->
          <circle class="m-linden" cx="440" cy="198" r="14"/>
          <path class="m-cross" d="M456 212V224M452 216H460"/>
          <!-- mlyn -->
          <g transform="translate(290 334) rotate(-8)"><rect class="m-wall-white" x="-16" y="-11" width="32" height="22" rx="1.5"/><rect class="m-roof" x="-16" y="-11" width="32" height="11" rx="1.5"/></g>
          <circle class="m-wheel" cx="310" cy="346" r="6"/>
          <!-- lavka -->
          <rect class="m-bridge" x="214" y="346" width="10" height="30" rx="2" transform="rotate(-14 219 361)"/>
          <!-- studanka -->
          <path class="m-well" d="M150 466L160 456 170 466ZM153 466H167V474H153Z"/>
          <!-- sever -->
          <g class="m-compass" transform="translate(740 470)"><path d="M0 -22L7 0H-7Z"/><text x="0" y="16">S</text></g>
          <!-- body -->
{pins}
        </svg>'''

place_cards = "\n".join(f'''        <article class="place" id="misto-{pid}">
          {img(ph, "", "(min-width: 48rem) 33vw, 100vw")}
          <div>
            <h3><span class="place-num">{i+1}</span>{name}</h3>
            <p>{text}</p>
          </div>
        </article>''' for i, (pid, x, y, name, ph, text) in enumerate(PLACES))

page("mista.html", "Místa a plánek", "Kreslený plánek smyšlené vsi Klaudov s kaplí, mlýnem, lávkou, vyhlídkou a studánkou.", f'''    <div class="wrap page-head">
      <span class="eyebrow">Kam se podívat</span>
      <h1>Místa a plánek</h1>
      <p>Kreslený plánek vsi. Klikněte na číslo a dozvíte se, co na tom místě najdete.</p>
    </div>
    <div class="wrap map-layout">
      <div class="map-box">
        {MAP}
        <p class="map-note">Plánek je kreslený a smyšlený, nejde o skutečnou mapu.</p>
      </div>
      <aside class="place-card" aria-live="polite" hidden>
        <img src="" alt="" width="800" height="533">
        <div>
          <h2></h2>
          <p></p>
        </div>
      </aside>
    </div>

    <section class="section" aria-labelledby="h-mista">
      <div class="wrap">
        <h2 id="h-mista">Všechna místa</h2>
        <div class="places">
{place_cards}
        </div>
      </div>
    </section>''')

# ================= KONTAKT =================
page("kontakt.html", "Kontakt", "Ukázkový kontaktní formulář webu smyšlené vsi Klaudov. Nic se neodesílá.", '''    <div class="wrap page-head">
      <span class="eyebrow">Napište nám</span>
      <h1>Kontakt</h1>
      <p>Máte dotaz, fotku nebo nápad na akci? Napište nám.</p>
    </div>
    <div class="wrap contact-layout">
      <div>
        <form class="form" id="kontakt-form" action="#" method="post">
          <div class="field">
            <label for="f-jmeno">Jméno</label>
            <input id="f-jmeno" name="jmeno" type="text" autocomplete="name" required>
          </div>
          <div class="field">
            <label for="f-email">E-mail</label>
            <input id="f-email" name="email" type="email" autocomplete="email" inputmode="email" required>
          </div>
          <div class="field">
            <label for="f-tema">Téma</label>
            <select id="f-tema" name="tema">
              <option>Dotaz</option>
              <option>Akce ve vsi</option>
              <option>Fotky do galerie</option>
              <option>Něco jiného</option>
            </select>
          </div>
          <div class="field">
            <label for="f-zprava">Zpráva</label>
            <textarea id="f-zprava" name="zprava" rows="6" required></textarea>
          </div>
          <button class="btn" type="submit">Odeslat zprávu</button>
          <p class="form-note">Formulář je jen ukázka – nic se neodesílá ani neukládá.</p>
        </form>
        <div class="thanks" id="kontakt-dekujeme" tabindex="-1" hidden>
          <h2>Děkujeme<span data-name></span>!</h2>
          <p>Tohle je ale jen <strong>ukázkový web smyšlené vsi</strong> – vaše zpráva se nikam neodeslala ani neuložila.</p>
          <p>Kdyby šlo o skutečný web, tady by zpráva dorazila na obecní e-mail.</p>
          <button class="btn btn-soft" type="button" data-again>Napsat znovu</button>
        </div>
      </div>
      <aside class="contact-aside">
        <h2>Klaudov</h2>
        <p>Malá ves na Vysočině, asi 150 obyvatel.</p>
        <p>Klaudov je smyšlený. Proto tu nenajdete adresu, telefon ani e-mail – nic z toho neexistuje.</p>
        <p><a class="more" href="akce.html">Co se chystá</a></p>
      </aside>
    </div>''')


# ================= KVIZ =================
page("kviz.html", "Kvíz: Znáte Vysočinu?", "Kvíz o skutečné Vysočině – přes 50 otázek o přírodě, městech, památkách UNESCO a slavných rodácích.", '''    <div class="wrap page-head">
      <span class="eyebrow">Kvíz</span>
      <h1>Znáte Vysočinu?</h1>
      <p>Klaudov je smyšlený, ale Vysočina je skutečná. Otázky jsou postavené na ověřených faktech a u každé najdete zdroj.</p>
    </div>
    <div class="wrap narrow">
      <div class="quiz" id="kviz">
        <noscript><p class="placeholder">Kvíz potřebuje zapnutý JavaScript.</p></noscript>

        <section class="quiz-card" data-screen="start" hidden>
          <h2>Kolik otázek si troufnete?</h2>
          <p>V zásobníku je <strong data-total>53</strong> otázek. Pokaždé se vylosuje jiný výběr a odpovědi se zamíchají.</p>
          <div class="quiz-choices">
            <button class="btn" type="button" data-start="10">10 otázek</button>
            <button class="btn btn-soft" type="button" data-start="20">20 otázek</button>
          </div>
          <p class="quiz-best" data-best hidden></p>
        </section>

        <section class="quiz-card" data-screen="question" hidden>
          <div class="quiz-progress">
            <span data-counter>Otázka 1 z 10</span>
            <span data-score>Body: 0</span>
          </div>
          <div class="quiz-bar" aria-hidden="true"><span data-bar></span></div>
          <h2 class="quiz-q" data-question tabindex="-1"></h2>
          <div class="quiz-answers" data-answers></div>
          <div class="quiz-feedback" data-feedback aria-live="polite" hidden>
            <p class="quiz-verdict" data-verdict></p>
            <p data-info></p>
            <p class="quiz-src">Zdroj: <a data-src href="#" target="_blank" rel="noopener"></a></p>
          </div>
          <button class="btn quiz-next" type="button" data-next hidden>Další otázka</button>
        </section>

        <section class="quiz-card quiz-result" data-screen="result" hidden tabindex="-1">
          <p class="eyebrow">Výsledek</p>
          <p class="quiz-big" data-result-score></p>
          <h2 data-result-title></h2>
          <p data-result-text></p>
          <p class="quiz-best" data-result-best></p>
          <div class="quiz-choices">
            <button class="btn" type="button" data-again>Hrát znovu</button>
          </div>
        </section>
      </div>
      <p class="note">Fakta jsme ověřili v prosinci 2026 u Českého statistického úřadu, na Wikipedii a v dalších uvedených zdrojích. Kdyby se něco změnilo, berte to s rezervou.</p>
    </div>''', scripts='\n  <script src="assets/js/kviz-data.js?v=9" defer></script>\n  <script src="assets/js/kviz.js?v=9" defer></script>')


# ================= DOMACI SERVER S AI =================
SERVER_BODY = '''    <div class="wrap page-head">
      <span class="eyebrow">Návod z praxe</span>
      <h1>Domácí server s AI</h1>
      <p>Jak si člověk, který neumí programovat, postavil s pomocí AI vlastní domácí server – a co se cestou pokazilo. Bez konkrétních adres, hesel a jmen, jen to, co se dá převzít.</p>
    </div>

    <div class="wrap narrow guide">
      <nav class="toc" aria-label="Obsah návodu">
        <strong>Obsah</strong>
        <ol>
          <li><a href="#proc">Proč vlastní server</a></li>
          <li><a href="#co-bezi">Co na něm běží</a></li>
          <li><a href="#pocitac">Jaký počítač</a></li>
          <li><a href="#postup">Jak se staví</a></li>
          <li><a href="#bezpecnost">Bezpečnost</a></li>
          <li><a href="#zalohy">Zálohy a stěhování</a></li>
          <li><a href="#zadrhele">Zádrhele z praxe</a></li>
          <li><a href="#denik">Deník serveru</a></li>
          <li><a href="#ukazka">Živá ukázka: Strojovna</a></li>
        </ol>
      </nav>

      <section id="proc">
        <h2>1. Proč vlastní server</h2>
        <p>Domácí server je obyčejný počítač, který běží nonstop a dělá věci za vás. Hlavní výhoda: data i služby jsou doma a pod vaší kontrolou.</p>
        <ul>
          <li><b>Správce hesel</b> pro celou rodinu – žádná hesla v poznámkách ani v prohlížečích.</li>
          <li><b>Chytrá domácnost</b> na jednom místě: zásuvky, meteostanice, nízký tarif elektřiny, televize.</li>
          <li><b>Blokování reklam</b> pro všechna zařízení v síti najednou.</li>
          <li><b>Vlastní přehledy</b> a hračky na míru, které si s AI napíšete sami.</li>
        </ul>
      </section>

      <section id="co-bezi">
        <h2>2. Co na něm běží</h2>
        <p>Každá služba běží odděleně v Dockeru jako samostatný „balíček“ (stack). Když se jedna rozbije, ostatní jedou dál.</p>
        <div class="table-wrap">
          <table class="info-table">
            <thead><tr><th>Služba</th><th>K čemu</th><th>Tip</th></tr></thead>
            <tbody>
              <tr><td>Home Assistant</td><td>chytrá domácnost</td><td>začněte jednou zásuvkou, pak přidávejte</td></tr>
              <tr><td>Pi-hole</td><td>blokování reklam v celé síti</td><td>potřebuje port 53, viz zádrhele</td></tr>
              <tr><td>Vaultwarden</td><td>správce hesel (aplikace Bitwarden)</td><td>jen z domácí sítě, nikdy volně na internet</td></tr>
              <tr><td>Homepage</td><td>rozcestník se všemi službami</td><td>lehký, stačí jeden soubor s nastavením</td></tr>
              <tr><td>Strojovna</td><td>vlastní monitoring serveru</td><td>napsaný s AI na míru – <a href="#ukazka">ukázka dole</a></td></tr>
            </tbody>
          </table>
        </div>
      </section>

      <section id="pocitac">
        <h2>3. Jaký počítač</h2>
        <p><b>Repasovaný kancelářský počítač stačí.</b> Nový server stál kolem 7 500 Kč: Intel i5 8. generace, 16 GB RAM, SSD a místo pro dva velké disky. Předtím sloužil malý počítač se slabým procesorem – na začátek dobrý, ale náročnější úlohy ho vytížily na 100 %.</p>
        <ul>
          <li><b>Hlídejte chlazení.</b> Procesor nového kousku měl hned po koupi 98 °C. Nový chladič za zhruba 500 Kč to vyřešil: v klidu kolem 30 °C, po dvou minutách plné zátěže všech jader 74 °C a minutu po ní zase pod 50 °C.</li>
          <li><b>Místo pro disky:</b> pozice pro 3,5" disky a volné SATA porty se hodí na data a zálohy.</li>
          <li><b>Kam s ním:</b> raději do obytné místnosti než na půdu – v zimě mráz, v létě horko, obojí disky nemají rády.</li>
          <li><b>Před nasazením otestujte</b> paměť a zdraví disků (SMART). Ušetří to pozdější překvapení.</li>
        </ul>
      </section>

      <section id="postup">
        <h2>4. Jak se staví</h2>
        <ol class="steps-list">
          <li><b>Systém:</b> Ubuntu Server s pevnou adresou v domácí síti a přístupem přes SSH. Bez grafického prostředí – šetří výkon.</li>
          <li><b>Docker:</b> jedna instalace, pak už se jen přidávají stacky.</li>
          <li><b>Každá služba = vlastní složka</b> se souborem <code>compose.yml</code>. AI ho napíše, vy zkopírujete a spustíte <code>docker compose up -d</code>.</li>
          <li><b>Po malých krocích:</b> jedna služba, vyzkoušet, teprve pak další. Když něco nejde, pošlete AI výpis z <code>docker logs</code>.</li>
          <li><b>Zapisujte do deníku</b> – co běží, co jste rozhodli, co je na řadě (viz níže).</li>
        </ol>
        <p class="hint">Neumíte příkazovou řádku? Nevadí. AI napíše přesné příkazy krok za krokem a vysvětlí, co dělají. Kopírovat a vkládat se naučí každý.</p>
      </section>

      <section id="bezpecnost">
        <h2>5. Bezpečnost</h2>
        <ul>
          <li><b>Nic ven bez zámku.</b> Většina služeb je jen v domácí síti. Zvenku buď přes VPN v routeru, nebo přes tunel s přihlášením – a jen ta jedna stránka, kterou opravdu potřebujete.</li>
          <li><b>Hesla jen do souboru <code>.env</code></b> s právy jen pro vás (<code>chmod 600</code>). Nikdy do kódu, na GitHub ani do konverzace s AI.</li>
          <li><b>Co nejmenší oprávnění.</b> Monitoring čte data z routeru přes uživatele, který smí jen číst.</li>
          <li><b>Pravidelné aktualizace</b> systému i kontejnerů – a po nich krátká kontrola, že vše běží.</li>
        </ul>
      </section>

      <section id="zalohy">
        <h2>6. Zálohy a stěhování</h2>
        <ul>
          <li><b>Jeden zálohovací skript</b> zabalí všechny stacky i nastavení Dockeru. Velké mezipaměti vynechá – dají se kdykoli stáhnout znovu.</li>
          <li><b>Pravidlo dvou míst:</b> záloha nesmí ležet jen na serveru. Kopie na druhý disk a čas od času na „železnou zálohu“ – starý disk ze šuplíku uložený mimo dům.</li>
          <li><b>Stěhování je nejlepší test zálohy.</b> Při přechodu na nový server se domovská složka přenesla přes <code>rsync</code> a za jeden den běželo 22 z 22 kontejnerů. Starý server zůstal vypnutý jako rezerva.</li>
        </ul>
      </section>

      <section id="zadrhele">
        <h2>7. Zádrhele z praxe</h2>
        <div class="table-wrap">
          <table class="info-table">
            <thead><tr><th>Co se stalo</th><th>Co pomohlo</th></tr></thead>
            <tbody>
              <tr><td>Procesor nového serveru měl 98 °C.</td><td>Výměna chladiče: v klidu kolem 30 °C, při plné zátěži 74 °C.</td></tr>
              <tr><td>Kontejnery přes mobilní internet (LTE) občas „nenašly“ adresy na internetu.</td><td>Docker se ptá na adresy domácího routeru, ne veřejného serveru.</td></tr>
              <tr><td>Pi-hole nešel spustit – port 53 byl obsazený.</td><td>Vypnout v Ubuntu vestavěný DNS stub.</td></tr>
              <tr><td>Služba po restartu jiného kontejneru hlásila chybu 502.</td><td>Kontejnery mění vnitřní adresy – odkazovat se na jejich jména, ne na čísla.</td></tr>
              <tr><td>Počítač po vypnutí ze zásuvky hlásí chybějící ventilátor a nenaběhne.</td><td>Řeší se nastavením ventilátoru v BIOSu (zatím na seznamu úkolů).</td></tr>
              <tr><td>Náročné indexování zahltilo slabý procesor na 100 %.</td><td>Silnější repasovaný počítač – a vědět, co starý stroj zvládne.</td></tr>
            </tbody>
          </table>
        </div>
      </section>

      <section id="denik">
        <h2>8. Deník serveru</h2>
        <p>Nejdůležitější „nástroj“ ze všech. AI si konverzace nepamatuje a vy po měsíci taky ne. Deník má tři části:</p>
        <div class="journal">
          <div><h3>Máme hotovo</h3><p>Co běží, na čem, s jakým nastavením. Hardware, jeho stav, datum poslední aktualizace.</p></div>
          <div><h3>Bude</h3><p>Zaškrtávací seznam úkolů. Připravené postupy, které čekají na volnou chvíli.</p></div>
          <div><h3>Někdy možná</h3><p>Nápady: vlastní fotky místo cloudu, naskenované dokumenty s vyhledáváním, záložní zdroj, lokální hlasový asistent.</p></div>
        </div>
        <p class="hint">Na konci každé práce stačí napsat AI „zapiš do deníku“. Do nové konverzace pak deník vložíte a AI hned ví, kde jste skončili.</p>
      </section>

      <section id="ukazka">
        <h2>9. Živá ukázka: Strojovna</h2>
        <p>Strojovna je vlastní monitoring serveru napsaný s AI: na mobilu čtyři dlaždice, a když se něco děje, přijde upozornění. Tady běží její <b>ukázka se smyšlenými daty</b> – hodnoty se mění samy a tlačítkem si můžete vyzkoušet, co se stane, když se server přehřeje.</p>
      </section>
    </div>

    <div class="wrap">
      <div class="strojovna" id="strojovna" aria-label="Ukázka monitoringu Strojovna se smyšlenými daty">
        <div class="sj-head">
          <div class="sj-title"><span class="sj-dot" data-sj-dot></span> Strojovna <span class="sj-demo">UKÁZKA · smyšlená data</span></div>
          <div class="sj-time" data-sj-time>–</div>
        </div>
        <div class="sj-grid">
          <section class="sj-tile sj-status" data-sj-status>
            <h3>Stav</h3>
            <p class="sj-big" data-sj-state>Vše v pořádku</p>
            <ul class="sj-alerts" data-sj-alerts></ul>
          </section>
          <section class="sj-tile">
            <h3>Server</h3>
            <div class="sj-row"><span>Teplota CPU</span><b data-sj-temp>–</b></div>
            <div class="sj-meter"><span data-sj-temp-bar></span></div>
            <div class="sj-row"><span>Vytížení CPU</span><b data-sj-cpu>–</b></div>
            <div class="sj-row"><span>Paměť</span><b data-sj-ram>–</b></div>
            <svg class="sj-spark" viewBox="0 0 240 48" preserveAspectRatio="none" aria-label="Teplota za posledních 24 hodin"><polyline data-sj-spark points=""/></svg>
            <p class="sj-note">Teplota za 24 h</p>
          </section>
          <section class="sj-tile">
            <h3>Internet</h3>
            <div class="sj-row"><span>Signál LTE</span><b data-sj-lte>–</b></div>
            <div class="sj-bars" data-sj-bars><i></i><i></i><i></i><i></i><i></i></div>
            <div class="sj-row"><span>Stahování</span><b data-sj-down>–</b></div>
            <div class="sj-row"><span>Odezva</span><b data-sj-ping>–</b></div>
          </section>
          <section class="sj-tile">
            <h3>Služby a záloha</h3>
            <div class="sj-row"><span>Kontejnery</span><b data-sj-cont>18 / 18</b></div>
            <div class="sj-row"><span>Pi-hole dnes blokoval</span><b data-sj-ads>–</b></div>
            <div class="sj-row"><span>Poslední záloha</span><b>před 2 dny</b></div>
            <div class="sj-row"><span>Běží bez restartu</span><b data-sj-up>–</b></div>
          </section>
        </div>
        <div class="sj-actions">
          <button class="btn" type="button" data-sj-heat>Simulovat přehřátí</button>
          <span class="sj-hint" data-sj-hint>Teplota začne stoupat – sledujte dlaždici Stav.</span>
        </div>
        <div class="sj-toast" data-sj-toast role="status" hidden>
          <b>Strojovna</b><span data-sj-toast-text></span>
        </div>
      </div>
      <p class="note">Ukázka neběží na žádném skutečném serveru – všechna čísla si vymýšlí prohlížeč. Skutečná Strojovna posílá upozornění na mobil a z internetu je dostupná jen po přihlášení.</p>
    </div>'''

page("server.html", "Domácí server s AI",
     "Návod z praxe: jak si člověk, který neumí programovat, postavil s AI domácí server. Výběr počítače, bezpečnost, zálohy, zádrhele a živá ukázka monitoringu.",
     SERVER_BODY, scripts='\n  <script src="assets/js/strojovna-demo.js?v=9" defer></script>')

print("hotovo")
