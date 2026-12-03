# Příručka vibecodingu – ukázka: web smyšlené vsi Klaudov

Tohle je skutečný záznam toho, jak vznikal tento web. Autor neumí programovat. Kód, texty a postup připravil Claude (AI), fotky vygeneroval Google Gemini a člověk rozhodoval, testoval a klikal tam, kam AI nedosáhne.

---

## 1. Zadání

Jedna delší zpráva pro Claude obsahovala:
- **o čem web je:** smyšlená ves na Vysočině, asi 150 obyvatel, řeka, kaple, náves, lesy, uvěřitelná historie bez skutečných osob,
- **co má umět:** úvodní fotku, aktuality, kalendář akcí, galerii, historii, kreslený plánek a demo formulář,
- **co nechci:** SMS, přihlašování, databázi, cookie lištu ani analytiku,
- **vzhled:** klidný, venkovský, moderní, nejdřív pro mobil, s tmavým režimem a písmy uloženými u webu,
- **techniku:** statický web na GitHubu,
- **jak budeme pracovat:** nejdřív návrh, pak fotky, pak web po částech, vždy celé soubory a na konci zápis.

> **Tip:** Napsat hned na začátku i „co NECHCI“ a „jak budeme pracovat“ ušetří spoustu oprav. AI se pak drží rámce a neodbíhá.

## 2. Postup a čas

| Krok | Co se dělo | Čas |
|---|---|---|
| Název | Claude navrhl 3 názvy a ověřil, že žádná taková obec v Česku neexistuje. Já jsem chtěl něco jako „Claude“ po česku, a tak vznikl **Klaudov**. | ~3 min |
| Návrh | Krátká historie, 7 podstránek, akce, zajímavá místa a seznam 10 fotek. Odsouhlaseno jedním „ok“. | ~2 min |
| Fotky | Claude doporučil Gemini kvůli tomu, že drží stejnou podobu vsi na všech fotkách, a napsal 10 promptů. Vygenerování mi trvalo pár minut. | ~6 min |
| Web, část 1 | Kostra, úvod, aktuality, kalendář, historie, tmavý režim. Claude si web sám vyfotil na mobilu i PC a opravil chybu, kterou na screenshotu našel. | ~6 min |
| GitHub | Nový účet, nový repozitář, přístup pro Claude. Pak už Claude nahrával sám. | ~8 min |
| Zveřejnění | GitHub Pages: tři kliknutí v nastavení repozitáře. | ~3 min |
| **Celkem** | **Od první zprávy po živý web na internetu** | **~28 min** |

(Plus asi 5 minut odbočky do Cloudflare, viz níže.)

## 3. Jak udržet stejnou vesnici na všech fotkách

Generátor obrázků si nic nepamatuje. Každá fotka je nová a kaple by pokaždé vypadala jinak. Tohle zabralo:

1. **Nejdřív jedna referenční fotka:** náves s kaplí, lípou a domy. Generovat ji klidně několikrát, dokud se nelíbí.
2. **Ke každé další fotce ji přiložit** a do promptu napsat „stejná vesnice a stejná kaple jako na přiloženém obrázku“.
3. **Do každého promptu stejná pravidla:** fotorealistická fotografie, žádní lidé v detailu, žádné nápisy, cedule, loga ani vodoznaky a pevný poměr stran.

Výsledek: na všech 10 fotkách napříč čtyřmi ročními obdobími je stejná kaple se šindelovou věžičkou, stejná lípa i stejné domy.

## 4. Kde to zadrhlo (a co si z toho vzít)

**Nový GitHub účet, Claude do něj nevidí.**
Na novém účtu chyběla nainstalovaná aplikace Claude. Stačilo otevřít github.com/apps/claude, kliknout na Install a vybrat repozitář. Poučení: **přístupy nastav dřív, než začneš.** Ze 28 minut padla na účty a přístupy víc než čtvrtina.

**Cloudflare místo Pages založil Worker.**
Cloudflare dnes statické weby nasazuje přes „Workers“. Web byl nasazený, ale bez zapnuté veřejné adresy („No URLs enabled“) a v adrese bylo jméno Cloudflare účtu. Pro ukázku bylo jednodušší **GitHub Pages**: všechno je na jednom místě a adresa obsahuje jméno GitHub účtu.

**Galerie po nahrání „nelistovala“, každá fotka se otevřela zvlášť.**
Na webu už byla nová verze, ale telefon si pamatoval starý soubor se skripty (cache) a galerie bez nového skriptu otevírala fotky jen jako obyčejné obrázky. Oprava: Claude za odkazy na styly a skripty přidal číslo verze (`main.js?v=2`). Prohlížeč pak pozná, že jde o nový soubor, a stáhne si ho. Poučení: **když po nahrání změna „nefunguje“, nejdřív obnov stránku a vyluč starou kopii v prohlížeči.**

**Ukázka je ukázka.**
Na každé stránce je nahoře pruh „Smyšlená ves – ukázkový web vytvořený s pomocí AI.“ a v patičce věta, že je všechno vymyšlené. Žádná skutečná jména, adresy ani telefony.

## 5. Co AI udělala sama, bez ptaní

- ověřila v rejstříku obcí, že navržené názvy nikde neexistují,
- zmenšila fotky a převedla je do WebP (web se rychle načte i na datech) a z úvodní fotky vyřízla náhled pro Facebook,
- stáhla písma a uložila je přímo k webu,
- web si „vyfotila“ v telefonu i na počítači, ve světlém i tmavém režimu, našla chybu (na úvodu se místo jedné akce ukazovaly všechny) a opravila ji,
- zapsala README s postupem.

## 6. Části 2 a 3

| Krok | Co se dělo | Čas |
|---|---|---|
| Galerie | 10 fotek v mřížce, prohlížení přes celou obrazovku, šipky, klávesnice, přejetí prstem | ~5 min |
| Oprava cache | Galerie na mobilu „nelistovala“ – viz zádrhele výše | ~2 min |
| Plánek a kontakt | Kreslený plánek se 6 body, karta místa s fotkou, demo formulář s poděkováním | ~8 min |

U plánku si Claude na simulovaném mobilu všiml, že čísla na plánku jsou na ťuknutí prstem moc malá, a na mobilu je zvětšil. To je přesně věc, kterou by člověk zjistil až v telefonu.

## 7. Zápis do deníku – co je hotové a co by šlo dál

**Hotovo (první verze), celkem zhruba 45 minut práce:**
- 7 stránek: úvod, aktuality, kalendář akcí, galerie, historie, místa a plánek, kontakt,
- tmavý režim, mobil i počítač, písma uložená u webu, žádné cizí služby, cookies ani analytika,
- 10 fotek z Gemini ve formátu WebP a náhled pro sdílení na Facebooku,
- web zveřejněný zdarma na GitHub Pages; každou změnu nahrává Claude přímo do repozitáře.

**Co by šlo dál:**
- **Aktuality a akce v jednom souboru** (třeba tabulka nebo JSON), aby je šlo přidávat bez sahání do HTML,
- **vlastní doména**, např. `klaudov.aplikacedokapsy.cz`,
- **stránka 404** ve stylu vsi („Tady v Klaudově nic není, vraťte se na náves“),
- **anglická verze** pro ukázku, jak AI zvládá překlad celého webu,
- **kontrola přístupnosti a rychlosti** (Lighthouse v Chrome) a zápis výsledků,
- **skutečný formulář** přes službu typu Formspree – až u opravdového webu, ne u ukázky.

**Hlavní poučení pro příručku:**
1. Zadání napiš najednou a i s tím, co nechceš.
2. Nech AI pracovat po částech a po každé části něco vyzkoušej sám, nejlépe na mobilu.
3. Účty a přístupy (GitHub, hosting) připrav předem, jinak spolknou čtvrtinu času.
4. Když změna na webu „nefunguje“, nejdřív vyluč starou kopii v prohlížeči.
