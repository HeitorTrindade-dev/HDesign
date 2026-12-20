import json
from pathlib import Path
from typing import Any
from jinja2 import ChoiceLoader, Environment, FileSystemLoader

HDESIGN_DIR = Path(__file__).resolve().parent
HDESIGN_STATIC_DIR = HDESIGN_DIR / "static"
HDESIGN_TEMPLATES_DIR = HDESIGN_DIR / "templates"


def configure_hdesign(
    app: Any,
    app_templates_dir: str | Path | None = None,
    static_url: str = "/hdesign/static",
    accent: str | None = None,
    accent_hover: str | None = None,
):
    """Mount HDesign static assets on a FastAPI app and return a Jinja2Templates
    instance that can extend `hdesign/base.html` and import `hdesign/components.html`.
    """
    from fastapi.staticfiles import StaticFiles
    from fastapi.templating import Jinja2Templates

    app.mount(static_url, StaticFiles(directory=str(HDESIGN_STATIC_DIR)), name="hdesign_static")

    loaders = []
    if app_templates_dir is not None:
        loaders.append(FileSystemLoader(str(app_templates_dir)))
    loaders.append(FileSystemLoader(str(HDESIGN_TEMPLATES_DIR)))

    env = Environment(loader=ChoiceLoader(loaders), autoescape=True)
    env.globals["hdesign_static"] = static_url
    env.globals["hdesign_accent"] = accent
    env.globals["hdesign_accent_hover"] = accent_hover
    return Jinja2Templates(env=env)


def configure_flask(
    app: Any,
    static_url: str = "/hdesign/static",
    accent: str | None = None,
    accent_hover: str | None = None,
):
    """Register HDesign static files and Jinja2 templates on a Flask app."""
    from flask import Blueprint

    bp = Blueprint(
        "hdesign",
        __name__,
        static_folder=str(HDESIGN_STATIC_DIR),
        static_url_path=static_url,
        template_folder=str(HDESIGN_TEMPLATES_DIR),
    )
    app.register_blueprint(bp)
    app.jinja_env.globals["hdesign_static"] = static_url
    app.jinja_env.globals["hdesign_accent"] = accent
    app.jinja_env.globals["hdesign_accent_hover"] = accent_hover
    return app


def hd_toast_headers(
    title: str,
    description: str = "",
    variant: str = "success",
) -> dict[str, str]:
    """Build an HTMX `HX-Trigger` header that displays an HDesign Toast on the client."""
    payload = {"hd-toast": {"title": title, "description": description, "variant": variant}}
    return {"HX-Trigger": json.dumps(payload)}
