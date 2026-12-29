# Technical architecture — Aarogya Rasa

## System context

Aarogya Rasa is a server-rendered informational website. The Flask application serves four HTML pages and static files. Menu content lives in a repository-local JSON file; there is no database, user authentication, reservation backend or payment integration.

```mermaid
sequenceDiagram
    actor Guest
    participant App as Flask app.py
    participant Menu as Menu JSON file
    participant View as Jinja2 renderer
    Guest->>App: GET /menu
    App->>Menu: Read and parse menu_data.json
    Menu-->>App: Structured menu entries
    App->>View: Render menu.html with menu data
    View-->>App: HTML using base.html
    App-->>Guest: HTML response
    Guest->>App: GET static CSS and artwork
    App-->>Guest: Static files
```

## Components and boundaries

| Component | Role |
| --- | --- |
| Flask application | Route dispatch, JSON loading and template rendering |
| Jinja2 templates | Shared layout and page-specific content; renders data as HTML |
| Menu data | Local JSON file managed through source control |
| Static layer | CSS, background artwork and layout |
| Contact page | Displays example contact details and placeholder booking action |

## Runtime and data flow

1. A guest requests a route from the Flask app.
2. The menu route reads and parses the local file; other routes render their own templates.
3. Jinja2 extends the common base template.
4. Flask returns HTML; the browser separately loads CSS, artwork and fonts.

The current implementation uses relative menu-file resolution and requires execution from the repository root. Deployment should resolve the menu file relative to the application file and handle missing or invalid data gracefully.

## Deployment and quality gates

Use the Flask development server for local preview only. A production deployment should run a suitable WSGI server without debug mode, define dependencies, and test successful/error paths for each route. Validate menu data, text and asset rights before publishing.

A future reservation architecture would introduce a separate booking endpoint, input validation, persistence and confirmation delivery. Those components are intentionally absent from the current-state diagram.
