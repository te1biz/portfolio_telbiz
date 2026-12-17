from django.db import models


class Skill(models.Model):
    name = models.CharField("Навык", max_length=50)
    category = models.CharField("Категория", max_length=50, default="Backend")

    def __str__(self):
        return f"{self.name} ({self.category})"


class Project(models.Model):
    title = models.CharField("Название", max_length=120)
    description = models.TextField("Описание")
    stack = models.CharField("Стек", max_length=200, help_text="Например: Python, Django, Git")
    github_url = models.URLField("Ссылка на GitHub", blank=True)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class SocialLink(models.Model):
    name = models.CharField("Платформа", max_length=50, help_text="Например: GitHub, Telegram, Discord")
    url = models.URLField("Ссылка")

    def __str__(self):
        return self.name