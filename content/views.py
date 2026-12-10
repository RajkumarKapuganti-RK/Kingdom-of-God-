from django.contrib import messages
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.core.paginator import Paginator
from .forms import ContactForm
from .models import Article, Announcement, Banner, Category, GalleryAlbum, StaticPage, Testimonial, Video, WebsiteSettings


def common_context():
    return {
        'site_settings': WebsiteSettings.objects.first(),
        'nav_pages': StaticPage.objects.filter(is_published=True)[:6],
    }

def home(request):
    now = timezone.now()
    context = common_context()
    context.update({
        'banner': Banner.objects.filter(is_active=True).order_by('-updated_at').first(),
        'featured_articles': Article.objects.filter(status='published', published_at__lte=now, featured=True).select_related('category')[:3],
        'latest_articles': Article.objects.filter(status='published', published_at__lte=now).select_related('category')[:6],
        'announcements': Announcement.objects.filter(is_published=True, starts_at__lte=now).filter(Q(ends_at__isnull=True) | Q(ends_at__gte=now))[:3],
        'albums': GalleryAlbum.objects.filter(is_published=True).prefetch_related('images')[:3],
        'videos': Video.objects.filter(is_published=True)[:2],
        'testimonials': Testimonial.objects.filter(is_approved=True)[:3],
    })
    return render(request, 'content/home.html', context)

def article_list(request):
    articles = Article.objects.filter(status='published', published_at__lte=timezone.now()).select_related('category')
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()
    if query:
        articles = articles.filter(Q(title__icontains=query) | Q(summary__icontains=query) | Q(body__icontains=query) | Q(tags__name__icontains=query)).distinct()
    if category:
        articles = articles.filter(category__slug=category)
    page_obj = Paginator(articles, 9).get_page(request.GET.get('page'))
    context = common_context(); context.update({'page_obj': page_obj, 'categories': Category.objects.all(), 'query': query, 'selected_category': category})
    return render(request, 'content/article_list.html', context)

def article_detail(request, slug):
    article = get_object_or_404(Article.objects.select_related('category').prefetch_related('tags'), slug=slug, status='published', published_at__lte=timezone.now())
    context = common_context(); context.update({'article': article, 'related': Article.objects.filter(status='published', published_at__lte=timezone.now(), category=article.category).exclude(pk=article.pk)[:3] if article.category else []})
    return render(request, 'content/article_detail.html', context)

def page_detail(request, slug):
    page = get_object_or_404(StaticPage, slug=slug, is_published=True)
    context = common_context(); context['page'] = page
    return render(request, 'content/page_detail.html', context)

def announcements(request):
    now = timezone.now()
    items = Announcement.objects.filter(is_published=True, starts_at__lte=now).filter(Q(ends_at__isnull=True) | Q(ends_at__gte=now))
    context = common_context(); context['announcements'] = items
    return render(request, 'content/announcements.html', context)

def gallery(request):
    context = common_context(); context['albums'] = GalleryAlbum.objects.filter(is_published=True).prefetch_related('images')
    return render(request, 'content/gallery.html', context)

def album_detail(request, slug):
    album = get_object_or_404(GalleryAlbum.objects.prefetch_related('images'), slug=slug, is_published=True)
    context = common_context(); context['album'] = album
    return render(request, 'content/album_detail.html', context)

def video_gallery(request):
    context = common_context(); context['videos'] = Video.objects.filter(is_published=True)
    return render(request, 'content/videos.html', context)

def contact(request):
    context = common_context()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save(); messages.success(request, 'Thank you. Your message has been sent to the website administrators.')
            return redirect('contact')
    else: form = ContactForm()
    context['form'] = form
    return render(request, 'content/contact.html', context)

def robots(request):
    from django.http import HttpResponse
    return HttpResponse('User-agent: *\nAllow: /\nDisallow: /admin/\nSitemap: /sitemap.xml\n', content_type='text/plain')
