# HDesign

Design System minimalista (Dark-first + Light mode) em **CSS puro + Macros Jinja2 + HTMX** para projetos Python (FastAPI).

Zero Node.js, zero build step de front-end — basta instalar o pacote localmente e importar os macros nos seus templates.

## Rodar a vitrine local (Demo + CRUD HTMX)
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/uvicorn demo.app:app --reload --port 8001
```
Abra: http://127.0.0.1:8001

## Usar em qualquer outro projeto Python
Instale direto do GitHub (ou adicione no seu `requirements.txt`):
```bash
pip install git+https://github.com/HeitorTrindade-dev/HDesign.git
```

Ou em modo editável local:
```bash
pip install -e /home/heitor/Documentos/workspace/projetos/pessoais/HDesign
```

Configure no seu `app.py` em 2 linhas:
```python
from fastapi import FastAPI, Request
from hdesign import configure_hdesign, hd_toast_headers

app = FastAPI()
templates = configure_hdesign(app, "templates")
```

E use no seu template Jinja2 (`templates/index.html`):
```jinja
{% extends "hdesign/base.html" %}
{% from "hdesign/components.html" import hd_navbar, hd_media_card, hd_button, hd_input %}

{% block header %}
  {{ hd_navbar(brand="Meu App", links=[{"label": "Início", "href": "/", "active": true}]) }}
{% endblock %}
```

Veja a lista completa de tokens e macros em [DESIGN.md](./DESIGN.md).
