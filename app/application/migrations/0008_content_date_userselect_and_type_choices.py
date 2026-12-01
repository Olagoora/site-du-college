from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("application", "0007_alter_content_img"),
    ]

    operations = [
        migrations.AddField(
            model_name="content",
            name="date",
            field=models.DateField(
                blank=True,
                null=True,
                verbose_name="Date d'expiration",
            ),
        ),
        migrations.AddField(
            model_name="content",
            name="userselect",
            field=models.BooleanField(
                default=False,
                verbose_name="Sélectionnabilité de l'utilisateur",
            ),
        ),
        migrations.AlterField(
            model_name="content",
            name="type",
            field=models.CharField(
                choices=[
                    ("rubrique", "Rubrique"),
                    ("content", "Contenu"),
                    ("page", "Page"),
                ],
                default="content",
                max_length=50,
            ),
        ),
    ]
