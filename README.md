# HDesign

Design System minimalista (Dark-first + Light mode) em **CSS puro + Macros Jinja2 + HTMX** para projetos Python (**FastAPI**).

Zero Node.js, zero build step de front-end — basta instalar o pacote e importar os macros nos seus templates.

## Instalação

```bash
pip install hdesign
```

*(Ou direto do GitHub: `pip install git+https://github.com/HeitorTrindade-dev/HDesign.git`)*

## Uso rápido no FastAPI

Configure no seu `app.py` em 2 linhas:

```python
from fastapi import FastAPI, Request
from hdesign import configure_hdesign, hd_toast_headers

app = FastAPI()
templates = configure_hdesign(app, "templates")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html")
```

E use no seu template Jinja2 (`templates/index.html`):

```jinja
{% extends "hdesign/base.html" %}
{% from "hdesign/components.html" import hd_navbar, hd_media_card, hd_button, hd_input %}

{% block header %}
  {{ hd_navbar(brand="Meu App", links=[{"label": "Início", "href": "/", "active": true}]) }}
{% endblock %}

{% block content %}
  <div class="hd-grid-3">
    {{ hd_media_card(
      title="Teclado Mecânico 75%",
      description="Estrutura em alumínio, USB-C e switches táteis.",
      price="R$ 489,00",
      badge="Em estoque",
      badge_variant="success",
      action_label="Comprar",
      action_attrs='hx-post="/cart/1" hx-swap="none"'
    ) }}
  </div>
{% endblock %}
```

## Componentes incluídos
- **Layout & Navegação:** `hd_navbar`, `hd_theme_toggle`, `hd_card`, `.hd-table`, `.hd-tabs`
- **Cards & Dados:** `hd_media_card` (marketplace / grupos com foto e avatares), `hd_avatar`, `hd_stat_card`
- **Formulários:** `hd_button`, `hd_input`, `hd_select`, `hd_textarea`, `hd_checkbox`, `hd_switch`
- **Feedback & Overlays:** `hd_badge`, `hd_alert`, `hd_dialog` (nativo), `hd_empty_state`, `hd_skeleton`, `hd_toast_headers` (HTMX)

## Rodar a vitrine local (Demo + CRUD HTMX)

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[demo]"
.venv/bin/uvicorn demo.app:app --reload --port 8001
```

Abra: http://127.0.0.1:8001
