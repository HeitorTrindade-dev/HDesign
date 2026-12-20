# HDesign — Biblioteca Visual para Python (Jinja2 + HTMX)

Este arquivo é a **fonte de verdade** do **HDesign**: um Design System minimalista (Dark-first + Light mode) feito em **CSS puro + Macros Jinja2**, pensado para desenvolvedores Python criarem CRUDs, painéis e apps web sem precisar de Node/React.

## 1. Direção Visual
- **Estilo:** Minimalista & Swiss (inspirado em Linear, Vercel e Notion).
- **Tema padrão:** Dark mode (`.dark` no `<html>`), com alternância instantânea para Light mode (`.light`).
- **Tipografia:** `IBM Plex Sans` (UI/texto) e `JetBrains Mono` (código/tokens).

## 2. Estrutura da Biblioteca (`hdesign/`)
- `hdesign/__init__.py` — Helpers `configure_hdesign(app, "templates", accent=...)` (FastAPI), `configure_flask(app, accent=...)` (Flask) e `hd_toast_headers(title, description, variant)`.
- `hdesign/static/htmx.min.js` — HTMX 2.0.4 embutido localmente (100% offline).
- `hdesign/static/tokens.css` — Variáveis CSS semânticas (Dark e Light).
- `hdesign/static/hdesign.css` — Classes prontas (`.hd-btn`, `.hd-card`, `.hd-input`, `.hd-select`, `.hd-textarea`, `.hd-checkbox`, `.hd-switch`, `.hd-badge`, `.hd-tabs`, `.hd-table`, `.hd-dialog`, `.hd-toast`, layout helpers).
- `hdesign/static/hdesign.js` — Helper leve para tema Dark/Light, `<dialog>` nativo, tabs e Toasts disparados pelo servidor via `HX-Trigger`.
- `hdesign/templates/hdesign/base.html` — Layout base já carregando fontes, tokens, CSS e HTMX.
- `hdesign/templates/hdesign/components.html` — Macros Jinja2 reutilizáveis.

## 3. Como usar em um novo projeto FastAPI
```python
from fastapi import FastAPI, Request
from hdesign import configure_hdesign

app = FastAPI()
templates = configure_hdesign(app, "templates")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html")
```

No seu `templates/index.html`:
```jinja
{% extends "hdesign/base.html" %}
{% from "hdesign/components.html" import hd_button, hd_input, hd_select, hd_badge %}

{% block content %}
  <div class="hd-card">
    <div class="hd-card-header">
      <h2 class="hd-card-title">Novo cadastro</h2>
    </div>
    <form class="hd-card-content hd-stack" hx-post="/items" hx-target="#lista">
      {{ hd_input(name="nome", label="Nome", placeholder="Digite aqui...", required=true) }}
      {{ hd_button("Salvar", variant="primary", type="submit") }}
    </form>
  </div>
{% endblock %}
```

## 4. Macros disponíveis (`hdesign/components.html`)
- `hd_navbar(brand, href, badge, links, show_theme_toggle)` — cabeçalho pronto com marca, links (ou bloco `{% call %}` para tabs) e botão de tema Sol/Lua.
- `hd_sidebar(title, links, footer_text)` — menu lateral responsivo (usar dentro de `.hd-shell`).
- `hd_search(name, value, placeholder, hx_get, hx_target, delay_ms)` — busca com ícone e debounce HTMX embutido.
- `hd_pagination(page, total_pages, base_url, hx_target)` — paginação para links ou HTMX.
- `hd_theme_toggle()` — botão de alternância Dark/Light com troca automática de ícone via CSS.
- `hd_card(title, description, badge, badge_variant)` — card genérico com `{% call hd_card(...) %}...{% endcall %}`.
- `hd_media_card(title, image_url, subtitle, description, badge, badge_variant, price, members, meta, action_label, action_variant, action_href, action_attrs, fallback_text)` — card com foto 16:10 ideal para **produtos de marketplace** (com `price`) ou **grupos/comunidades** (com `members` + avatares sobrepostos e botão HTMX).
- `hd_avatar(name, src, size)` — avatar circular com foto ou iniciais automáticas (`sm`, `md`, `lg`).
- `hd_stat_card(label, value, delta, delta_variant)` — card de KPI/métrica para dashboards.
- `hd_alert(title, description, variant)` — banner inline (`info`, `success`, `warning`, `danger`).
- `hd_empty_state(title, description, action_label, action_attrs)` — estado vazio para listas/buscas.
- `hd_skeleton(height, width, circle)` — placeholder de carregamento animado.
- `hd_button(label, variant="primary", size="md", type="button", attrs="")` — `primary`, `secondary`, `outline`, `ghost`, `danger`.
- `hd_badge(label, variant="neutral", dot=false)` — `neutral`, `accent`, `success`, `warning`, `danger`.
- `hd_input(name, label, type, value, placeholder, hint, error, required, attrs)`
- `hd_select(name, options, label, selected, placeholder, hint, error, required, attrs)`
- `hd_textarea(name, label, value, placeholder, hint, error, rows, required, attrs)`
- `hd_checkbox(name, label, description, checked, attrs)`
- `hd_switch(name, label, description, checked, attrs)`
- `hd_dialog(id, title, description)` — bloco `{% call hd_dialog(...) %}...{% endcall %}` usando `<dialog>` nativo.

## 5. Disparando Toast direto do Python (HTMX)
Use o helper pronto `hd_toast_headers`:
```python
from hdesign import hd_toast_headers

headers = hd_toast_headers("Salvo!", "Registro atualizado.", variant="success")
```
