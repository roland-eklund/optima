# Optima servicescheman

Serviceschema, årsservice-checklista och servicedagbok per maskin. Sidorna publiceras med GitHub Pages och följer Optimas grafiska manual (2022, uppdaterad maj 2023).

## Filer

| Fil | Innehåll |
|---|---|
| `index.html` | Startsida med ett kort per maskin |
| `motorsag.html` | Motorsåg (generell tvåtaktsmotorsåg) |
| `stihl-fs91.html` | STIHL FS 91 (röjsåg/trimmer, fyrtakt) |
| `husqvarna-r214tc.html` | Husqvarna R 214TC (åkgräsklippare) |
| `.nojekyll` | Talar om för GitHub Pages att filerna ska serveras som de är |
| `.gitignore` | Håller `manualer/` (tillverkarnas PDF:er) och utskrifts-PDF:er utanför repot |

Alla filer ligger i samma mapp och länkar till varandra med relativa länkar. Ändra inte filnamn utan att uppdatera länken i `index.html`.

## Publicera

1. Lägg filerna i repots rot.
2. Settings → Pages → Deploy from a branch → `main` / `(root)`.
3. Sidan nås på `https://<användare>.github.io/<repo>/`.

## Lägga till en ny maskin

1. Kopiera en befintlig maskinfil som utgångspunkt. Välj den som liknar maskinen mest (motor, hjul, trimmer).
2. Döp filen med små bokstäver och bindestreck: `tillverkare-modell.html`.
3. Byt ut innehållet enligt **Innehållsregler** nedan.
4. Lägg till ett kort i `index.html` (se **Startsidan**).
5. Skriv ut sidorna till PDF och kontrollera **Utskriftskontroll**.

## Ersätta en maskin eller manual

Skriv över maskinfilen med samma filnamn, så fortsätter länkarna att fungera. Byt namn eller modell i `<title>`, rubriken, sidhuvudet (`.ctx`), fältet "Märke och modell" och kortet i `index.html`. Ta bort en maskin genom att radera filen och dess kort.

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

**Sidstruktur** (tre A4-sidor)

| Sida | Innehåll |
|---|---|
| 1 | Rubrik, fält (märke/modell, serienummer, maskinnummer, ansvarig), ruta med tekniska data, tabell "01 Regelbundet underhåll", "02 Säkerhet" med intervallruta |
| 2 | "Årsservice – checklista": fält för datum, drifttimmar och utförd av, tabell "01 Egen service", tabell "02 Utförs av återförsäljare/serviceverkstad", ruta för olja eller smörjning, utbytta delar, maskinens skick, signatur och nästa service |
| 3 | "Servicedagbok – Årsservice": tabell med fem kolumner (datum/år, drifttimmar, utförd service och utbytta delar, anmärkningar/nästa service, signatur) och övriga anteckningar |

**Kolumner i tabellen på sida 1** följer manualens intervall. Använd manualens egna indelning, till exempel:
- Handhållna maskiner: före arbete/tankning, efter arbetet, vecka, månad, år, vid behov.
- Åkmaskiner: före användning, första service (50 h), var 100:e timme.

Markera en åtgärd med `<span class="x">` i cellen (grön ruta). I checklistan används tomma kryssrutor.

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

**Logotyp och siluett** finns som två `<symbol>`-element i början av varje fil (`#optima-logo` och `#optima-sil`), hämtade som vektorer ur den grafiska manualen. Kopiera hela sprite-blocket med när du skapar en ny maskinfil. Använd dem så här:

```html
<svg class="logo" viewBox="0 0 192.8 70.8" role="img" aria-label="Optima"><use href="#optima-logo"/></svg>
<svg aria-hidden="true"><use href="#optima-sil" width="100%" height="100%"/></svg>
```

Ändra inte logotypens proportioner eller färger. Använd inte logotypen i andra färger än manualens.

**Sidfot** (samma på alla sidor):

```
Optima Service & underhåll // Fastighetsskötsel   |  1 / 3  |  Optima Åminnevägen 2A Nykarleby · www.optimaedu.fi
```

Byt adress på alla filer samtidigt, annars blir sidfötterna olika.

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
1. Skriv ut sidan till PDF (Ctrl+P, A4, marginal Standard, bakgrundsgrafik på).
2. Det ska bli exakt tre sidor, och varje sida ska ha sidfot med adressen.
3. Om en sida är för full: slå ihop rader, korta åtgärdstexter eller flytta tekniska data. Ändra inte typstorlek eller marginaler.

Praktisk gräns: runt 15 rader i tabellen på sida 1 tillsammans med ruta för tekniska data och säkerhetsavsnitt, eller runt 18 rader i de två tabellerna på sida 2.

## Startsidan

Varje maskin har ett kort i `index.html`:

```html
<a class="card" href="tillverkare-modell.html">
  <span class="k">04</span>
  <h2>Tillverkare Modell</h2>
  <p class="s">Maskintyp</p>
  <p>Kort beskrivning av vad schemat innehåller.</p>
  <span class="go">Öppna schema <i aria-hidden="true">→</i></span>
</a>
```

Lägg kortet sist i `<div class="grid">` och numrera löpande (`01`, `02`, …). Korten ordnar sig själva i kolumner efter skärmbredd.

## Underhåll av dokumentet

- Skriv "Uppdaterad: <datum>" i commit-meddelandet när ett schema ändras, så syns det vilken manualversion det bygger på.
- Anteckna bruksanvisningens dokumentnummer eller utgåva i commit-meddelandet. Exempel: Husqvarna R 214TC bygger på bruksanvisning 1686-006, 13.10.2025. STIHL FS 91 bygger på 0458-426-9101-A.
