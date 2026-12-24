# Cedric Singa · Research portfolio

[Open the project atlas](https://csinga.github.io/#projects) · [About me](https://csinga.github.io/about/) · [My GitHub projects](https://github.com/csinga#project-directory)

The site presents 24 studies and 39 figures in remote sensing, land cover, GIS, environmental risk, accessibility and machine learning. Each study links to a separate code repository. Public examples identify synthetic data and preserve the distinction between individual code and collaborative research.

[![Contact sheet of the archived portfolio images](tools/gallery.jpg)](https://csinga.github.io/)

The [Napa Valley study](https://csinga.github.io/projects/napa/#comparison) pairs the original Landsat 8 classification with a silent 3D flight. The [project repository](https://github.com/csinga/napa-valley-ndvi/tree/main/reconstruction) documents the source data, assumptions and footprint processing.

## Update a study

Edit [projects.json](tools/projects.json). Add the corresponding original to `docs/media/` and an optimized JPEG to `docs/previews/`. For a new project, add its key to the display order in [render.py](tools/render.py). Run the following from the repository root using Python 3.11 or later and Node.js.

```sh
python3 tools/render.py
python3 tools/check.py
node --check docs/site.js
node --check docs/projects/napa/flight.js
python3 -m http.server 8000 --directory docs
```

Visit http://localhost:8000/ and commit the source and rebuilt pages together. GitHub Pages serves the contents of `docs/` on main. The verification workflow checks the generated HTML, internal destinations, local assets and JavaScript syntax.

For Napa, edit the text and location shortcuts in [projects.json](tools/projects.json) and [napa.html](tools/napa.html). The page-specific styles and playback controls live in [the Napa directory](docs/projects/napa/). The video and poster stay in `docs/media/` and `docs/previews/`. The unmodified map opens in the existing image viewer.

## Archive

The original published maps retain their cartography, legends and credits. The [source list](tools/photos.json) records the migration from Wix. [The importer](tools/import_photos.py) can recover missing originals while those public URLs are available. Serving the portfolio does not require the old site or an external image service.

The contact form prepares a message for the visitor’s email application. No form service, cookies or analytics scripts are configured in the site.

Author · Cedric Singa
