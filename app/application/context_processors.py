from .views import get_menu_items


def menu_context(request):
    return {
        "menu_items": get_menu_items(),
        "imported": [
            "application/css/imported/article.css",
            "application/css/imported/recherche.css",
        ],
    }