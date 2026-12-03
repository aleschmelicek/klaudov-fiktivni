# Klaudov – ukázkový web smyšlené vsi

**Klaudov je smyšlená ves.** Tento web je ukázka vytvořená s pomocí AI (vibecoding) do příručky a pro Facebook. Všechna jména, místa, události i fotografie jsou vymyšlené. Fotky vygeneroval Google Gemini, kód a texty napsal Claude.

## Co web umí

- úvodní stránku s velkou fotkou, aktualitami a nejbližší akcí,
- aktuality a kalendář akcí (proběhlé akce se samy označí),
- historii vsi s časovou osou,
- tmavý režim (podle systému nebo tlačítkem),
- dobře se ovládá na mobilu i na počítači.

*Připravujeme:* fotogalerii, kreslený plánek vsi a ukázkový kontaktní formulář.

Web je **čistě statický**: jen HTML, CSS a trochu JavaScriptu. Nemá databázi, přihlašování, cookies ani analytiku a nevolá žádné cizí služby. Písma jsou uložená přímo u webu.

## Složky

```
index.html, aktuality.html, akce.html, galerie.html,
historie.html, mista.html, kontakt.html   – stránky
favicon.svg                                 – ikonka v záložce
assets/css/style.css                        – vzhled (barvy, písmo, tmavý režim)
assets/js/main.js                           – menu, tmavý režim, kalendář
assets/fonts/                               – písma Lora a Source Sans 3 (licence OFL)
assets/img/                                 – fotky ve formátu WebP
```

## Jak si web vyzkoušet na počítači

Stáhni repozitář (**Code → Download ZIP**), rozbal ho a dvakrát klikni na `index.html`. Web se otevře v prohlížeči.

## Jak web zveřejnit (GitHub + Cloudflare Pages)

### 1. Kód na GitHubu
Kód je v repozitáři [aleschmelicek/klaudov-fiktivni](https://github.com/aleschmelicek/klaudov-fiktivni). Nahrává ho tam přímo Claude, ručně se nic kopírovat nemusí.

Kdo si chce udělat vlastní kopii: vpravo nahoře klikne na **Fork**, nebo stáhne ZIP (**Code → Download ZIP**) a obsah nahraje do svého repozitáře přes **Add file → Upload files**.

### 2. Zveřejnění přes Cloudflare Pages
1. Přihlas se na [dash.cloudflare.com](https://dash.cloudflare.com).
2. V levém menu otevři **Workers & Pages** a zvol **Create → Pages → Connect to Git**.
3. Propoj svůj GitHub účet a vyber repozitář `klaudov-fiktivni`.
4. V nastavení buildu:
   - **Framework preset:** `None`
   - **Build command:** nech prázdné
   - **Build output directory:** `/`
5. Klikni na **Save and Deploy**. Za chvíli bude web na adrese typu `https://klaudov-fiktivni.pages.dev`. Název projektu (a tím i adresu) si můžeš před nasazením změnit, třeba na `klaudov`.

Názvy tlačítek v Cloudflare se občas mění. Kdyby něco nesedělo, hledej volbu typu „Pages“ a „Import from Git“.

### 3. Úpravy
Každá změna nahraná do repozitáře se do minuty sama objeví na webu – Cloudflare si ji vezme z GitHubu.

## Licence

- Kód a texty: volně k použití jako inspirace.
- Písma Lora a Source Sans 3: SIL Open Font License 1.1 (viz `assets/fonts/`).
