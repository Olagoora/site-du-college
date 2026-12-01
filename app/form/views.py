from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404
from application.models import Content
from .forms import ContentForm
import secrets

# Create your views here.
# @staff_member_required
def home(request):
    token = secrets.token_urlsafe(24)

    return render(
        request,
        "form/home.html",
        {
            "token": token,
        },
    )

# @staff_member_required
def content_create(request):

    if request.method == "POST":
        form = ContentForm(request.POST, request.FILES)

        if form.is_valid():
            content = form.save(commit=False)
            content.save(using="default")

            return redirect(
                "spip",
                id=content.rubrique_id
            )

    else:
        form = ContentForm()
    
    rubrique = request.POST.get(
        "rubrique", ""
    )

    return render(
        request,
        "form/rubrique/add.html",
        {
            "form": form,
            "rubrique": rubrique,
        }
    )

# @staff_member_required
def content_delete(request, id):
    try:
        content = Content.objects.using("default").get(id=id)
    except Content.DoesNotExist:
        raise Http404("Contenu introuvable.")

    if request.method == "POST":
        rubrique_id = content.rubrique_id
        image = content.img
        image_name = image.name if image else None

        content.delete(using="default")

        if image_name and not Content.objects.using("default").filter(img=image_name).exists():
            image.storage.delete(image_name)

        return redirect(
            "spip",
            id=rubrique_id
        )

    return render(
        request,
        "form/rubrique/delete.html",
        {
            "content": content
        }
    )

# @staff_member_required
def content_update(request, id):
    content = get_object_or_404(Content.objects.using("default"), id=id)

    if request.method == "POST":
        form = ContentForm(request.POST, request.FILES, instance=content)

        if form.is_valid():
            content = form.save(commit=False)
            content.save(using="default")

            return redirect(
                "spip",
                id=content.rubrique_id
            )

    else:
        form = ContentForm(instance=content)

    return render(
        request,
        "form/rubrique/update.html",
        {
            "form": form,
            "content": content
        }
    )
