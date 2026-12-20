from django.urls import path
from . import views
urlpatterns = [
    path('page/report', views.pagina_report_admin, name='page_relatorio'),
    path('page/relatorio/<str:data_inicio>/<str:data_fim>', views.report_poriodo, name='report_poriodo'),
    path('chart/total_atividade', views.report_total_atividade_kata_fulan_base_periodo, name='chart_atv_progres')
]