# Klaudov – ukázkový web smyšlené vsi

**Klaudov je smyšlená ves.** Tento web je ukázka vytvořená s pomocí AI (vibecoding) do příručky a pro Facebook. Všechna jména, místa, události i fotografie jsou vymyšlené. 

**Připravil:** Aleš Chmelíček s pomocí AI – Claude Opus 5.5 (kód) · Google Gemini (ilustrační fotografie)

## 📄 Příručka ke stažení

**[Vibecoding pro začátečníky (PDF, 5 stran)](Vibecoding-pro-zacatecniky.pdf)** – jak si s AI udělat vlastní aplikaci nebo web, i když neumíš programovat. Obsahuje šablonu prvního zadání, dobré návyky, postup pro web, co otestovat a na poslední straně tuhle ukázku: web vesnice za 45 minut.

Podrobný zápis, jak Klaudov vznikal, je v [PRIRUCKA.md](PRIRUCKA.md).

## Co web umí

- úvodní stránku s velkou fotkou, aktualitami a nejbližší akcí,
- aktuality a kalendář akcí (proběhlé akce se samy označí),
- historii vsi s časovou osou,
- fotogalerii s prohlížením přes celou obrazovku (na mobilu přejetí prstem, přiblížení dvěma prsty, stažení dolů; na počítači šipky, klávesnice a kolečko myši),
- tmavý režim (podle systému nebo tlačítkem),
- dobře se ovládá na mobilu i na počítači.

- kreslený plánek vsi (SVG, žádná skutečná mapa) se 6 rozklikávacími místy,
- ukázkový kontaktní formulář, který nic neodesílá – jen poděkuje a řekne, že jde o demo.

Web je **čistě statický**: jen HTML, CSS a trochu JavaScriptu. Nemá databázi, přihlašování, cookies ani analytiku a nevolá žádné cizí služby. Písma jsou uložená přímo u webu.

## Složky

```
index.html, aktuality.html, akce.html, galerie.html,
historie.html, mista.html, kontakt.html   – stránky
PRIRUCKA.md                                 – zápis, jak web vznikal (do příručky vibecodingu)
Vibecoding-pro-zacatecniky.pdf              – příručka ke stažení
favicon.svg                                 – ikonka v záložce
assets/css/style.css                        – vzhled (barvy, písmo, tmavý režim)
assets/js/main.js                           – menu, tmavý režim, kalendář
assets/fonts/                               – písma Lora a Source Sans 3 (licence OFL)
assets/img/                                 – fotky ve formátu WebP
```

## Jak si web vyzkoušet na počítači

Stáhni repozitář (**Code → Download ZIP**), rozbal ho a dvakrát klikni na `index.html`. Web se otevře v prohlížeči.

## Jak web zveřejnit (GitHub Pages)

Web běží na adrese **https://aleschmelicek.github.io/klaudov-fiktivni/**.

Jak se to nastavuje:
1. V repozitáři otevři **Settings → Pages**.
2. U **Source** zvol **Deploy from a branch**.
3. Vyber branch **main** a složku **/ (root)**, pak klikni na **Save**.
4. Za minutu nebo dvě je web venku. Adresa se ukáže nahoře na stejné stránce.

Soubor `.nojekyll` říká GitHubu, ať web zobrazí přesně tak, jak je, a nic na něm neupravuje.

Každá změna nahraná do větve `main` se na webu sama objeví do pár minut.

## Licence

- Kód a texty: volně k použití jako inspirace.
- Písma Lora a Source Sans 3: SIL Open Font License 1.1 (viz `assets/fonts/`).
