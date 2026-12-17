from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic.base import RedirectView

# Wagtail
from wagtail import urls as wagtail_urls
from wagtail.admin import urls as wagtailadmin_urls
from wagtail.documents import urls as wagtaildocs_urls

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('admin/', include(wagtailadmin_urls)),
    path('documents/', include(wagtaildocs_urls)),

    re_path(r'', include(wagtail_urls)),
]

if settings.DEBUG:
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns

    urlpatterns += (
        staticfiles_urlpatterns()
    ) # Tells Gunicorn where Static files are in dev mode
    urlpatterns += static(
        settings.MEDIA_URL + 'images/', document_root=settings.MEDIA_ROOT / 'images'
    )
    urlpatterns += [
        path(
            'favicon.ico',
            RedirectView.as_view(url=settings.STATIC_URL + 'core/images/favicon.ico'),
        )
    ]