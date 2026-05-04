from django.db import models
from django.utils import timezone


class Profile(models.Model):
    """Site-wide profile information displayed on the homepage."""
    full_name = models.CharField(max_length=100, default='Your Name')
    tagline = models.CharField(
        max_length=200,
        default='Computer Science Engineering Student'
    )
    bio = models.TextField(
        default='Tell your story here...'
    )
    email = models.EmailField(default='your@email.com')
    phone = models.CharField(max_length=20, blank=True, default='')
    location = models.CharField(max_length=100, blank=True, default='')
    resume_file = models.FileField(upload_to='resumes/', blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    github_url = models.URLField(blank=True, default='')
    linkedin_url = models.URLField(blank=True, default='')
    twitter_url = models.URLField(blank=True, default='')
    dribbble_url = models.URLField(blank=True, default='')

    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profile'

    def __str__(self):
        return self.full_name


class Skill(models.Model):
    """A skill grouped by category (no auto proficiency needed)."""
    CATEGORY_CHOICES = [
        ('languages', 'Languages'),
        ('frontend', 'Frontend'),
        ('backend', 'Backend'),
        ('databases', 'Databases'),
        ('tools', 'Tools'),
        ('concepts', 'Concepts'),
    ]

    name = models.CharField(max_length=60)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='languages')
    icon = models.CharField(max_length=50, blank=True, default='', help_text='Emoji or icon class')
    order = models.PositiveIntegerField(default=0, help_text='Lower numbers appear first')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['category', 'order', 'name']
        verbose_name = 'Skill'
        verbose_name_plural = 'Skills'

    def __str__(self):
        return f'{self.name}'


class Project(models.Model):
    """A portfolio project."""
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]

    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=160, unique=True)
    description = models.TextField()
    short_description = models.CharField(max_length=250, blank=True, default='')
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    technologies = models.CharField(max_length=300, help_text='Comma-separated, e.g. Spring Boot, React, MySQL')
    github_url = models.URLField(blank=True, default='')
    live_url = models.URLField(blank=True, default='')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='published')
    featured = models.BooleanField(default=False, help_text='Show prominently on homepage')
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    order = models.PositiveIntegerField(default=0, help_text='Lower numbers appear first')

    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Project'
        verbose_name_plural = 'Projects'

    def __str__(self):
        return self.title

    def get_technology_list(self):
        """Return technologies as a Python list."""
        return [t.strip() for t in self.technologies.split(',') if t.strip()]


class Experience(models.Model):
    """Education entry."""
    title = models.CharField(max_length=150)
    institution = models.CharField(max_length=150)
    description = models.TextField(blank=True, default='')
    start_year = models.CharField(max_length=4)
    end_year = models.CharField(max_length=4, blank=True, default='', help_text='Leave blank if current')
    location = models.CharField(max_length=150, blank=True, default='')
    is_current = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0, help_text='Lower numbers appear first')

    class Meta:
        ordering = ['-start_year', 'order']
        verbose_name = 'Education'
        verbose_name_plural = 'Education'

    def __str__(self):
        return f'{self.title} at {self.institution}'


class Certification(models.Model):
    """Professional certification."""
    name = models.CharField(max_length=200)
    issuer = models.CharField(max_length=150, blank=True, default='')
    year = models.CharField(max_length=4, blank=True, default='')
    url = models.URLField(blank=True, default='', help_text='Credential verification link')
    order = models.PositiveIntegerField(default=0, help_text='Lower numbers appear first')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', '-year']
        verbose_name = 'Certification'
        verbose_name_plural = 'Certifications'

    def __str__(self):
        return self.name


class Leadership(models.Model):
    """Leadership roles and extracurricular activities."""
    role = models.CharField(max_length=150)
    organization = models.CharField(max_length=150)
    description = models.TextField()
    start_year = models.CharField(max_length=4, blank=True, default='')
    end_year = models.CharField(max_length=4, blank=True, default='', help_text='Leave blank if current')
    is_current = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0, help_text='Lower numbers appear first')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Leadership'
        verbose_name_plural = 'Leadership'

    def __str__(self):
        return f'{self.role} - {self.organization}'


class Interest(models.Model):
    """Personal interests and hobbies."""
    name = models.CharField(max_length=100, unique=True)
    icon = models.CharField(max_length=50, blank=True, default='', help_text='Emoji')
    description = models.CharField(max_length=200, blank=True, default='')
    order = models.PositiveIntegerField(default=0, help_text='Lower numbers appear first')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Interest'
        verbose_name_plural = 'Interests'

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    """Message submitted through the contact form."""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Message'
        verbose_name_plural = 'Contact Messages'

    def __str__(self):
        return f'{self.subject} - {self.name}'
