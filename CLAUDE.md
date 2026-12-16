# Optima Fastighetsskötare KSS

Statisk webbplats (GitHub Pages) med utbildningsmaterial för Fastighetsskötare KSS: examensdelar samt serviceschema, årsservice-checklista och servicedagbok per maskin. Språk: svenska. Se `README.md` för full formatguide, den gäller här också. Läs den först.

## Läge just nu

- **Alla HTML-sidor byggs** med `python3 build.py` från `src/`. Översiktssidorna från `src/site.toml` och `src/layout.html`, maskinsidorna från `src/maskiner/<fil>.toml` och `src/maskin.html`. Redigera aldrig de byggda filerna för hand. Kör `python3 build.py` efter varje ändring i `src/` och committa både `src/` och de byggda filerna. Se `README.md`, Bygga webbplatsen.
- `index.html` är startsidan med två kort: Examensdelar och Servicescheman, och knappen "Skriv ut alla servicescheman". Den öppnar `alla-servicescheman.html`, som byggs automatiskt av alla länkade maskinsidor i kortens ordning. Se `README.md`, Sidstruktur för webbplatsen.
- `examensdelar.html` har sex examensdelar (tre obligatoriska, tre valbara) ur grundexamen inom rengörings- och fastighetsservicebranschen, kompetensområdet för fastighetsskötsel, OPH-6473-2025 (gäller från 1.8.2026). Inget lektionsmaterial finns ännu. Källa, koder och ePerusteet-länkar finns i `dokument/referenser.md`. En lokal kopia av hela examensgrunden (med yrkeskunskapskrav och bedömning per examensdel) ligger i `dokument/` som JSON. Lägg inte till examensdelar som användaren inte valt.
- `servicescheman.html` har ett kort per maskintyp (14 st, i tre grupper). Typer utan schema har ett gråtonat kort `card todo`. Se `README.md`, Översikten över servicescheman.
- Schemana används i Fastighetsskötare KSS (yrkesutbildning med krävande särskilt stöd). Skriv enkelt och tydligt, särskilt på startsidan.
- `stihl-fs91.html`: STIHL FS 91, fyrtaktsmotor. Bygger på bruksanvisning 0458-426-9101-A.
- `husqvarna-r214tc.html`: Husqvarna R 214TC. Bygger på bruksanvisning 1686-006, 13.10.2025.
- `husqvarna-125b.html`: Husqvarna 125B lövblås (tvåtakt). Bygger på bruksanvisning 214-015, 10.06.2026, som gäller 125B och 125BVX; poster för 125BVX (uppsamlingspåse, sugrör) är utelämnade.
- `husqvarna-325ilk.html`: Husqvarna 325iLK + TAB850 batteritrimmer (36 V). Bygger på bruksanvisning 785-012, 24.11.2026.
- `stihl-ms201.html`: STIHL MS 201 C-M motorsåg (tvåtakt). Bygger på bruksanvisning 0458-598-9121-C. Ersatte det generella motorsågsschemat `motorsag.html` 2026-12-16 (användarens beslut).
- `husqvarna-343fr.html`: Husqvarna 343FR röjsåg (tvåtakt, ljuddämpare utan katalysator). Bygger på bruksanvisning 2010-04 som gäller sju modeller; användaren valde 343FR. Har ett eget kort Röjsåg bredvid kortet Röjsåg STIHL FS 91 (användarens val: två röjsågskort).
- `norcar-a7236.html`: Norcar a7236 minilastare (Kubota V1505, diesel, 26,5 kW). Bygger på bruksanvisning 8000461, utgåva 06/2017, finska originalet, som gäller både a7236 och a7545. Modellen a7236 bekräftad av användaren 2026-12-16; sidan hette tidigare norcar-a7236.html. Komfortkabinen (tillval) är utelämnad. Serviceschemat är kontrollerat mot sidan som bild (2026-12-16). Tekniska data anger hydraulolja 35 l, skötselanvisningen tanken cirka 50 l; 35 l används. Sida 4 visar smörjpunkterna med bild 6 ur manualen (`src/bilder/norcar-a7236-smorjpunkter.png`, användarens önskemål 2026-12-16). Sida 5–8 är aggregaten: Muratori slaghack MT15, Norcar sopvals 1200, sandspridarskopa och snöblad 140 (se Aggregat).
- `stiga-park220.html`: Stiga Park 220 sittgräsklippare (Type V 302 S, B&S 3130 AVS). Bygger på bruksanvisning 171501260/6, 11/2019, som gäller Park 120 och Park 220; användaren angav Park 220. Bekräfta Type mot typskylten.
- `honda-gcv145.html`: manuell gräsklippare med Honda GCV145-motor. Bygger på motorns instruktionsbok 3FZ9M600 (finska), som gäller GCV145/170/200 och bara motorn. Klipparens egen bruksanvisning saknas. Rubrik "Honda GCV145 gräsklippare".
- `honda-hrb475c.html`: Honda HRB 475C manuell gräsklippare (GCV 135). Skolan har två manuella gräsklippare, därför två kort. Bygger på Brandts finsk-svenska bruks- och serviceanvisning för HRB 475C/476C (skannad, utan nummer). Schemat gäller både SDE (självgående) och PDE; gnistdämparen (tillval) är utelämnad.
- Varje maskinsida har en unik, lättläst rubrik (`rubrik` i datafilen, märke + maskintyp, till exempel "Stiga sittgräsklippare") på alla tre sidorna. Sidtypen står i sidhuvudet (SERVICESCHEMA, ÅRSSERVICE – CHECKLISTA, SERVICEDAGBOK). Två maskiner får inte ha samma rubrik.
- Layout och logotyp följer Optimas grafiska manual (2022, uppdaterad maj 2023). Logotyp, siluett och CSS finns en gång i `src/maskin.html` och `src/layout.html` och bäddas in i varje byggd fil.
- Sidfotens adress: Åminnevägen 2A Nykarleby. Den ska vara identisk i alla filer.

Varje byggd maskinfil är en fristående HTML-fil med tre A4-sidor, fyra om datafilen har `[smorjpunkter]` (CSS, sprite och bilder inbäddade), så att den kan öppnas och skrivas ut fristående.


## Arbetssätt: användaren lägger in en bruksanvisning, Claude gör resten

Användaren lägger in en bruksanvisning (PDF) i chatten, ibland med modellnamn. Då gör Claude hela flödet utan att fråga i onödan:

1. Kopiera PDF:en till `dokument/` med ett beskrivande filnamn (`Tillverkare_Modell_manualnummer_språk.pdf`). Hämta aldrig manualer från nätet utan att fråga. Fyll i maskin, modell, manualens nummer och utgåva, filnamn och schemafil i tabellen i `dokument/referenser.md`.
2. Hitta kapitlen för serviceschema, skötsel och tekniska data. Rendera schemasidorna som bilder (`pdftoppm -r 110 -png -f N -l N fil.pdf ut`) och läs kolumnerna visuellt med Read. Text som dras ur PDF tappar ofta vilken kolumn en markering sitter i. Manualer på andra språk (finska, engelska med flera) översätts till enkel svenska.
3. Kontrollera motortypen (tvåtakt, fyrtakt, diesel, el) och vad som faktiskt finns på modellen. Skriv inget om ventiler, motorolja eller filter som modellen inte har.
4. Dela upp åtgärderna: det användaren kan göra själv på sida 1, det som manualen hänvisar till återförsäljare eller serviceverkstad i tabellen `verkstad` på sida 2.
5. Skapa `src/maskiner/<tillverkare-modell>.toml`. Utgå från den datafil som liknar mest (handhållen: `stihl-fs91.toml`; åkmaskin med timintervall: `husqvarna-r214tc.toml` eller `norcar-a7236.toml`). Ge maskintypens kort i `src/site.toml` `fil`, `underrad` och `text`.
6. Kör `python3 build.py --print`. Den bygger allt och skriver ut varje maskinsida till PDF: exakt tre sidor (fyra med `[smorjpunkter]`), sidfot på varje. Är en sida för full: korta radtexter eller slå ihop rader med samma kryss, ändra aldrig typstorlek eller marginaler. Titta på sida 1 och 2 som bild innan du är klar.
7. Committa med manualens nummer och utgåva i meddelandet och pusha till `main` (se Behörighet).
8. Sammanfatta för användaren: vilka intervall och värden som kom från manualen, vad som utelämnades, vilka antaganden som gjordes och oklara punkter (till exempel motsägelser i manualen).

### Standardval (fråga inte om dessa, redovisa dem i sammanfattningen)

- **Tillval** (hytt, uppsamlare, lampor, AWD med mera): utelämnas, om användaren inte sagt att maskinen har dem.
- **Maskintyp:** maskinen läggs på det befintliga gråtonade kortet för typen i `src/site.toml`. Saknas typen läggs ett nytt kort sist i den grupp som passar bäst.
- **Motsägelser i manualen:** värdet i kapitlet Tekniska data används. Motsägelsen redovisas.
- **"Vid behov"-markeringar** i manualens schema skrivs som `"vb"` i `kryss` (visas som "v.b."). Förklara "v.b." i intervallrutan.
- **Värden som saknas** i manualen (till exempel däcktryck): skriv "se bruksanvisningen" eller utelämna. Hitta aldrig på.

### Fråga alltid

- **Flera modeller i samma manual** och användaren har inte sagt vilken: fråga vilken modell innan schemat görs.
- **Ersätta en befintlig maskin** med en annan modell: fråga först.

## Aggregat (redskap till en maskin)

Användarens beslut 2026-12-16: aggregatens scheman läggs sist i maskinens schema, en A4-sida per aggregat, med bild på smörjpunkterna. Gör så här varje gång ett aggregat läggs till:

1. Skapa `src/aggregat/<tillverkare-namn>.toml` med `maskin`, `ordning`, unik `rubrik`, tekniska data, kontroller och `[smorjpunkter]` (se `README.md`, Datafil för ett aggregat). Utgå från `norcar-snoblad.toml`.
2. Finns en manual: ta intervall, smörjpunkter och värden därifrån som för maskiner, och använd manualens bild om den finns.
3. Finns ingen manual (användaren har gett lov att söka på nätet och använda produktbladet): skriv en allmän checklista med kolumnerna Före användning, Efter användning och Före säsongen, utan timintervall. Rita en egen SVG i `src/bilder/aggregat-<namn>.svg` i samma stil som de befintliga (grått streck, gröna numrerade punkter, orange för olja). Skriv i notisen att det saknas manual, att smörjpunkterna är ett förslag och att fett och intervall ska fås från återförsäljaren. Hitta aldrig på intervall, fett- eller oljesorter.
4. Tillval (till exempel kantvingar) utelämnas. Kör `python3 build.py --print`; den räknar med aggregatsidorna. Är sidan för full: korta rader eller slå ihop rader med samma kryss.

## Behörighet

- Claude får committa och pusha till `main` utan att fråga när `python3 build.py --print` är godkänd (beslut av användaren 2026-12-15). Gäller nya maskiner, nya manualer och ändringar i scheman och översiktssidor. Allt annat som ändrar strukturen, tar bort innehåll eller rör examensdelarna: fråga först.

## Regler

- Lektionsmaterial bygger på examensgrundens yrkeskunskapskrav och bedömning. Ange examensdelens kod och examensgrundens diarienummer i commit-meddelandet.

- Kör `python3 build.py --check` före commit (hooken i `.githooks/` gör det om `git config core.hooksPath .githooks` är satt i klonen). Kör `--print` när en maskinsida har ändrats.
- Verktyg som krävs: Python 3.11+, `chromium` och `poppler-utils` (finns installerade på användarens maskin).

- Hitta inte på intervall eller tekniska värden. Står något inte i manualen, skriv "se bruksanvisningen" eller fråga mig.
- Ändra inte färger, typsnitt, logotypens form eller sidstrukturen. Allt ska se likadant ut från maskin till maskin.
- Gemensamma saker (adress, sidfot, färger, CSS) ändras på ett ställe i `src/` och byggs ut till alla filer med `python3 build.py`. Adressen står i `src/site.toml`.
- Behåll filnamnen om en befintlig maskin ersätts, så att länkarna fortsätter fungera.
- Commit-meddelanden ska ange vilken manual och utgåva ändringen bygger på.

## Om något är oklart

Fråga hellre än att gissa när något inte täcks av standardvalen ovan, särskilt om modellvarianter och om vad som är verkstadsarbete.
