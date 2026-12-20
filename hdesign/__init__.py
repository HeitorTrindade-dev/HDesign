import json
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from jinja2 import ChoiceLoader, Environment, FileSystemLoader

HDESIGN_DIR = Path(__file__).resolve().parent
HDESIGN_STATIC_DIR = HDESIGN_DIR / "static"
HDESIGN_TEMPLATES_DIR = HDESIGN_DIR / "templates"


def configure_hdesign(
    app: FastAPI,
    app_templates_dir: str | Path | None = None,
    static_url: str = "/hdesign/static",
) -> Jinja2Templates:
    """Mount HDesign static assets and return a Jinja2Templates instance
    that can extend `hdesign/base.html` and import `hdesign/components.html`.
    """
    app.mount(static_url, StaticFiles(directory=str(HDESIGN_STATIC_DIR)), name="hdesign_static")

    loaders = []
    if app_templates_dir is not None:
        loaders.append(FileSystemLoader(str(app_templates_dir)))
    loaders.append(FileSystemLoader(str(HDESIGN_TEMPLATES_DIR)))

    env = Environment(loader=ChoiceLoader(loaders), autoescape=True)
    env.globals["hdesign_static"] = static_url
    return Jinja2Templates(env=env)


def hd_toast_headers(
    title: str,
    description: str = "",
    variant: str = "success",
) -> dict[str, str]:
    """Build an HTMX `HX-Trigger` header that displays an HDesign Toast on the client."""
    payload = {"hd-toast": {"title": title, "description": description, "variant": variant}}
    return {"HX-Trigger": json.dumps(payload)}
