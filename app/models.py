from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=100)
    kicker = models.CharField(max_length=80, blank=True)
    description = models.TextField()
    highlights = models.TextField(blank=True, help_text="One point per line.")
    stack = models.CharField(max_length=200, blank=True, help_text="Comma-separated.")
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    github_link = models.URLField(blank=True, null=True)
    live_demo = models.URLField(blank=True, null=True)
    featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['-featured', 'id']

    def __str__(self):
        return self.title

    @property
    def stack_list(self):
        return [item.strip() for item in self.stack.split(',') if item.strip()]

    @property
    def highlight_list(self):
        return [line.strip() for line in self.highlights.splitlines() if line.strip()]

class Skill(models.Model):
    name = models.CharField(max_length=50)
    level = models.CharField(max_length=20)

    def __str__(self):
        return self.name
