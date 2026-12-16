# Optima Fastighetsskötare KSS

Utbildningsmaterial för Fastighetsskötare KSS: examensdelar med lektionsmaterial samt serviceschema, årsservice-checklista och servicedagbok per maskin. Sidorna publiceras med GitHub Pages och följer Optimas grafiska manual (2022, uppdaterad maj 2023).

## Filer

| Fil | Innehåll |
|---|---|
| `src/site.toml` | Innehållet i alla kort på översiktssidorna (rubriker, texter, länkar, ordning) |
| `src/layout.html` | Gemensam sidmall för översiktssidorna: CSS, logotyp, sidhuvud, sidfot |
| `src/maskin.html` | Gemensam mall för maskinsidorna: CSS, logotyp och siluett |
| `src/maskiner/*.toml` | En datafil per maskin: tekniska data, kolumner, rader med kryss, texter. Filnamnet blir sidans namn |
| `build.py` | Bygger alla HTML-sidor från `src/`. Se **Bygga webbplatsen** |
| `.githooks/pre-commit` | Kör `build.py --check` före varje commit |
| `index.html` | Startsida med ett kort per huvuddel (Examensdelar, Servicescheman). Byggd |
| `examensdelar.html` | Översikt med ett kort per examensdel. Byggd |
| `servicescheman.html` | Översikt med ett kort per maskintyp. Byggd |
| `alla-servicescheman.html` | Alla färdiga scheman efter varandra, i kortens ordning. Knappen "Skriv ut alla servicescheman" på startsidan öppnar den med `#skriv-ut`, då startar utskriften direkt. Styrs av `[startsida.utskrift]` i `site.toml`. Byggd |
| `stihl-fs91.html` | STIHL FS 91 (röjsåg/trimmer, fyrtakt). Byggd |
| `husqvarna-r214tc.html` | Husqvarna R 214TC (åkgräsklippare). Byggd |
| `husqvarna-125b.html` | Husqvarna 125B (lövblås, tvåtakt). Byggd |
| `husqvarna-325ilk.html` | Husqvarna 325iLK + TAB850 (batteritrimmer). Byggd |
| `stihl-ms201.html` | STIHL MS 201 C-M (motorsåg, tvåtakt). Byggd |
| `husqvarna-343fr.html` | Husqvarna 343FR (röjsåg, tvåtakt). Byggd |
| `norcar-a7236.html` | Norcar a7236 (minilastare, diesel). Byggd |
| `stiga-park220.html` | Stiga Park 220 (sittgräsklippare, B&S-motor). Byggd |
| `honda-gcv145.html` | Gräsklippare med Honda GCV145-motor (fyrtakt). Byggd |
| `honda-hrb475c.html` | Honda HRB 475C (manuell gräsklippare, GCV 135-motor). Byggd |
| `.nojekyll` | Talar om för GitHub Pages att filerna ska serveras som de är |
| `dokument/` | Lokal mapp för manualer, bruksanvisningar (PDF) och `referenser.md` med länkar och förteckning över manualer per maskin. Laddas inte upp |
| `.gitignore` | Håller `dokument/` och utskrifts-PDF:er utanför repot |

Alla sidor ligger i rotmappen och länkar till varandra med relativa länkar. Ändra inte filnamn utan att uppdatera länkarna. Maskinfilernas länk "Alla scheman" går till `servicescheman.html`.

## Bygga webbplatsen

Alla HTML-filer byggs från `src/` och ska aldrig redigeras för hand.

1. Ändra kort i `src/site.toml`, en maskin i `src/maskiner/<maskin>.toml` eller mallarna `src/layout.html` och `src/maskin.html`.
2. Kör `python3 build.py`. Det behövs bara Python 3.11 eller senare, inga paket.
3. Har en maskinsida ändrats: kör `python3 build.py --print` (se **Utskriftskontroll**).
4. Committa både `src/` och de byggda filerna. GitHub Pages serverar de byggda filerna som de är.

`python3 build.py --check` skriver ingenting. Det felar om en byggd sida inte stämmer med `src/`, om en HTML-fil i roten inte byggs från `src/`, om en intern länk är trasig eller om sidfotens adress (`adress` i `site.toml`) saknas. Kontrollen körs automatiskt före varje commit när hooken är aktiverad:

```
git config core.hooksPath .githooks
```

Korten numreras automatiskt i den ordning de står i `site.toml`. Ett kort utan `fil` blir gråtonat (`card todo`).

### Datafil för en maskin

```toml
rubrik = "Norcar minilastare"    # stor rubrik på alla tre sidorna: märke + maskintyp, unik och kort (högst cirka 26 tecken)
namn = "Norcar a7236"            # sidhuvud och <title>
modell = "Norcar a7236"          # fältet "Märke och modell"; tomt = skrivlinje
sakerhet = "Stäng av ..."        # stycket under 02 Säkerhet
intervall = "<strong>Intervall:</strong> ..."   # orange ruta på sida 1
egen_service = ["...", "..."]    # sida 2, tabell 01
verkstad_rubrik = "Utförs av serviceverkstad"   # sida 2, tabell 02 (valfri)
verkstad_kolumn = "Serviceåtgärd (auktoriserad Norcar-serviceverkstad)"
verkstad = ["...", "..."]
notis_sida2 = "<strong>Motorolja:</strong> ..." # valfri orange ruta på sida 2
dagbok_text = "Spara servicedagboken ..."

[[tekniska_data]]                # högst fem; utelämna för generella scheman
rubrik = "Motor"
text = "Kubota V1505, diesel<br>1498 cm³, 26,5 kW"

[[kolumner]]                     # intervallkolumnerna på sida 1
text = "Dagligen"
bredd = "17mm"                   # valfri

[[rader]]
text = "<b>Motorolja</b> – kontrollera nivån"
kryss = ["x", "", "", ""]        # en per kolumn: "x" = åtgärd, "vb" = vid behov, "" = tom

[smorjpunkter]                   # valfri: ger en sida 4 med bild på smörjpunkterna
bild = "bilder/norcar-a7236-smorjpunkter.png"   # under src/, bäddas in i HTML-filen
alt = "Ritning av ..."
text = "Smörj alla punkter ..."
punkter = ["...", "..."]         # numrerad lista, samma nummer som i bilden
notis = "<strong>När:</strong> ..."
```

Enkla fält måste stå före den första `[[...]]`-tabellen, annars hamnar de i tabellen.

## Publicera

1. Lägg filerna i repots rot.
2. Settings → Pages → Deploy from a branch → `main` / `(root)`.
3. Sidan nås på `https://<användare>.github.io/<repo>/`.

## Lägga till en ny maskin

1. Kopiera den datafil i `src/maskiner/` som liknar maskinen mest (motor, hjul, trimmer).
2. Döp filen med små bokstäver och bindestreck: `tillverkare-modell.toml`. Sidan blir `tillverkare-modell.html`.
3. Byt ut innehållet enligt **Innehållsregler** nedan.
4. Ge kortet i `src/site.toml` `fil`, `underrad` och `text` (se **Översikten över servicescheman**).
5. Kör `python3 build.py --print`.

## Ersätta en maskin eller manual

Skriv över datafilen med samma filnamn, så fortsätter länkarna att fungera. Byt `rubrik`, `namn` och `modell` och kortet i `src/site.toml`, kör sedan `python3 build.py --print`. Ta bort en maskin genom att radera datafilen, den byggda HTML-filen och kortets `fil`.

## Innehållsregler

Dessa regler gäller varje ny maskin och gör att schemana blir jämförbara.

**Källa**
- Intervall och värden hämtas ur tillverkarens bruksanvisning, aldrig ur minnet.
- Läs kolumnerna i serviceschemat från en bild av sidan. Textutdrag från PDF tappar ofta kolumnplaceringen.
- Kontrollera motortypen (tvåtakt eller fyrtakt) innan något om ventiler, oljebyte eller bränsleblandning skrivs. Tvåtakt har inga ventiler och inget separat motoroljebyte. Fyrtakt med blandningssmörjning (till exempel STIHL FS 91) har ventiler men ingen separat motorolja.
- Ta bara med poster som gäller just den modellen. Utelämna det som manualen markerar för andra modeller, till exempel AWD, lampor eller uppsamlare.

**Egen service och återförsäljare ska vara åtskilda**
- Sida 1 visar bara det användaren kan göra själv.
- Åtgärder som manualen hänvisar till återförsäljare eller serviceverkstad samlas i en egen tabell på sida 2 (rubrik "Utförs av återförsäljare" eller "Utförs av serviceverkstad").
- Sida 1 ska ha en rad i intervallrutan som hänvisar till sida 2.

### Datafil för ett aggregat

Ett aggregat (redskap till en maskin, till exempel slaghack eller snöblad) har en egen datafil i `src/aggregat/<tillverkare-namn>.toml`. Det blir en A4-sida sist i maskinens schema, efter sidan med smörjpunkter. Sidan har tekniska data, tabellen "01 Kontroller" och "02 Smörjpunkter" med bild och numrerad lista.

```toml
maskin = "norcar-a7236"          # maskinens datafil utan .toml
ordning = 1                      # ordning bland maskinens aggregat
rubrik = "Norcar snöblad 140"    # unik, kort rubrik
namn = "Snöblad 140 cm"
modell = "Norcar snöblad 140 cm, nr 8000262"
notis = "<strong>Källa:</strong> ..."           # orange ruta: källa och förbehåll

[[tekniska_data]]                # högst fem
[[kolumner]]                     # t.ex. Före användning, Efter användning, Före säsongen
[[rader]]                        # text och kryss som för maskiner

[smorjpunkter]
bild = "bilder/aggregat-norcar-snoblad.svg"     # SVG eller PNG under src/, bäddas in
alt = "..."
text = "..."
punkter = ["...", "..."]
```

**Sidstruktur** (tre A4-sidor, fyra med `[smorjpunkter]`)

| Sida | Innehåll |
|---|---|
| 1 | Sidhuvud "SERVICESCHEMA // modell", rubrik (`rubrik`), fält (märke/modell, serienummer, maskinnummer, ansvarig), ruta med tekniska data, tabell "01 Regelbundet underhåll", "02 Säkerhet" med intervallruta |
| 2 | Sidhuvud "ÅRSSERVICE – CHECKLISTA // modell", rubrik, fält för datum, drifttimmar och utförd av, tabell "01 Egen service", tabell "02 Utförs av återförsäljare/serviceverkstad", ruta för olja eller smörjning, utbytta delar, maskinens skick, signatur och nästa service |
| 3 | Sidhuvud "SERVICEDAGBOK // modell", rubrik, tabell med fem kolumner (datum/år, drifttimmar, utförd service och utbytta delar, anmärkningar/nästa service, signatur) och övriga anteckningar |
| 4 | Valfri. Sidhuvud "SMÖRJPUNKTER // modell", rubrik, bild från bruksanvisningen med numrerad lista |
| 5– | En sida per aggregat i `src/aggregat/` (sidhuvud "AGGREGAT // modell") |

**Kolumner i tabellen på sida 1** följer manualens intervall. Använd manualens egna indelning, till exempel:
- Handhållna maskiner: före arbete/tankning, efter arbetet, vecka, månad, år, vid behov.
- Åkmaskiner: före användning, första service (50 h), var 100:e timme.

Markera en åtgärd med `"x"` i radens `kryss` (blir en grön ruta). Manualens "vid behov" i en intervallkolumn skrivs `"vb"` och visas som "v.b."; förklara förkortningen i intervallrutan. I checklistan på sida 2 blir det tomma kryssrutor automatiskt.

**Tekniska data** (rutan `.tech`, högst fem fält): motor, olja, tändstift, transmission/ventilspel, bränsle eller batteri. Använd värden från bruksanvisningens kapitel Tekniska data.

## Grafisk profil

Allt ligger inbäddat i varje fil, ingen extern CSS behövs.

| Token | Värde | Användning |
|---|---|---|
| `--green` | `#AABA38` | Accent, markeringar, sidfotens stapel |
| `--orange` | `#DF9231` | Hover och varningsruta |
| `--grey` | `#4C4C4E` | Text, tabellhuvud, rubriker |
| `--tint` | `#f3f6e3` | Jämna tabellrader |
| `--line` | `#d4d5d6` | Linjer |
| Varningsruta | `#fcf2e6` | Bakgrund för `.note` |

**Typsnitt:** Roboto (brödtext) och Roboto Condensed Bold (rubriker, versaler) via Google Fonts. Om typsnitten inte kan laddas används Arial.

**Rubriker:** H1 är versaler med `//` i grönt före. H2 har ett grönt nummer (`01`, `02`) före rubriken.

**Logotyp och siluett** finns som två `<symbol>`-element (`#optima-logo` och `#optima-sil`), hämtade som vektorer ur den grafiska manualen. De ligger i `src/layout.html` och `src/maskin.html` och bäddas in i varje byggd fil. Använd dem så här:

```html
<svg class="logo" viewBox="0 0 192.8 70.8" role="img" aria-label="Optima"><use href="#optima-logo"/></svg>
<svg aria-hidden="true"><use href="#optima-sil" width="100%" height="100%"/></svg>
```

Ändra inte logotypens proportioner eller färger. Använd inte logotypen i andra färger än manualens.

**Sidfot** (samma på alla sidor):

```
Optima Service & underhåll // Fastighetsskötsel   |  1 / 3  |  Optima Åminnevägen 2A Nykarleby · www.optimaedu.fi
```

Adressen står på ett ställe, `adress` i `src/site.toml`. Ändra den där och kör `python3 build.py`.

## Viktiga klasser

| Klass | Används till |
|---|---|
| `.sheet` | En A4-sida. Tre per fil. Den sista får `.journal` (dagboken) |
| `.top` | Sidhuvud med logotyp och maskinnamn (`.ctx`) |
| `table.svc` | Underhållstabellen på sida 1 |
| `table.cl` | Checklistetabellerna på sida 2 |
| `td.c`, `th.c` | Centrerade kolumner (kryss och kryssrutor) |
| `.tech` | Rutan med tekniska data |
| `.note` | Orange ruta för intervall och oljeinformation |
| `.deco` | Siluetten ovanför sidfoten |
| `.foot` | Sidfoten |

## Utskriftskontroll

Sidorna är gjorda för att skrivas ut på A4 med 12 mm marginal (`@page{size:A4;margin:12mm}`). I utskrift har varje `.sheet` fast höjd 269 mm. Om innehållet blir för långt hamnar sidfoten på nästa sida.

Så här kontrollerar du:
1. Kör `python3 build.py --print`. Den skriver ut varje maskinsida till PDF med chromium och kontrollerar att det blir exakt tre sidor (fyra med `[smorjpunkter]`) och att sidfoten syns på varje sida. Kräver `chromium` och `poppler-utils`.
2. Utan verktygen: skriv ut sidan till PDF (Ctrl+P, A4, marginal Standard, bakgrundsgrafik på) och kontrollera samma sak.
3. Om en sida är för full: slå ihop rader, korta åtgärdstexter eller flytta tekniska data. Ändra inte typstorlek eller marginaler.

Praktisk gräns: runt 15 rader i tabellen på sida 1 tillsammans med ruta för tekniska data och säkerhetsavsnitt, eller runt 18 rader i de två tabellerna på sida 2.

## Sidstruktur för webbplatsen

```
index.html               Startsida: 01 Examensdelar, 02 Servicescheman
├── examensdelar.html    Ett kort per examensdel
└── servicescheman.html  Ett kort per maskintyp
    └── <maskin>.html    Schema för en maskin (tre A4-sidor)
```

Översiktssidorna har en länk "← Startsida" (`a.crumb`) överst. Maskinsidorna har länken "← Alla scheman" till `servicescheman.html`. Startsidan och `examensdelar.html` har sidfoten `Optima Fastighetsskötare KSS // Utbildning`. Servicesidorna har `Optima Service & underhåll // Fastighetsskötsel`. Adressen är densamma överallt.

Nya huvuddelar (till exempel Säkerhet) läggs till som nytt kort på startsidan och en egen översiktssida.

## Examensdelar

`examensdelar.html` har ett kort per examensdel, med samma kortformat som servicescheman. En examensdel utan material får ett gråtonat kort (`card todo`). Sidan visar först en punktlista "Vad gör en fastighetsskötare?" (`[examensdelar.info]` i `src/site.toml`) och sedan korten i två grupper: obligatoriska och valbara examensdelar. Namn och kompetenspoäng kommer från examensgrunden OPH-6473-2025 (ePerusteet). När en examensdel får material: lägg till `fil` och `underrad = "Obligatorisk · 30 kp"` på kortet. Långa ord i rubriker får mjuk avstavning med `&shy;`.

## Översikten över servicescheman

`servicescheman.html` visar alla maskintyper som används i utbildningen (Fastighetsskötare KSS), uppdelade i tre grupper: `01 Grönytor`, `02 Fastighet och terräng` och `03 Verkstad`. Korten är numrerade löpande över hela sidan (`01`–`14`).

Korten skrivs i `src/site.toml`, inte i HTML. En maskintyp som har schema har ett länkat kort. Rubriken är maskintypen och raden under är modellen:

```toml
[[servicescheman.grupper.kort]]
rubrik = "Minilastare"
underrad = "Tillverkare Modell"
text = "Kort beskrivning med enkla ord. Korta meningar."
fil = "tillverkare-modell.html"
```

En maskintyp som saknar schema har bara `rubrik`. Den blir ett gråtonat kort med texten "Schema saknas ännu". Lägg till `text` om kortet ska ha en annan förklaring.

När ett schema blir klart fyller du i kortet på samma plats. En ny maskintyp läggs sist i rätt grupp. Numren räknas om automatiskt när du kör `python3 build.py`. STIHL FS 91 används både som trimmer och röjsåg, så två kort länkar till samma fil.

**Språk på startsidan och översiktssidorna:** Studerande har stort behov av stöd. Skriv kort och enkelt, en sak per mening. Undvik syftningar som kan missförstås (till exempel "tillverkarens" när flera tillverkare avses).

## Underhåll av dokumentet

- Skriv "Uppdaterad: <datum>" i commit-meddelandet när ett schema ändras, så syns det vilken manualversion det bygger på.
- Anteckna bruksanvisningens dokumentnummer eller utgåva i commit-meddelandet. Exempel: Husqvarna R 214TC bygger på bruksanvisning 1686-006, 13.10.2025. STIHL FS 91 bygger på 0458-426-9101-A. Norcar a7236 bygger på bruksanvisning 8000461, utgåva 06/2017 (finska). Husqvarna 125B bygger på bruksanvisning 214-015, 10.06.2026. Husqvarna 325iLK bygger på 785-012, 24.11.2026. STIHL MS 201 C-M bygger på 0458-598-9121-C. Husqvarna 343FR bygger på bruksanvisningen 2010-04.
