from django.urls import path
from . import views

urlpatterns = [
    path('', views.firs_page, name='firs_page'),
    path('about/', views.about_us, name='about_us'),
    path('membros/', views.membros, name='membros'),
    path('aplikasaun/', views.aplikasaun, name='apk_page'),
    path('formulario/aplikasaun', views.registo_kandidatu, name='form_aplika'),
    path('formulario/registu', views.registo_membru, name='register'),
    path('pagina/programa/', views.programa, name='page_programa'),
    path('pagina/atividades/', views.atividade_sira, name='page_atividade'),
]