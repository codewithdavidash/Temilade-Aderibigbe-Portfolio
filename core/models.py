from django.db import models
from django.utils.text import slugify

class Profile(models.Model):
    """Main identity and contact information for the system."""
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100, help_text="e.g. Senior Fullstack Engineer")
    bio = models.TextField()
    profile_picture = models.ImageField(upload_to='profile/', help_text="Upload 2.jpeg here")
    email = models.EmailField()
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    resume = models.FileField(upload_to='docs/', blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} | SYSTEM_ID: {self.id}"

class Skill(models.Model):
    """Technical stack breakdown."""
    CATEGORY_CHOICES = [
        ('Languages', 'Languages'),
        ('Frameworks', 'Frameworks'),
        ('Tools', 'Tools/DevOps'),
        ('Cloud', 'Cloud Infrastructure'),
    ]
    name = models.CharField(max_length=50)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    proficiency = models.IntegerField(help_text="0-100 scale")

    def __str__(self):
        return f"{self.name} // {self.category}"

class Project(models.Model):
    """Specific builds and deployments."""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    thumbnail = models.ImageField(upload_to='projects/')
    tech_stack = models.CharField(max_length=200, help_text="Comma-separated: Django, React, Docker")
    github_link = models.URLField(blank=True)
    live_link = models.URLField(blank=True)
    created_at = models.DateField(auto_now_add=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"DEPLOYMENT: {self.title}"

class Experience(models.Model):
    """Professional runtime history."""
    company = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)
    description = models.TextField(help_text="Use bullet points or technical overview")

    class Meta:
        verbose_name_plural = "Experience"
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.role} @ {self.company}"