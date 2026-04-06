from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from app.sitemaps import PostSitemap  # fixed import

sitemaps = {
    'posts': PostSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app.urls', namespace='blog')),
    path(
        'sitemap.xml',
        sitemap,
        {'sitemaps': sitemaps},
        name='django.contrib.sitemaps.views.sitemap'
    )
]

