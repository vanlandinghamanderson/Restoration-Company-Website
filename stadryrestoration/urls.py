from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Sitemaps
from django.contrib.sitemaps.views import sitemap
from core.sitemaps import *

sitemaps = {
    'static': StaticSiteMap,
    'services': ServiceSiteMap,
    'posts': PostSiteMap,
}

urlpatterns = [
    path('sitemaps.xml/', sitemap, {'sitemaps':sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)