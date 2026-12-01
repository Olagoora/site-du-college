from django.core.management.base import BaseCommand
from django.db import transaction

from application.models import (
    Menu,
    Rubrique,
    Navigation,
    SousNavigation
)

class Command(BaseCommand):
    help = "Importe le menu historique dans college_dynamic"

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Affiche ce qui sera importÃ© sans modifier la base.",
        )

    def handle(self, *args, **options):
        dry_run = options["dry_run"]

        menu_items = [
            {
                "id": 122,
                "title": "ACCES & CONTACT",
                "children": [
                    {"id": 69, "title": "CONTACTS - ACCES"},
                ],
            },
            {
                "id": 1,
                "title": "Lâ€™Ã‰TABLISSEMENT",
                "children": [
                    {
                        "id": 2,
                        "title": "FONCTIONNEMENT",
                        "children": [
                            {"id": 77, "title": "Conseil dâ€™administration"},
                            {"id": 124, "title": "RÃ¨glement intÃ©rieur"},
                            {"id": 78, "title": "SÃ©curitÃ©"},
                        ],
                    },
                    {"id": 70, "title": "PERSONNELS"},
                    {"id": 103, "title": "PROJET Dâ€™ETABLISSEMENT"},
                    {"id": 118, "title": "SECTORISATION"},
                    {"id": 140, "title": "VISITE VIRTUELLE"},
                ],
            },
            {
                "id": 3,
                "title": "PÃ‰DAGOGIE",
                "children": [
                    {
                        "id": 12,
                        "title": "CDI",
                        "children": [
                            {"id": 56, "title": "Informations pratiques"},
                        ],
                    },
                    {
                        "id": 32,
                        "title": "EXAMENS ET CERTIFICATIONS",
                        "children": [
                            {"id": 33, "title": "D.N.B."},
                        ],
                    },
                    {
                        "id": 128,
                        "title": "MATIÃˆRES DISCIPLINAIRES",
                        "children": [
                            {"id": 67, "title": "Allemand"},
                            {"id": 91, "title": "Arts plastiques"},
                            {"id": 58, "title": "EPS"},
                            {"id": 4, "title": "FranÃ§ais"},
                            {"id": 5, "title": "Histoire-GÃ©o"},
                            {"id": 121, "title": "Italien"},
                            {"id": 7, "title": "Langues vivantes"},
                            {"id": 9, "title": "Physique Chimie"},
                            {"id": 8, "title": "SVT"},
                        ],
                    },
                    {
                        "id": 129,
                        "title": "OPTIONS ET CLASSES Ã€ PROJET",
                        "children": [
                            {"id": 154, "title": "Classe astronomie"},
                            {"id": 133, "title": "Classe bilangue anglais-allemand"},
                            {"id": 130, "title": "Classe Danse"},
                            {"id": 132, "title": "Classe DÃ©fense et SÃ©curitÃ© Globale"},
                            {"id": 141, "title": "Classe vÃ©lo"},
                            {"id": 36, "title": "LCA - Latin"},
                            {"id": 126, "title": "Sciences expertes"},
                            {"id": 123, "title": "Section Sportive"},
                            {"id": 125, "title": "ThÃ©Ã¢tre"},
                        ],
                    },
                    {"id": 156, "title": "PAS"},
                    {"id": 117, "title": "ULIS"},
                    {
                        "id": 14,
                        "title": "VOYAGES ET SORTIES",
                        "children": [
                            {"id": 101, "title": "Sorties"},
                            {"id": 109, "title": "Voyages scolaires"},
                        ],
                    },
                ],
            },
            {
                "id": 84,
                "title": "VIE AU COLLÃˆGE",
                "children": [
                    {
                        "id": 116,
                        "title": "CLUBS & ATELIERS",
                        "children": [
                            {"id": 143, "title": "Club arts"},
                            {"id": 145, "title": "Club Ã©checs"},
                            {"id": 152, "title": "Club jardin"},
                            {"id": 142, "title": "Club journal"},
                            {"id": 144, "title": "Club sciences"},
                        ],
                    },
                    {
                        "id": 115,
                        "title": "ENGAGEMENT DES Ã‰LÃˆVES ET VIE CITOYENNE",
                        "children": [
                            {"id": 135, "title": "Ambassadeurs culture"},
                            {"id": 137, "title": "Cellule bien-Ãªtre et santÃ© mentale"},
                            {"id": 134, "title": "Cellule pHARe"},
                            {"id": 138, "title": "Conseil de la Vie CollÃ©gienne"},
                            {"id": 136, "title": "Eco-dÃ©lÃ©guÃ©s"},
                            {"id": 147, "title": "EgalitÃ© Filles-GarÃ§ons"},
                            {"id": 146, "title": "Radio Camus - les podcasts"},
                        ],
                    },
                    {
                        "id": 71,
                        "title": "FÃ‰DÃˆRATIONS DES PARENTS Dâ€™Ã‰LÃˆVES",
                        "children": [
                            {"id": 86, "title": "INFORMATIONS"},
                            {"id": 74, "title": "REUNIONS"},
                        ],
                    },
                    {"id": 59, "title": "Lâ€™ASSOCIATION SPORTIVE"},
                    {"id": 15, "title": "LA DEMI-PENSION"},
                    {"id": 139, "title": "PARCOURS AVENIR"},
                    {"id": 90, "title": "RENTRÃ‰E SCOLAIRE"},
                ],
            },
        ]

        nombre_menus = len(menu_items)

        nombre_rubriques = sum(
            len(menu.get("children", []))
            for menu in menu_items
        )

        nombre_navigations = sum(
            len(rubrique.get("children", []))
            for menu in menu_items
            for rubrique in menu.get("children", [])
        )

        self.stdout.write(
            f"Menus : {nombre_menus}"
        )

        self.stdout.write(
            f"Rubriques : {nombre_rubriques}"
        )

        self.stdout.write(
            f"Navigations : {nombre_navigations}"
        )

        if dry_run:
            self.stdout.write(
                self.style.WARNING(
                    "DRY-RUN : aucune modification de la base."
                )
            )
            return

        with transaction.atomic(using="default"):

            SousNavigation.objects.using("default").all().delete()
            Navigation.objects.using("default").all().delete()
            Rubrique.objects.using("default").all().delete()
            Menu.objects.using("default").all().delete()

            for menu_index, menu_data in enumerate(menu_items):

                menu = Menu.objects.using("default").create(
                    id=menu_data["id"],
                    nom=menu_data["title"],
                    slug=self.slugify(menu_data["title"]),
                    ordre=menu_index,
                    actif=True,
                )

                for rubrique_index, rubrique_data in enumerate(
                    menu_data.get("children", [])
                ):

                    rubrique = Rubrique.objects.using("default").create(
                        id=rubrique_data["id"],
                        menu=menu,
                        nom=rubrique_data["title"],
                        slug=self.slugify(rubrique_data["title"]),
                        ordre=rubrique_index,
                        actif=True,
                    )

                    for navigation_index, navigation_data in enumerate(
                        rubrique_data.get("children", [])
                    ):

                        Navigation.objects.using("default").create(
                            id=navigation_data["id"],
                            rubrique=rubrique,
                            nom=navigation_data["title"],
                            slug=self.slugify(navigation_data["title"]),
                            ordre=navigation_index,
                            actif=True,
                        )

        self.stdout.write(
            self.style.SUCCESS(
                "Menu importÃ© avec succÃ¨s dans college_dynamic."
            )
        )

    @staticmethod
    def slugify(value):
        import re
        import unicodedata

        value = unicodedata.normalize("NFKD", value)
        value = "".join(
            char for char in value
            if not unicodedata.combining(char)
        )

        value = value.lower()
        value = re.sub(r"[^a-z0-9]+", "-", value)
        value = value.strip("-")

        return value
