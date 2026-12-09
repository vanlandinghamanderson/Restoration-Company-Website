from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Service, Post

class StaticSiteMap(Sitemap):
    def items(self):
        return ['index', 'service_list', 'gallery', 'blog_list', 'about', 'contact']

    def location(self, item):
        return reverse(item)

# Display the Services
class ServiceSiteMap(Sitemap):
    def items(self):
        return Service.objects.filter(is_active=True)


# Display the Blog Posts
class PostSiteMap(Sitemap):
    def items(self):
        return Post.objects.filter(is_published=True)