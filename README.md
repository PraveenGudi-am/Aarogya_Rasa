# Aarogya Rasa — Vegetarian & Vegan Dining Website

A responsive restaurant website that presents Aarogya Rasa's plant-based dining concept, curated menu, story and contact information. The name combines *Aarogya* (health or wellness) and *Rasa* (essence or flavour), reflected in the saffron, white and green visual palette.

**Project status:** functional website prototype. Menu browsing works through Flask templates; the reservation button is a placeholder, not a live booking service.

## Features

- Home, menu, about and contact pages rendered on the server.
- Curated plant-based dishes grouped by course, with prices and restaurant inspiration stored in JSON.
- Shared Jinja2 page layout, custom responsive CSS and traditional background artwork.
- Lightweight design without a frontend build process or database.

## Technical architecture

```mermaid
flowchart LR
    U["Guest browser"] -->|HTTP GET| F["Flask application<br/>app.py"]
    F --> R["Routes<br/>Home · Menu · About · Contact"]
    R --> J["Jinja2 templates"]
    R -->|Menu route| L["JSON loader"]
    L --> D[("menu_data.json")]
    L --> J
    J -->|Rendered HTML| U
    U -->|Static assets| S["Flask static files<br/>CSS and background image"]
```

See [technical architecture](docs/architecture.md) for request flow, component responsibilities and deployment boundaries.

## Getting started

### Prerequisites

- Python 3 and Python's virtual environment tooling.
- Flask (installed below). The repository does not yet include a pinned dependency manifest.

```bash
git clone https://github.com/PraveenGudi-am/Aarogya_Rasa.git
cd Aarogya_Rasa
python -m venv .venv
```

Activate the environment:

- macOS/Linux: `source .venv/bin/activate`
- Windows PowerShell: `.\.venv\Scripts\Activate.ps1`

```bash
python -m pip install flask
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). Run the application from the repository root because the current menu loader resolves a relative file path.

## Routes

| URL | Purpose |
| --- | --- |
| / | Home and dining philosophy |
| /menu | Menu rendered from the JSON dataset |
| /about | Restaurant concept, heritage and story |
| /contact | Contact information and reservation placeholder |

## Project structure

| Path | Responsibility |
| --- | --- |
| [app.py](app.py) | Flask application and route handlers |
| [menu_data.json](menu_data.json) | Editable menu data grouped by course |
| [templates/](templates/) | Shared layout and page templates |
| [static/css/style.css](static/css/style.css) | Theme, responsive grids and animations |
| [static/images/](static/images/) | Background artwork |

## Customising the website

Edit the menu dataset to add or change items, then refresh the menu page. Update page text in the templates, and adjust the CSS custom properties to change the theme. Replace the example restaurant address, contact details and reservation placeholder with approved business information before any public launch.

## Verification and release checklist

- [ ] Add a pinned dependency manifest and automated Flask route tests.
- [ ] Smoke-test all four routes, menu JSON loading and missing-data behaviour.
- [ ] Verify keyboard navigation, accessible labels, contrast and mobile layouts.
- [ ] Implement a reservation workflow with confirmation and validation, if required.
- [ ] Correct menu path resolution so it does not depend on the working directory.
- [ ] Run behind a production-compatible WSGI server; disable development debug mode and configure deployment separately.

No automated test suite or production hosting configuration is currently included.

## Roadmap

- Menu filtering by dietary needs, allergens and course.
- Reservation and availability management.
- Localisation, accessibility improvements and operational contact details.

## License and assets

No license file is currently included. Confirm the rights and attribution for menu inspiration, fonts and visual assets before redistribution or commercial use.
