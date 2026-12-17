from django.contrib import admin
from .models import Project, Skill, SocialLink


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "stack", "created_at")
    search_fields = ("title", "stack")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category")
    list_filter = ("category",)


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ("name", "url")