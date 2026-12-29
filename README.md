![HDesign — Design System Python + Jinja2 + HTMX](docs/images/cover.png)

# HDesign

Design System minimalista (Dark-first + Light mode) em **CSS puro + Macros Jinja2 + HTMX embutido offline** para projetos Python (**FastAPI** e **Flask**).

Zero Node.js, zero build step de front-end, zero dependência de CDN para HTMX.

## Capturas de tela

### Light & Dark Mode lado a lado

![HDesign — Light e Dark Mode](docs/images/light-dark-split.png)

### Tema Claro (Light mode)

![HDesign — Vitrine em Tema Claro](docs/images/demo-light.png)

![HDesign — Componentes em Tema Claro](docs/images/components-light.png)

### Tema Escuro (Dark mode)

![HDesign — Vitrine em Tema Escuro](docs/images/demo-dark.png)

![HDesign — CRUD HTMX em Tema Escuro](docs/images/crud-dark.png)

## Instalação

```bash
pip install hdesign
```

## Uso rápido no FastAPI

```python
from fastapi import FastAPI, Request
from hdesign import configure_hdesign, hd_toast_headers

app = FastAPI()
# Cor primária (accent) opcional por projeto!
templates = configure_hdesign(app, "templates", accent="#10B981")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html")
```

## Uso rápido no Flask

```python
from flask import Flask, render_template
from hdesign import configure_flask

app = Flask(__name__)
configure_flask(app, accent="#10B981")

@app.get("/")
def home():
    return render_template("index.html")
```

## Exemplo em template Jinja2 (`templates/index.html`)

```jinja
{% extends "hdesign/base.html" %}
{% from "hdesign/components.html" import hd_navbar, hd_search, hd_media_card, hd_pagination %}

{% block header %}
  {{ hd_navbar(brand="Meu App", links=[{"label": "Início", "href": "/", "active": true}]) }}
{% endblock %}

{% block content %}
  {{ hd_search(name="q", placeholder="Buscar...", hx_get="/products", hx_target="#grid") }}

  <div id="grid" class="hd-grid-3" style="margin-top: 1.5rem;">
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

  {{ hd_pagination(page=1, total_pages=4, base_url="/products", hx_target="#grid") }}
{% endblock %}
```

## Componentes incluídos
- **Layout & Navegação:** `hd_navbar`, `hd_sidebar` (`.hd-shell`), `hd_theme_toggle`, `hd_card`, `.hd-table`, `.hd-tabs`, `hd_pagination`
- **Cards & Dados:** `hd_media_card` (marketplace / grupos com foto e avatares), `hd_avatar`, `hd_stat_card`
- **Formulários & Busca:** `hd_search` (HTMX live search), `hd_button`, `hd_input`, `hd_select`, `hd_textarea`, `hd_checkbox`, `hd_switch`
- **Feedback & Overlays:** `hd_badge`, `hd_alert`, `hd_dialog` (nativo), `hd_empty_state`, `hd_skeleton`, `hd_toast_headers` (HTMX)

## Rodar a vitrine local e testes

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[demo,dev]"
.venv/bin/pytest -q
.venv/bin/uvicorn demo.app:app --reload --port 8001
```
