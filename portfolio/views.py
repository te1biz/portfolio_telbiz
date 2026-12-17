from django.shortcuts import render, get_object_or_404
from .models import Project, Skill, SocialLink


def index(request):
    context = {
        "projects": Project.objects.all(),
        "skills": Skill.objects.all(),
        "links": SocialLink.objects.all(),
    }
    return render(request, "portfolio/index.html", context)


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, "portfolio/project_detail.html", {"project": project})