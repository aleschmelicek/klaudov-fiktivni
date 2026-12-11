# Příručka vibecodingu – ukázka: web smyšlené vsi Klaudov

**Vytvořeno pomocí:** Claude Opus 5.5 – kód · Google Gemini – ilustrační fotografie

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

**Na Full HD monitoru byla fotka v galerii useknutá.**
Na velkém monitoru 2560×1440 bylo všechno v pořádku, ale na Full HD monitoru se fotka přes celou obrazovku nevešla na výšku a spodek chyběl. Claude pak velikost fotky počítal přímo z výšky okna a vyzkoušel ji na čtyřech velikostech obrazovky. Ověřeno i ručně: Full HD a 2560×1440, se zvětšením 100 % i 125 %. Poučení: **testuj na více zařízeních** – co sedí na jednom monitoru, nemusí sedět na jiném.

**Na mobilu byla galerie jen „naoko“.**
Na telefonu na šířku byla fotka malá, kolem velké černé okraje a tlačítka. Po screenshotu z mobilu Claude prohlížení fotek předělal: opravdu přes celou obrazovku, přiblížení dvěma prsty nebo dvojitým ťuknutím, listování, při kterém fotka jede za prstem, zavření stažením dolů nebo tlačítkem Zpět a ťuknutím se schovají lišty. Poučení: **screenshot z mobilu řekne AI víc než dlouhý popis.**

**Ukázka je ukázka.**
Na každé stránce je nahoře pruh „Smyšlená ves – ukázkový web vytvořený s pomocí AI.“ a v patičce věta, že je všechno vymyšlené. Žádná skutečná jména, adresy ani telefony.

## 5. Co AI udělala sama, bez ptaní

- ověřila v rejstříku obcí, že navržené názvy nikde neexistují,
- zmenšila fotky a převedla je do WebP (web se rychle načte i na datech) a z úvodní fotky vyřízla náhled pro Facebook,
- stáhla písma a uložila je přímo k webu,
- web si „vyfotila“ v telefonu i na počítači, ve světlém i tmavém režimu, našla chybu (na úvodu se místo jedné akce ukazovaly všechny) a opravila ji,
- zapsala README s postupem,
- před sdílením na Facebooku si všimla, že náhled odkazu by nemusel ukázat fotku (obrázek byl zadaný jen jako cesta uvnitř webu), a opravila to na celou adresu.

## 6. Části 2 a 3

| Krok | Co se dělo | Čas |
|---|---|---|
| Galerie | 10 fotek v mřížce, prohlížení přes celou obrazovku, šipky, klávesnice, přejetí prstem | ~5 min |
| Oprava cache | Galerie na mobilu „nelistovala“ – viz zádrhele výše | ~2 min |
| Plánek a kontakt | Kreslený plánek se 6 body, karta místa s fotkou, demo formulář s poděkováním | ~8 min |

U plánku si Claude na simulovaném mobilu všiml, že čísla na plánku jsou na ťuknutí prstem moc malá, a na mobilu je zvětšil. To je přesně věc, kterou by člověk zjistil až v telefonu.

## 7. Dolaďování druhý den ráno

Druhý den jsem web proklikal na dalších zařízeních a dal Claudovi zpětnou vazbu – většinou jen screenshotem a jednou větou.

| Krok | Co se dělo | Čas |
|---|---|---|
| Kredity | Do patičky „Vytvořeno pomocí: Claude Opus 5.5 – kód · Google Gemini – ilustrační fotografie“ | ~3 min |
| Full HD | Fotka v galerii useknutá na menším monitoru – viz zádrhele výše | ~3 min |
| Náhled na Facebook | Plná adresa obrázku, aby se u odkazu ukázala fotka návsi | ~2 min |
| Galerie na mobilu | Celá obrazovka, přiblížení dvěma prsty, listování prstem, stažení dolů | ~6 min |
| **Celkem** | | **~15 min čisté práce** (i s mým testováním asi 35 min) |

> **Tip:** Než odkaz sdílíš na Facebooku, vlož ho do [Facebook Sharing Debuggeru](https://developers.facebook.com/tools/debug/). Uvidíš, jak bude náhled vypadat, a tlačítkem **Scrape Again** donutíš Facebook načíst novou verzi.

## 8. Jak s AI mluvit, aby to šlo rychle

Co se během projektu osvědčilo:
- **Screenshot + jedna věta** („Mobil nedobré, úprav. Fullscreen, dva prsty, listování…“) stačí. AI z obrázku pozná víc, než bych popsal.
- **Říct, kde a na čem** to nefunguje: „Chrome, Full HD“ nebo „Pixel na šířku“. Stejný web se na každém zařízení chová trochu jinak.
- **Potvrdit, když to funguje** („v pořádku na obou monitorech“). AI pak ví, že může jít dál, a ověření se zapíše.
- **Opravit, když AI něco domýšlí.** Claude si u jedné chyby domyslel, že mám ve Windows zvětšení 125 %. Opravil jsem to a do příručky šlo jen to, co opravdu víme.
- **Vědět, kdy přestat.** „Tohle jako ukázka bohatě stačí.“ Vylepšovat se dá donekonečna – ukázka má ukázat princip, ne být dokonalá.

## 8b. Kvíz „Znáte Vysočinu?“ (o pár dní později)

Nápad: „Přidat na web nějakou logickou hříčku nebo kvíz, data z Wikipedie, ať to trošku žije.“ Claude nabídl tři varianty (kvíz o Vysočině, kvíz o Klaudovu, posuvné puzzle z fotek), vybral jsem kvíz o Vysočině – a hned dopsal „víc otázek prosím“.

- Claude si **fakta nejdřív ověřil** – u Českého statistického úřadu, na Wikipedii, ČT24, Kudy z nudy a dalších – a teprve pak napsal **53 otázek** (kraj, příroda, UNESCO, města, osobnosti, energetika a sport).
- U každé otázky je **krátké vysvětlení a odkaz na zdroj**, takže se dá cokoli zkontrolovat.
- Otázky jsou **uložené přímo u webu** (soubor `kviz-data.js`), web se tedy na Wikipedii ani jinam za běhu neptá – žádné cizí služby, jak bylo v zadání.
- Hraje se 10 nebo 20 náhodných otázek, odpovědi se pokaždé zamíchají a prohlížeč si pamatuje rekord.
- Při kontrole Claude zjistil, že s osmou položkou v menu se na menších monitorech (kolem 900 px) menu zalamuje, a posunul hranici, odkdy se ukazuje celé menu místo tlačítka.

> **Poučení:** I „data z Wikipedie“ je dobré mít ověřená z víc míst a s odkazem. Kvíz s chybnou odpovědí by udělal víc škody než užitku.

## 8c. Návod „Domácí server s AI“

Nápad: „Koukni do deníku serveru – co takhle na Klaudov přidat návod a ukázku odsud? Samozřejmě žádné konkrétní adresy a údaje.“

- Claude prošel můj **Deník serveru** (výběr počítače, chladič, stěhování na nový server, monitoring, zálohy, nápady) a udělal z něj **obecný návod** – bez IP adres, domén, hesel, jmen účtů i obchodů.
- Na konci běží **živá ukázka Strojovny** – mého monitoringu – se smyšlenými daty. Hodnoty se samy mění a tlačítkem „Simulovat přehřátí“ si každý vyzkouší, jak přijde upozornění a pak „Vyřešeno“.
- Před nahráním Claude prohledal celý web na adresy, domény a jména a nic nenašel.
- **Čísla jsem si nakonec přeměřil.** Teploty v návodu („běžně 69 °C“) neseděly. AI mi dala příkaz na měření, ale ten četl **špatné čidlo** – čipovou sadu na desce (55 °C) místo procesoru. Až výpis všech čidel ukázal pravdu: procesor v klidu kolem 30 °C, po dvou minutách plné zátěže 74 °C. Opraveno v návodu, v PDF i v ukázce Strojovny.

> **Poučení:** Deník se vyplácí dvakrát – jednou při práci, podruhé jako hotový materiál na návod pro ostatní. A čísla z deníku si před zveřejněním ověř – i ta, která ti změřila AI.

## 8d. Druhý názor: Klaudov hodnotí dvě jiné AI

Kolegové nechali web rozebrat dvě jiné AI se stejným zadáním: „Rozeber to – jak to autor pojal, zásadní a hrubé chyby, pochopí to i laik?“ Výsledek je sám o sobě poučení.

- **První AI si to vymyslela.** Psala o databázi, cloudových službách, SMS bráně a stahování hlášení rozhlasu. Nic z toho v Klaudovu není, je to čistě statický web. Sama přiznala, že kód neviděla, a přesto ho sebejistě hodnotila.
- **Druhá AI opravdu četla kód** a její výhrady seděly. Kvíz poznával správnou odpověď jen podle toho, že je v seznamu první. Kontrolu dělala hlavně AI sama na sobě. Přístupnost (čitelnost pro slabozraké a čtečky obrazovky) nikdo neověřil. Generátor stránek chyběl v repozitáři.

**Co jsem podle toho opravil:**
- Každá otázka kvízu má teď správnou odpověď napsanou zvlášť. Otázku s chybou kvíz vynechá a napíše varování do konzole prohlížeče (F12).
- Claude prošel všech 9 stránek nástrojem **axe** na přístupnost: ztmavil okrový text, aby byl čitelný, srovnal pořadí nadpisů a upravil plánek pro čtečky obrazovky. Teď bez nálezů ve světlém i tmavém režimu.
- Do repozitáře přibyl generátor `nastroje/build.py`, ze kterého všechny stránky vznikají.

> **Poučení:** I hodnocení od AI je potřeba ověřit. Jedna četla kód, druhá jen hádala – a obě zněly stejně přesvědčivě.

## 8e. Jak poznat, že to opravdu funguje

Web, který hezky vypadá, ještě nemusí fungovat. AI navíc kontroluje hlavně sama sebe, a co přehlédla při psaní, často přehlédne i při kontrole. Proto to hlavní testuješ ty.

**Pár pojmů, ať se v tom vyznáš:**
- **HTML** je obsah stránky (texty, nadpisy, obrázky), **CSS** vzhled (barvy, písma, rozložení) a **JavaScript** chování (galerie, kvíz, formulář).
- **Repozitář** je složka projektu na GitHubu, i s celou historií. **Commit** je jedna uložená změna s popisem – jako zápis do deníku.

**Kontrolní seznam po každé změně:**
1. **Proklikej všechno sám** – každé tlačítko, odkaz, formulář, galerii. Nestačí, že tam je, musí dělat, co má.
2. **Zkus to jinde** – mobil na výšku i na šířku, jiný prohlížeč, tmavý režim.
3. **Otevři konzoli** (F12 → Console). Červené řádky znamenají chybu – pošli screenshot AI.
4. **Ověř fakta** – data, čísla a jména v textu. AI umí napsat nesmysl velmi věrohodně.
5. **Nech to zkontrolovat druhou AI**, nejlépe s odkazem na kód. Co najde, ale taky ověř (viz 8d).
6. **Nech AI spustit kontrolu přístupnosti** (axe nebo Lighthouse v Chrome: F12 → Lighthouse).

**Když něco rozbije a nevíš co:** GitHub si pamatuje každou verzi. V repozitáři otevři **Commits**, najdi poslední verzi, která fungovala, a řekni AI: „Vrať web do stavu z commitu …“ Nebo si starý soubor stáhneš a nahraješ zpátky sám.

**Oprávnění pro AI:** aplikaci Claude na GitHubu povol **jen jeden konkrétní repozitář**, ne všechny. Hesla, klíče a přístupové údaje nikdy nepatří do repozitáře – veřejný repozitář vidí celý svět.

**Ukázka není ostrý provoz.** Klaudov je ukázka: formulář nic neodesílá, Strojovna ukazuje smyšlená čísla. Skutečný web obce nebo firmy potřebuje víc – opravdové odesílání zpráv, zálohy, někoho, kdo ho bude udržovat, a ideálně kontrolu od člověka, který kódu rozumí.

## 8f. Když AI nemůže nahrávat

Jednoho dne GitHub začal Claudovi odmítat nahrávání, přestože všechna oprávnění byla správně. Nejspíš si konverzace držela staré přístupy. Řešení bylo jednoduché: Claude poslal soubory a já je nahrál sám přes **Add file → Upload files**.

- **Na počítači** stačí rozbalit ZIP a přetáhnout celý obsah složky do okna prohlížeče – složky se nahrají i se strukturou.
- **Na mobilu** to nedoporučuju: ZIP nerozbalíš a soubory do podsložek musíš nahrávat po jednom.

> **Poučení:** Když AI nedosáhne, nahraješ to sám za tři minuty. Nic se tím nerozbije.

## 9. Zápis do deníku – co je hotové a co by šlo dál

**Hotovo (první verze):**
- 9 stránek: úvod, aktuality, kalendář akcí, galerie, historie, místa a plánek, kvíz, kontakt a návod Domácí server s AI,
- tmavý režim, mobil i počítač, písma uložená u webu, žádné cizí služby, cookies ani analytika,
- 10 fotek z Gemini ve formátu WebP a náhled pro sdílení na Facebooku,
- web zveřejněný zdarma na GitHub Pages; každou změnu nahrává Claude přímo do repozitáře.

**Co by šlo dál:**
- **Aktuality a akce v jednom souboru** (třeba tabulka nebo JSON), aby je šlo přidávat bez sahání do HTML,
- **vlastní doména** (např. `klaudov.mojedomena.cz`) místo adresy na github.io,
- **stránka 404** ve stylu vsi („Tady v Klaudově nic není, vraťte se na náves“),
- **anglická verze** pro ukázku, jak AI zvládá překlad celého webu,
- **kontrola rychlosti** (Lighthouse v Chrome) a zápis výsledků – přístupnost je už prověřená (viz 8d),
- **skutečný formulář** přes službu typu Formspree – až u opravdového webu, ne u ukázky.

**Hlavní poučení pro příručku:**
1. Zadání napiš najednou a i s tím, co nechceš.
2. Nech AI pracovat po částech a po každé části něco vyzkoušej sám, nejlépe na mobilu.
3. Účty a přístupy (GitHub, hosting) připrav předem, jinak spolknou čtvrtinu času.
4. Když změna na webu „nefunguje“, nejdřív vyluč starou kopii v prohlížeči.
5. Testuj na více zařízeních – mobil na výšku i na šířku, menší i větší monitor.
6. Chybu ukaž screenshotem. Je to rychlejší a přesnější než popis.
7. Nevěř tomu, že to funguje, jen proto, že to hezky vypadá – ani když to tvrdí AI (viz 8e).

## 10. Závěr

| | |
|---|---|
| Začátek | 3. 12. 2026, 16:05 – první zpráva se zadáním |
| Web poprvé na internetu | 16:38 |
| První verze hotová | 16:50 – všechny tři části i zápis |
| Dolaďování | 4. 12. ráno, asi 15 minut čisté práce |
| **Celkový čas** | **45 minut** první verze (bez odbočky do Cloudflare asi 40) **+ 15 minut** dolaďování |
| Napsaný kód | 0 řádků – všechno napsal Claude |
| Moje práce | zadání, výběr názvu, vygenerování 10 fotek, založení GitHubu, 3 kliknutí v nastavení, testování na mobilu i monitorech, screenshoty chyb |
| Náklady | Jde to i za 0 Kč – viz „Jde to zadarmo?“ níže |

### Jde to zadarmo?

**Ano.** Claude i Gemini mají bezplatné verze a GitHub Pages je zdarma. Háček je v limitech: AI v bezplatné verzi zpracuje jen omezené množství textu (tzv. **tokenů**, zjednodušeně kousků textu), a když dojdou, musíš chvíli počkat na obnovení. Bezplatná verze navíc nemusí mít všechny funkce.

V praxi to znamená:
- **Zdarma:** stejný web zvládneš, jen ho nejspíš rozložíš do více dní a práce se občas zastaví na limitu. Hodí se psát zadání stručně a pracovat po menších částech.
- **S předplatným:** limity jsou mnohem větší, takže celý web vznikne v jednom zátahu, jako tady za 45 minut.

Pro první pokus klidně začni zdarma. Předplatné dává smysl, až tě to chytne.

Za 45 minut vznikl web, který by dřív znamenal objednávku u webaře. Neumím programovat a nemusel jsem. Musel jsem ale vědět, **co chci**, říct to najednou, **kontrolovat výsledek** po každém kroku a připravit účty, kam AI sama nedosáhne. To je podle mě jádro vibecodingu.

A ještě jedna věc, kterou mi připomněla „konkurenční“ AI: vibecoding snižuje laťku pro vstup, ale **odpovědnost za výsledek nesnímá**. Kód psala AI, ale za web ručím já.

---

## Příloha: původní zadání

Tohle je první zpráva, kterou celý projekt začal. Můžeš ji použít jako šablonu pro vlastní web.

```
Ahoj! Nejsem programátor. Chci s tvou pomocí udělat ukázkový web
vymyšlené české vesnice. Bude to příklad do mé příručky vibecodingu
a ukázka na Facebook. Tykej mi, piš česky a vysvětluj jednoduše.

O PROJEKTU
- Vesnice je smyšlená. Název navrhni (3 možnosti, česky znějící,
  nesmí existovat skutečná obec stejného jména) nebo použiju: [název]
- Malá ves kolem 150 obyvatel, Vysočina, řeka, kaple, náves, lesy.
  Vymysli krátkou, uvěřitelnou historii (bez skutečných osob a rodů).
- Na každé stránce nenápadně, ale jasně: „Smyšlená ves – ukázkový web
  vytvořený s pomocí AI.“ Žádná skutečná jména, adresy, telefony.

CO MÁ WEB UMĚT (první verze)
- Úvodní velká fotka s názvem vsi a jednou větou o ní.
- Aktuality (3 vymyšlené zprávy) a kalendář akcí (4 akce během roku).
- Jedna fotogalerie (8–10 fotek) s prohlížením přes celou obrazovku,
  na mobilu přejetím prstem.
- Historie a zajímavá místa (kaple, mlýn, vyhlídka…).
- Kreslený plánek vsi jako SVG (žádná skutečná mapa), body
  zajímavých míst jde rozkliknout.
- Kontaktní formulář. Je to ukázka, takže nic neodesílá: po odeslání
  ukáže poděkování a větu, že jde o demo.
- Patička: smyšlená ves, vytvořeno s AI, rok.
- NECHCI: SMS, správu s přihlášením, databázi, cookie lištu, analytiku.

VZHLED
- Klidný, venkovský, moderní: přírodní barvy, hodně vzduchu, čitelné
  písmo, žádné přeplácání a žádné „AI“ efekty.
- Nejdřív mobil, pak počítač. Funguje i tmavý režim.
- Písma uložená přímo u webu, žádné cizí služby.

FOTKY
Obrázky generovat neumíš, tak mi napiš zadání (prompty) pro generátor
obrázků: úvodní fotka + 8–10 fotek do galerie. Styl: realistická
fotografie, přirozené světlo, různá roční období, stejná ves
(stejná kaple, stejné domy), žádní lidé v detailu, žádné texty
ani loga. Řekni mi i rozměry a jak je pojmenovat.

TECHNIKA
- Jen statický web, který nahraju do veřejného repozitáře na GitHubu
  a zveřejním přes Cloudflare Pages (případně GitHub Pages).
  Připrav i README s popisem projektu a postup krok za krokem.

JAK BUDEME PRACOVAT
1. Nejdřív návrh: názvy vsi, krátká historie, seznam stránek a texty
   k fotkám. Počkej na moje OK.
2. Pak prompty na fotky. Já je vygeneruju a nahraju ti je.
3. Pak hotový web po částech. Po každé části něco vyzkouším.
4. Vždy posílej kompletní soubory, ne kousky kódu.
5. Na konci krátký zápis do deníku: co je hotové a co by šlo dál.

Začni otázkami, které potřebuješ, a pak návrhem.
```
