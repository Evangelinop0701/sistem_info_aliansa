from django.urls import path
from . import views

urlpatterns = [
    # Gerente URLs
    path('gerente/list', views.gerente_list, name='gerente_list'),     
    path('gerente/add/', views.add_gerente, name='add_gerente'),
    path('gerente/edit/<uuid:hashed>/', views.edit_gerente, name='edit_gerente'),
    path('gerente/delete/<uuid:hashed>/', views.delete_gerente, name='delete_gerente'),

    # =================== url kandidatu ==========================
    path('kandidatu/', views.kandidatu_list, name='kandidatu_list'),
    path('kandidatu/add/', views.add_kandidatu, name='add_kandidatu'),
    path('kandidatu/edit/<uuid:hashed>/', views.edit_kandidatu, name='edit_kandidatu'),
    path('kandidatu/delete/<uuid:hashed>/', views.delete_kandidatu, name='delete_kandidatu'),

    path('detallu/member/<uuid:hashed>', views.detallu_kandidatu, name='detallu_kandidatu'),
    path('ofisial/member', views.offisial_memeber, name='offisial_memeber'),


    # =================== url kandidatu ==========================
    path('page/kandidatu', views.page_kandidatu, name='page_kandidatu'),
    path('kandidatu/doc/<uuid:hashed>/', views.selesaun_dokumentos_list, name='selesaun_dokumentos_list'),
    path('kandidatu/doc/add/<uuid:hashed>', views.add_selesaun_dokumentos, name='add_selesaun_dokumentos'),
    path('kandidatu/doc/edit/<uuid:hashed>/', views.edit_selesaun_dokumentos, name='edit_selesaun_dokumentos'),
    path('kandidatu/doc/delete/<uuid:hashed>/', views.delete_selesaun_dokumentos, name='delete_selesaun_dokumentos'),
    path('verifikasaun/doc/ativo/<uuid:hashed>/', views.verifikasaun_dokumentos, name='verifikasaun_dokumentos_ativo'),
    path('verifikasaun/doc/kansela/<uuid:hashed>/', views.kansela_verifikasaun_dokumentos, name='verifikasaun_dokumentos_kansela'),

    # =================== url atividade ==========================
    path('atividade/', views.atividade_list, name='atividade_list'),
    path('atividade/add/', views.add_atividade, name='add_atividade'),
    path('atividade/edit/<uuid:hashed>/', views.edit_atividade, name='edit_atividade'),
    path('atividade/delete/<uuid:hashed>/', views.delete_atividade, name='delete_atividade'),
    path('atividade/kandidatu/', views.atividade_list_kandidatu, name='atv_kandidatu'),

    # =================== url documento ==========================
    path('documentos/', views.documentos_list, name='documentos_list'),
    path('documentos/add/', views.add_documentos, name='add_documentos'),
    path('documentos/edit/<uuid:hashed>/', views.edit_documentos, name='edit_documentos'),
    path('documentos/delete/<uuid:hashed>/', views.delete_documentos, name='delete_documentos'),
    path('documentos/update/status/true/<uuid:hashed>/', views.update_status_documentos_true, name='update_status_true'),
    path('documentos/update/status/false/<uuid:hashed>/', views.update_status_documentos_false, name='update_status_false'),

    # =========== url periodo ==============
    path('periodo/', views.periodo_list, name='periodo_list'),
    path('periodo/add/', views.add_periodo, name='add_periodo'),
    path('periodo/edit/<uuid:hashed>/', views.edit_periodo, name='edit_periodo'),
    path('periodo/delete/<uuid:hashed>/', views.delete_periodo, name='delete_periodo'),
    path('update/status/periodo/<uuid:hashed>/', views.update_status_periodo, name='update_status_periodo'),

  # =================== url posisaun ==========================
    path('posisaun/', views.posisaun_list, name='posisaun_list'),
    path('posisaun/add/', views.add_posisaun, name='add_posisaun'),
    path('posisaun/edit/<uuid:hashed>/', views.edit_posisaun, name='edit_posisaun'),
    path('posisaun/delete/<uuid:hashed>/', views.delete_posisaun, name='delete_posisaun'),

  # =================== url kriteria apk ==========================
    path('kriteria_apk/', views.kriteria_apk_list, name='kriteria_apk_list'),
    path('kriteria_apk/add/', views.add_kriteria_apk, name='add_kriteria_apk'),
    path('kriteria_apk/edit/<uuid:hashed>/', views.edit_kriteria_apk, name='edit_kriteria_apk'),
    path('kriteria_apk/delete/<uuid:hashed>/', views.delete_kriteria_apk, name='delete_kriteria_apk'),

  # =================== url kriteria apk ==========================
    path('perguntas/', views.perguntas_list, name='perguntas_list'),
    path('perguntas/add/', views.add_perguntas, name='add_perguntas'),
    path('perguntas/edit/<uuid:hashed>/', views.edit_perguntas, name='edit_perguntas'),
    path('perguntas/delete/<uuid:hashed>/', views.delete_perguntas, name='delete_perguntas'),

   # =================== url kriteria apk ==========================
    path('apk/list/', views.apk_list, name='apk_list'),
    path('apk/add/', views.add_apk, name='add_apk'),
    path('apk/edit/<uuid:hashed>/', views.edit_apk, name='edit_apk'),
    path('apk/delete/<uuid:hashed>/', views.delete_apk, name='delete_apk'),
    path('apk/update/status/<uuid:hashed>/', views.ativo_status_apk, name='ativo_status_apk'),


       # =================== url kriteria apk ==========================
    path('apk/aplikantes/', views.apk_list_view, name='apk_list_view'),
    path('applay_apk/add/<uuid:hashed>', views.add_applay_apk, name='add_applay_apk'),
    path('applay_apk/edit/<uuid:hashed>/', views.edit_applay_apk, name='edit_applay_apk'),
    path('applay_apk/delete/<uuid:hashed>/', views.delete_applay_apk, name='delete_applay_apk'), 
    path('applay_apk/view/', views.view_applay_apk, name='view_applay_apk'), 
    path('applay_apk/detallu/<uuid:hashed>/', views.detallu_apk, name='detallu_apk'), 
    path('applay_apk/verifikasaun/<uuid:hashed>/', views.verfikisaun_aplikantes_detallu, name='verifica_apk'), 

    # =================== url kriteria apk ==========================
    path('resposta_perguntas/<uuid:hashed>/', views.add_resposta_pergunta, name='resposta_perguntas'),
    path('resposta_perguntas/edit/<uuid:hashed>/', views.edit_resposta_pergunta, name='edit_resposta_pergunta'),
    path('resposta_perguntas/delete/<uuid:hashed>/', views.delete_resposta_pergunta, name='delete_resposta_pergunta'),
    path('resposta_perguntas/coresaun/ai/<uuid:hashed>/', views.coresaun_ho_ai, name='coresaun_ho_ai'),
    path('resposta_perguntas/coresaun/ai/all/<uuid:hashed>/', views.coresaun_ho_ai_all, name='coresaun_ho_ai_all'),


    # =================== url entrevista ==================================
    path('entrevista/list/', views.entrevista_list, name='entrevista_list'),
    path('entrevista/update/<uuid:hashed>/', views.update_data_entrevista, name='update_data_entrevista'),
    path('entrevista/fase/entrevista/<uuid:hashed>/', views.fase_entrevista, name='fase_entrevista'),

    # =================== url treinamentu ==================================
    path('treinamentu/', views.treinamentu_list, name='treinamentu_list'),
    path('treinamentu/add/', views.add_treinamentu, name='add_treinamentu'),
    path('treinamentu/edit/<uuid:hashed>/', views.edit_treinamentu, name='edit_treinamentu'),
    path('treinamentu/delete/<uuid:hashed>/', views.delete_treinamentu, name='delete_treinamentu'), 

    # =================== url presenta ==================================
    path('page/presensa', views.page_presensa, name='page_presensa'),
    path('presensa/list/<uuid:hashed>', views.presensa_list, name='presensa_list'),
    path('presensa/add/<uuid:hashed>', views.add_presensa, name='add_presensa'),
    path('presensa/edit/<uuid:hashed>/', views.edit_presensa, name='edit_presensa'),
    path('presensa/delete/<uuid:hashed>/', views.delete_presensa, name='delete_presensa'), 


    # =================== url programa ==================================
    path('programa/', views.programa_list, name='programa_list'),
    path('programa/add/', views.add_programa, name='add_programa'),
    path('programa/edit/<uuid:hashed>/', views.edit_programa, name='edit_programa'),
    path('programa/delete/<uuid:hashed>/', views.delete_programa, name='delete_programa'), 

    # =================== url progres atividade ==================================
    path('progres-atv/', views.progres_atv_list, name='progres_atv_list'),
    path('progres-atv/add/', views.add_progres_atv, name='add_progres_atv'),
    path('progres-atv/edit/<uuid:hashed>/', views.edit_progres_atv, name='edit_progres_atv'),
    path('progres-atv/delete/<uuid:hashed>/', views.delete_progres_atv, name='delete_progres_atv'), 

]