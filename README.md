# vardir

Nettsiden til [Vardir](https://vardir.no) — et uavhengig utviklingsstudio i Halden.

Statisk side (ren HTML/CSS/JS, ingen byggesteg), publisert med GitHub Pages.

## Struktur

```
index.html                     Hele siden (norsk one-pager med engelsk språkvalg)
prosjekter/<slug>/index.html   Én reklameside per prosjekt (generert, se under)
assets/css/style.css           Designsystem, keyframes og splash-animasjon
assets/css/project.css         Felles skjelett for prosjektsidene
assets/js/main.js              Splash-livssyklus, språkvalg, mobilmeny, prosjekt-toggle
assets/js/project.js           Språkvalg på prosjektsidene
tools/build_projects.py        Genererer prosjektsidene
assets/img/                    Logo, favicon, og:image
.github/workflows/deploy-pages.yml   Pages-deploy fra main
```

## Prosjektsider

Hvert prosjekt har sin egen side under `prosjekter/<slug>/`, med prosjektets egne farger, fonter og visuelle særpreg. Kortene på forsiden lenker dit, og sidene lenker videre til selve prosjektet.

Sidene er vanlig statisk HTML som ligger i repoet, men de genereres fra dataene i `tools/build_projects.py` (tekst på norsk og engelsk, tema, egen CSS og bakgrunn per prosjekt). Skjermbildet øverst er det samme som prosjektkortet på forsiden og leses fra `index.html`. Etter endringer:

```sh
python3 tools/build_projects.py
```

## Splash

En rask (~2,6 s) CSS/SVG-port av merkevare-reveal-animasjonen (komet → heksagon-montering → indigo-kile → ordmerke). Den vises én gang per nettleserøkt, kan hoppes over med klikk/Escape, og deaktiveres helt for brukere med `prefers-reduced-motion`.

## Språk

Norsk står i markeringen; engelsk ligger i `data-en` på samme element og byttes inn av `main.js`. Ny tekst trenger derfor bare et `data-en`-attributt. Språket velges før første opptegning: eget valg (lagret i `localStorage`), så `?lang=en` / `?lang=no`, så nettleserens språk. Norsk er standard for norske nettlesere, ellers engelsk. Knappen NO/EN i toppen bytter.

## Lokal utvikling

Åpne `index.html` direkte, eller kjør en enkel server:

```sh
python3 -m http.server 8000
```

## Publisering

Push til `main` deployer automatisk via GitHub Actions. Engangsoppsett: i repo-innstillingene, sett **Settings → Pages → Source** til «GitHub Actions».
