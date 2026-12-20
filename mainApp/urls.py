from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('404/page', views.gage_404, name='gage_404'),
    path('chart-data/', views.chart_data_progres, name='chart_data_progres'),
    path('total-atividade-trimestre/', views.total_atividade_trimestre, name='total_atividade_trimestre'),
    path('total-membro-chart/', views.total_membro_chart, name='total_membro_chart'),
    path('total-munmbru-sexu-pie/', views.total_membro_mane_feto, name='total_membro_mane_feto'),
    path('total-atividade-periodo/', views.total_atividade_kata_fulan_base_periodo, name='total_atividade_kata_fulan_base_periodo'),
]