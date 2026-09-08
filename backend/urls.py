from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Rotas de todas as páginas do Portal IFMaker
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('sobre/', TemplateView.as_view(template_name='about_us.html'), name='about'),
    path('projetos/', TemplateView.as_view(template_name='projetos.html'), name='projetos'),
    path('cultura-maker/', TemplateView.as_view(template_name='cultura_maker.html'), name='cultura_maker'),
    path('noticias/', TemplateView.as_view(template_name='noticias.html'), name='noticias'),
    path('artigos/', TemplateView.as_view(template_name='artigos.html'), name='artigos'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)