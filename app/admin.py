from django.contrib import admin
from .models import Project, Skill


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "kicker", "featured", "stack")
    list_filter = ("featured",)


admin.site.register(Skill)
