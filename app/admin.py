from django.contrib import admin
from .models import Project, Skill


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "kicker", "featured", "stack")
    list_filter = ("featured",)
    list_display_links = ("title",)
    search_fields = ("title", "description", "stack", "kicker")
    list_editable = ("featured",)
    ordering = ("-featured", "id")
    fieldsets = (
        ("Project identity", {"fields": ("title", "kicker", "featured")}),
        ("Description", {"fields": ("description", "highlights")}),
        ("Technology", {"fields": ("stack",)}),
        ("Media", {"fields": ("image",)}),
        ("Links", {"fields": ("github_link", "live_demo")}),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "level")
    list_display_links = ("name",)
    list_editable = ("level",)
    search_fields = ("name",)
    ordering = ("name",)


admin.site.site_header = "Portfolio Administration"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage portfolio content"
