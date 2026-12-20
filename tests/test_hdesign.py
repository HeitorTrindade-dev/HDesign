import json
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.testclient import TestClient

from hdesign import (
    HDESIGN_STATIC_DIR,
    HDESIGN_TEMPLATES_DIR,
    configure_hdesign,
    hd_toast_headers,
)


def test_package_assets_exist():
    assert (HDESIGN_STATIC_DIR / "tokens.css").is_file()
    assert (HDESIGN_STATIC_DIR / "hdesign.css").is_file()
    assert (HDESIGN_STATIC_DIR / "hdesign.js").is_file()
    assert (HDESIGN_STATIC_DIR / "htmx.min.js").is_file()
    assert (HDESIGN_TEMPLATES_DIR / "hdesign" / "base.html").is_file()
    assert (HDESIGN_TEMPLATES_DIR / "hdesign" / "components.html").is_file()


def test_toast_headers():
    headers = hd_toast_headers("Salvo", "Tudo certo", "success")
    assert "HX-Trigger" in headers
    parsed = json.loads(headers["HX-Trigger"])
    assert parsed == {
        "hd-toast": {"title": "Salvo", "description": "Tudo certo", "variant": "success"}
    }


def test_fastapi_integration_and_custom_accent():
    app = FastAPI()
    templates = configure_hdesign(app, accent="#10B981", accent_hover="#059669")

    @app.get("/", response_class=HTMLResponse)
    async def index(request: Request):
        tpl = templates.env.from_string(
            """
            {% extends "hdesign/base.html" %}
            {% from "hdesign/components.html" import
              hd_navbar, hd_button, hd_badge, hd_input, hd_select, hd_textarea,
              hd_checkbox, hd_switch, hd_card, hd_media_card, hd_avatar,
              hd_stat_card, hd_alert, hd_empty_state, hd_skeleton,
              hd_search, hd_pagination, hd_sidebar, hd_dialog
            %}
            {% block header %}
              {{ hd_navbar(brand="TestApp", links=[{"label": "Home", "href": "/", "active": true}]) }}
            {% endblock %}
            {% block content %}
              {{ hd_search(name="q", hx_get="/search", hx_target="#res") }}
              {{ hd_media_card(title="Produto", price="R$ 99", members=[{"name": "Ana Silva"}]) }}
              {{ hd_stat_card(label="Total", value="42", delta="+5%") }}
              {{ hd_alert("Aviso", "Tudo ok", variant="success") }}
              {{ hd_empty_state("Vazio", "Nada aqui") }}
              {{ hd_skeleton() }}
              {{ hd_pagination(page=1, total_pages=3, base_url="/items") }}
              {{ hd_sidebar(title="Menu", links=[{"label": "Dash", "href": "/", "active": true}]) }}
              {% call hd_card(title="Card") %}{{ hd_button("Ok") }}{% endcall %}
              {% call hd_dialog("d1", "Modal") %}Conteúdo{% endcall %}
            {% endblock %}
            """
        )
        return HTMLResponse(tpl.render(request=request))

    client = TestClient(app)

    res = client.get("/")
    assert res.status_code == 200
    assert "--hd-accent: #10B981;" in res.text
    assert "/hdesign/static/htmx.min.js" in res.text
    assert "hd-media-card" in res.text
    assert "hd-sidebar" in res.text
    assert "hd-pagination" in res.text

    # Static assets served offline
    assert client.get("/hdesign/static/htmx.min.js").status_code == 200
    assert client.get("/hdesign/static/tokens.css").status_code == 200
    assert client.get("/hdesign/static/hdesign.css").status_code == 200
    assert client.get("/hdesign/static/hdesign.js").status_code == 200


def test_demo_app_routes():
    from demo.app import app as demo_app

    client = TestClient(demo_app)
    assert client.get("/").status_code == 200
    assert "Teclado" in client.get("/products?q=teclado").text
    assert "Nenhum produto encontrado" in client.get("/products?q=naoexiste").text
    assert client.post("/groups/1/toggle").status_code == 200
