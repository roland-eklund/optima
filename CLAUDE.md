# Optima Fastighetsskötare KSS

Statisk webbplats (GitHub Pages) med utbildningsmaterial för Fastighetsskötare KSS: examensdelar samt serviceschema, årsservice-checklista och servicedagbok per maskin. Språk: svenska. Se `README.md` för full formatguide, den gäller här också. Läs den först.

## Läge just nu

- Översiktssidorna (`index.html`, `examensdelar.html`, `servicescheman.html`) byggs med `python3 build.py` från `src/site.toml` (korten) och `src/layout.html` (mallen). Redigera aldrig de byggda filerna för hand. Kör `python3 build.py` efter varje ändring i `src/` och committa båda. Se `README.md`, Bygga översiktssidorna.
- `index.html` är startsidan med två kort: Examensdelar och Servicescheman. Se `README.md`, Sidstruktur för webbplatsen.
- `examensdelar.html` har sex examensdelar (tre obligatoriska, tre valbara) ur grundexamen inom rengörings- och fastighetsservicebranschen, kompetensområdet för fastighetsskötsel, OPH-6473-2025 (gäller från 1.8.2026). Inget lektionsmaterial finns ännu. Källa, koder och ePerusteet-länkar finns i `dokument/referenser.md`. En lokal kopia av hela examensgrunden (med yrkeskunskapskrav och bedömning per examensdel) ligger i `dokument/` som JSON. Lägg inte till examensdelar som användaren inte valt.
- `servicescheman.html` har ett kort per maskintyp (14 st, i tre grupper). Typer utan schema har ett gråtonat kort `card todo`. Se `README.md`, Översikten över servicescheman.
- Schemana används i Fastighetsskötare KSS (yrkesutbildning med krävande särskilt stöd). Skriv enkelt och tydligt, särskilt på startsidan.
- `motorsag.html`: generell tvåtaktsmotorsåg (generellt exempel, ingen specifik manual).
- `stihl-fs91.html`: STIHL FS 91, fyrtaktsmotor. Bygger på bruksanvisning 0458-426-9101-A.
- `husqvarna-r214tc.html`: Husqvarna R 214TC. Bygger på bruksanvisning 1686-006, 13.10.2025.
- `norcar-a7545.html`: Norcar a7545 minilastare (Kubota V1505T, diesel). Bygger på bruksanvisning 800046106/2017, finska originalet, som gäller både a7236 och a7545. Användaren var osäker på modellen; bekräfta mot typskylten. Komfortkabinen (tillval) är utelämnad. Serviceschemat i PDF:en lästes via markeringarnas koordinater (poppler saknades), inte som bild.
- Layout och logotyp följer Optimas grafiska manual (2022, uppdaterad maj 2023). Logotyp och siluett ligger som SVG-`<symbol>` inbäddade i varje fil.
- Sidfotens adress: Åminnevägen 2A Nykarleby. Den ska vara identisk i alla filer.

Varje maskinfil är en egen, fristående HTML-fil med tre A4-sidor (CSS och sprite inbäddade). Det finns ingen byggprocess. Filerna redigeras direkt.

## Väntar på uppgifter

- Gräsklippare Stiga (kort 03): modell och bruksanvisning tas fram senare. Fråga efter modellnamnet innan schemat görs.

## Arbetssätt för ny maskin eller ny manual

1. Be mig lägga bruksanvisningen (PDF) i mappen `dokument/` om den inte redan finns där. Hämta den inte från nätet utan att fråga. Fyll i manualens nummer, utgåva och filnamn i tabellen i `dokument/referenser.md`. Mappen `dokument/` är lokal och ignoreras av git, så commit-meddelandet måste ange manualens nummer och utgåva.
2. Hitta kapitlet för skötsel, underhåll och tekniska data. Rendera serviceschemats sidor som bilder och läs kolumnerna visuellt. Text som dras ur PDF tappar ofta vilken kolumn en markering sitter i.
3. Kontrollera motortypen (tvåtakt eller fyrtakt) och vad som faktiskt finns på modellen. Skriv inget om ventiler, motorolja eller filter som modellen inte har.
4. Utelämna poster som manualen bara kopplar till andra modeller (AWD, lampor, uppsamlare med mera). Skriv i svaret vad du utelämnade.
5. Dela upp åtgärderna: det användaren kan göra själv på sida 1, det som manualen hänvisar till återförsäljare eller serviceverkstad i en egen tabell på sida 2.
6. Kopiera den maskinfil som liknar mest och byt innehåll. Ge maskintypens kort i `src/site.toml` en `fil`, `underrad` och `text` (eller lägg till ett nytt kort om typen saknas) och kör `python3 build.py`.
7. Skriv ut alla tre sidorna till PDF och kontrollera att varje sida har sidfot (se `README.md`, Utskriftskontroll). Rendera gärna med Playwright eller Chrome och titta på bilderna.
8. Sammanfatta för mig: vilka intervall och värden som kom från manualen, vad som utelämnades och eventuella oklara punkter (till exempel motsägelser i manualen).

## Regler

- Lektionsmaterial bygger på examensgrundens yrkeskunskapskrav och bedömning. Ange examensdelens kod och examensgrundens diarienummer i commit-meddelandet.

- Kör `python3 build.py --check` före commit (hooken i `.githooks/` gör det om `git config core.hooksPath .githooks` är satt i klonen).

- Hitta inte på intervall eller tekniska värden. Står något inte i manualen, skriv "se bruksanvisningen" eller fråga mig.
- Ändra inte färger, typsnitt, logotypens form eller sidstrukturen. Allt ska se likadant ut från maskin till maskin.
- Ändra aldrig bara en fil när något är gemensamt (adress, sidfot, färger). Uppdatera alla maskinfiler och `src/`, kör sedan `python3 build.py`.
- Behåll filnamnen om en befintlig maskin ersätts, så att länkarna fortsätter fungera.
- Commit-meddelanden ska ange vilken manual och utgåva ändringen bygger på.

## Om något är oklart

Fråga mig hellre än att gissa, särskilt om modellvarianter (flera modeller i samma manual) och om vad som är verkstadsarbete.
