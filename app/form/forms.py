from django import forms

from application.models import Content, Rubrique


class ContentForm(forms.ModelForm):

    class Meta:
        model = Content

        fields = "__all__"

        widgets = {
            "rubrique": forms.Select(
                attrs={
                    "class": "form-control",
                }
            ),

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Titre de l'actualité",
                }
            ),

            "content": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Contenu de l'actualité",
                    "rows": 10,
                }
            ),

            "img": forms.ClearableFileInput(
                attrs={
                    "accept": "image/*",
                    "class": "form-control",
                    "placeholder": "Image",
                }
            ),

            "date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date",
                }
            ),

            "userselect": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input",
                }
            ),

            "lien": forms.HiddenInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Lien",
                }
            ),

            "type": forms.Select(
                attrs={
                    "class": "form-control",
                    "placeholder": "type",
                    "style": "user-select: None",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["rubrique"].queryset = (
            Rubrique.objects
            .using("default")
            .filter(actif=True)
        )

        self.fields["type"].initial = Content.TYPE_CHOICES[1][0]
        self.fields["type"].disabled = True
