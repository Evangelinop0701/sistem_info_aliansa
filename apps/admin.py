from django.contrib import admin
from import_export.admin import ImportExportModelAdmin

from .models import *


admin.site.register(Kandidatu,ImportExportModelAdmin)
admin.site.register(SelesaunDokumento,ImportExportModelAdmin)
admin.site.register(Entrevista,ImportExportModelAdmin)
admin.site.register(TreinamentuModul,ImportExportModelAdmin)
admin.site.register(PresensaTreinamentu,ImportExportModelAdmin)
admin.site.register(MembroOfisial,ImportExportModelAdmin)
admin.site.register(Gerente, ImportExportModelAdmin)
admin.site.register(Documentos, ImportExportModelAdmin)
admin.site.register(Programa, ImportExportModelAdmin)
admin.site.register(Atividade, ImportExportModelAdmin)
admin.site.register(Trimestre, ImportExportModelAdmin)
admin.site.register(FulanKadaTrimestre, ImportExportModelAdmin)
admin.site.register(WeekAtividade, ImportExportModelAdmin)
admin.site.register(ProgeresuAtividade, ImportExportModelAdmin)
admin.site.register(KriteriaAplikasaun, ImportExportModelAdmin)
admin.site.register(Perguntas, ImportExportModelAdmin)
admin.site.register(Aplikasaun, ImportExportModelAdmin)
admin.site.register(AplayAplikasaun, ImportExportModelAdmin)
admin.site.register(RespostaPerguntas, ImportExportModelAdmin)