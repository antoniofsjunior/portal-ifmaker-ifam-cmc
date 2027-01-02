from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Rotas de todas as páginas do Portal IFMaker
    path('', views.home, name='home'),
    path('sobre/', views.about, name='about'),
    path('iniciativas/', views.iniciativas, name='iniciativas'),
    path('iniciativas/<slug:slug>/', views.iniciativa_detalhe, name='iniciativa_detalhe'),
    path('cultura-maker/', views.cultura_maker, name='cultura_maker'),
    path('noticias/', views.noticias, name='noticias'),
    path('artigos/', views.artigos, name='artigos'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)