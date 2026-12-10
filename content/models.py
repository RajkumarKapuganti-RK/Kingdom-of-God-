from django.db import models
from django.utils import timezone
from django.utils.text import slugify

class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True

class Category(TimestampedModel):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.CharField(max_length=240, blank=True)
    class Meta:
        ordering = ['name']
        verbose_name_plural = 'categories'
    def save(self, *args, **kwargs):
        if not self.slug: self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    def __str__(self): return self.name

class Tag(TimestampedModel):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=70, unique=True, blank=True)
    def save(self, *args, **kwargs):
        if not self.slug: self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    def __str__(self): return self.name

class Article(TimestampedModel):
    STATUS_CHOICES = [('draft', 'Draft'), ('published', 'Published')]
    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    summary = models.CharField(max_length=320)
    body = models.TextField(help_text='Plain text is supported. Separate paragraphs with blank lines.')
    featured_image = models.ImageField(upload_to='articles/', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='articles')
    tags = models.ManyToManyField(Tag, blank=True, related_name='articles')
    author = models.CharField(max_length=120, blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='draft', db_index=True)
    published_at = models.DateTimeField(default=timezone.now, blank=True)
    featured = models.BooleanField(default=False)
    seo_title = models.CharField(max_length=220, blank=True)
    seo_description = models.CharField(max_length=320, blank=True)
    class Meta:
        ordering = ['-published_at', '-created_at']
        indexes = [models.Index(fields=['status', '-published_at']), models.Index(fields=['slug'])]
    def save(self, *args, **kwargs):
        if not self.slug: self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    @property
    def is_public(self): return self.status == 'published' and self.published_at <= timezone.now()
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('article_detail', kwargs={'slug': self.slug})
    def __str__(self): return self.title

class Announcement(TimestampedModel):
    title = models.CharField(max_length=200)
    message = models.TextField()
    starts_at = models.DateTimeField(default=timezone.now)
    ends_at = models.DateTimeField(blank=True, null=True)
    is_published = models.BooleanField(default=False)
    class Meta: ordering = ['-starts_at']
    def __str__(self): return self.title

class StaticPage(TimestampedModel):
    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True)
    body = models.TextField()
    is_published = models.BooleanField(default=False)
    seo_title = models.CharField(max_length=220, blank=True)
    seo_description = models.CharField(max_length=320, blank=True)
    class Meta: ordering = ['title']
    def __str__(self): return self.title

class GalleryAlbum(TimestampedModel):
    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to='gallery/covers/', blank=True, null=True)
    is_published = models.BooleanField(default=False)
    class Meta: ordering = ['-created_at']
    def save(self, *args, **kwargs):
        if not self.slug: self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    def __str__(self): return self.title

class GalleryImage(TimestampedModel):
    album = models.ForeignKey(GalleryAlbum, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='gallery/images/')
    caption = models.CharField(max_length=220, blank=True)
    alt_text = models.CharField(max_length=220, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    class Meta: ordering = ['sort_order', '-created_at']
    def __str__(self): return self.caption or f'Image {self.pk}'

class Video(TimestampedModel):
    title = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    youtube_url = models.URLField(help_text='Paste an authorized YouTube video URL.')
    is_published = models.BooleanField(default=False)
    @property
    def embed_url(self):
        from urllib.parse import urlparse, parse_qs
        parsed = urlparse(self.youtube_url)
        host = parsed.netloc.lower()
        video_id = ''
        if 'youtu.be' in host:
            video_id = parsed.path.strip('/').split('/')[0]
        elif 'youtube.com' in host:
            if parsed.path == '/watch': video_id = parse_qs(parsed.query).get('v', [''])[0]
            elif parsed.path.startswith(('/embed/', '/shorts/')): video_id = parsed.path.split('/')[2]
        return f'https://www.youtube-nocookie.com/embed/{video_id}' if video_id else ''
    def __str__(self): return self.title

class Banner(TimestampedModel):
    title = models.CharField(max_length=180)
    subtitle = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to='banners/', blank=True, null=True)
    button_text = models.CharField(max_length=50, blank=True)
    button_url = models.CharField(max_length=300, blank=True)
    is_active = models.BooleanField(default=False)
    def __str__(self): return self.title

class Testimonial(TimestampedModel):
    name = models.CharField(max_length=120)
    text = models.TextField()
    attribution = models.CharField(max_length=160, blank=True)
    is_approved = models.BooleanField(default=False)
    def __str__(self): return self.name

class WebsiteSettings(TimestampedModel):
    site_name = models.CharField(max_length=120, default='Calvary Temple')
    tagline = models.CharField(max_length=240, blank=True)
    logo = models.ImageField(upload_to='site/', blank=True, null=True)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    facebook_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    footer_text = models.CharField(max_length=240, blank=True)
    def __str__(self): return self.site_name

class ContactSubmission(TimestampedModel):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField()
    is_reviewed = models.BooleanField(default=False)
    class Meta: ordering = ['-created_at']
    def __str__(self): return f'{self.subject} — {self.name}'
