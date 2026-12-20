from pathlib import Path
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from hdesign import configure_hdesign, hd_toast_headers

app = FastAPI(title="HDesign — Jinja2 + HTMX Showcase")
templates = configure_hdesign(app, Path(__file__).parent / "templates")

# In-memory tasks for the live HTMX CRUD demo
TASKS: list[dict] = [
    {"id": 1, "title": "Configurar tokens Dark/Light", "priority": "alta", "done": True},
    {"id": 2, "title": "Criar macros Jinja2 de formulário", "priority": "media", "done": True},
    {"id": 3, "title": "Conectar banco SQLite no próximo projeto", "priority": "alta", "done": False},
]
NEXT_ID = 4

# Demo products for Marketplace cards
PRODUCTS: list[dict] = [
    {
        "id": 1,
        "title": "Teclado Mecânico 75%",
        "subtitle": "Periféricos · Switch Tactile",
        "description": "Estrutura em alumínio anodizado, conexão USB-C e layout compacto para programação.",
        "price": "R$ 489,00",
        "badge": "Em estoque",
        "badge_variant": "success",
        "image_url": "https://images.unsplash.com/photo-1595225476474-87563907a212?w=640&q=80&auto=format&fit=crop",
    },
    {
        "id": 2,
        "title": "Monitor Ultrawide 34\"",
        "subtitle": "Monitores · IPS 144Hz",
        "description": "Painel curvo WQHD com hub USB-C integrado e ajuste de altura ergonômico.",
        "price": "R$ 2.390,00",
        "badge": "Destaque",
        "badge_variant": "accent",
        "image_url": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=640&q=80&auto=format&fit=crop",
    },
    {
        "id": 3,
        "title": "Headset Studio ANC",
        "subtitle": "Áudio · Cancelamento ativo",
        "description": "Microfone com filtro de ruído e bateria para até 40 horas de foco contínuo.",
        "price": "R$ 699,00",
        "badge": "Últimas unidades",
        "badge_variant": "warning",
        "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=640&q=80&auto=format&fit=crop",
    },
]

# Demo groups for Community / Group cards (with live HTMX join/leave!)
GROUPS: list[dict] = [
    {
        "id": 1,
        "title": "Python & FastAPI Brasil",
        "subtitle": "Público · Backend",
        "description": "Discussões sobre APIs assíncronas, SQLAlchemy, HTMX e arquitetura em produção.",
        "members_count": 328,
        "joined": True,
        "image_url": "https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=640&q=80&auto=format&fit=crop",
        "members": [{"name": "Heitor Silva"}, {"name": "Ana Costa"}, {"name": "Lucas Dias"}],
    },
    {
        "id": 2,
        "title": "Indie Hackers & Micro-SaaS",
        "subtitle": "Público · Produto",
        "description": "Grupo para validar ideias, compartilhar métricas reais e lançar produtos enxutos.",
        "members_count": 194,
        "joined": False,
        "image_url": "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=640&q=80&auto=format&fit=crop",
        "members": [{"name": "Marina Luz"}, {"name": "Pedro Rocha"}, {"name": "Carla Reis"}],
    },
    {
        "id": 3,
        "title": "Clube de Estudos IA",
        "subtitle": "Privado · Engenharia",
        "description": "Encontros semanais sobre agentes, RAG, avaliação de modelos e ferramentas locais.",
        "members_count": 86,
        "joined": False,
        "image_url": "",
        "fallback_text": "IA",
        "members": [{"name": "Bruno Melo"}, {"name": "Julia Paz"}],
    },
]

COLOR_TOKENS = [
    {"name": "Canvas", "css_var": "--hd-bg", "hex": "#0B0C0E / #FAFAFB"},
    {"name": "Surface", "css_var": "--hd-surface", "hex": "#121418 / #FFFFFF"},
    {"name": "Muted", "css_var": "--hd-surface-muted", "hex": "#1E222A / #F2F4F7"},
    {"name": "Border", "css_var": "--hd-border", "hex": "#252932 / #E4E7EC"},
    {"name": "Foreground", "css_var": "--hd-fg", "hex": "#F3F4F6 / #111318"},
    {"name": "Accent", "css_var": "--hd-accent", "hex": "#5E7CE2 / #3B5BDB"},
    {"name": "Success", "css_var": "--hd-success", "hex": "#34D399 / #059669"},
    {"name": "Warning", "css_var": "--hd-warning", "hex": "#FBBF24 / #B45309"},
    {"name": "Danger", "css_var": "--hd-danger", "hex": "#F87171 / #DC2626"},
]


def toast_headers(title: str, description: str = "", variant: str = "success") -> dict[str, str]:
    return hd_toast_headers(title, description, variant)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "tasks": TASKS,
            "tokens": COLOR_TOKENS,
            "products": PRODUCTS,
            "groups": GROUPS,
        },
    )


@app.post("/tasks", response_class=HTMLResponse)
async def create_task(
    request: Request,
    title: str = Form(...),
    priority: str = Form("media"),
):
    global NEXT_ID
    clean_title = title.strip()
    if clean_title:
        TASKS.insert(
            0,
            {"id": NEXT_ID, "title": clean_title, "priority": priority, "done": False},
        )
        NEXT_ID += 1
        headers = toast_headers("Tarefa adicionada", clean_title, "success")
    else:
        headers = toast_headers("Título obrigatório", "Digite um nome para a tarefa.", "danger")

    return templates.TemplateResponse(
        request,
        "partials/task_list.html",
        {"tasks": TASKS},
        headers=headers,
    )


@app.post("/tasks/{task_id}/toggle", response_class=HTMLResponse)
async def toggle_task(request: Request, task_id: int):
    for task in TASKS:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            status_text = "Concluída" if task["done"] else "Reaberta"
            headers = toast_headers(status_text, task["title"], "accent")
            break
    else:
        headers = {}

    return templates.TemplateResponse(
        request,
        "partials/task_list.html",
        {"tasks": TASKS},
        headers=headers,
    )


@app.delete("/tasks/{task_id}", response_class=HTMLResponse)
async def delete_task(request: Request, task_id: int):
    global TASKS
    removed = next((t for t in TASKS if t["id"] == task_id), None)
    TASKS = [t for t in TASKS if t["id"] != task_id]
    headers = (
        toast_headers("Tarefa removida", removed["title"], "danger")
        if removed
        else {}
    )
    return templates.TemplateResponse(
        request,
        "partials/task_list.html",
        {"tasks": TASKS},
        headers=headers,
    )


@app.get("/products", response_class=HTMLResponse)
async def search_products(request: Request, q: str = ""):
    term = q.strip().lower()
    filtered = [
        p
        for p in PRODUCTS
        if not term
        or term in p["title"].lower()
        or term in p["subtitle"].lower()
        or term in p["description"].lower()
    ]
    return templates.TemplateResponse(
        request,
        "partials/products_grid.html",
        {"products": filtered},
    )


@app.post("/cart/{product_id}", response_class=HTMLResponse)
async def add_to_cart(product_id: int):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        return HTMLResponse("", status_code=404)
    return HTMLResponse(
        "",
        headers=toast_headers(
            "Adicionado ao carrinho",
            f"{product['title']} ({product['price']})",
            "success",
        ),
    )


@app.post("/groups/{group_id}/toggle", response_class=HTMLResponse)
async def toggle_group(request: Request, group_id: int):
    headers = {}
    for group in GROUPS:
        if group["id"] == group_id:
            group["joined"] = not group["joined"]
            group["members_count"] += 1 if group["joined"] else -1
            if group["joined"]:
                headers = toast_headers("Você entrou no grupo", group["title"], "success")
            else:
                headers = toast_headers("Você saiu do grupo", group["title"], "accent")
            break
    return templates.TemplateResponse(
        request,
        "partials/groups_grid.html",
        {"groups": GROUPS},
        headers=headers,
    )
