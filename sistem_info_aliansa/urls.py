"""
URL configuration for sistem_info_aliansa project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from django.views.generic.base import TemplateView
from django.contrib.auth.views import LoginView, LogoutView

admin.site.site_header = "Pagina Admistrador"
admin.site.site_title = "Pagina Admistrador"
admin.site.index_title = "Bemvindo Pagina Admistrador"

urlpatterns = [
    path('', include('paginas_info.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='auth/login.html'), name='login'),
    path('logout/', TemplateView.as_view(template_name='auth/logout.html'), name='logout'),
    path('logout/comfirm', TemplateView.as_view(template_name='auth/logout_confirm.html'), name='logout-confirm'),
    path('admin/', admin.site.urls),
    path('home/', include('mainApp.urls')),
    path('custome/', include('custome.urls')),
    path('apps/', include('apps.urls')),
    path('user/', include('user.urls')),
    path('summernote/', include('django_summernote.urls')),
    path('smart_selects/', include('smart_selects.urls')),
    path('report/', include('report.urls')),
]

# Serve static files in development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
