from flask import Blueprint, render_template, request, session

public_bp = Blueprint(
    "public", __name__, template_folder="templates", static_folder="static"
)


@public_bp.app_template_global()
def t(key: str) -> str:
    # Simple bilingual dictionary (Urdu/English)
    # Roman Urdu for quick prototype
    lang = session.get("lang", "en")
    strings = {
        "en": {
            "app_name": "Saffron Crumbs",
            "home_title": "Freshly Baked Happiness",
            "products": "Products",
            "cart": "Cart",
            "wishlist": "Wishlist",
            "admin": "Admin",
            "toggle_lang": "Urdu",
            "toggle_theme": "Theme",
        },
        "ur": {
            "app_name": "Saffron Crumbs",
            "home_title": "Taaza Bakery ki Khushboo",
            "products": "Products",
            "cart": "Cart",
            "wishlist": "Wishlist",
            "admin": "Admin",
            "toggle_lang": "English",
            "toggle_theme": "Theme",
        },
    }
    return strings.get(lang, strings["en"]).get(key, key)


@public_bp.before_app_request
def handle_prefs():
    # theme and lang from query for quick toggling
    theme = request.args.get("theme")
    lang = request.args.get("lang")
    if theme in {"light", "dark"}:
        session["theme"] = theme
    if lang in {"en", "ur"}:
        session["lang"] = lang


@public_bp.get("/")
def home():
    return render_template("public/home.html")
