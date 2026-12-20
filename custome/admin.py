from django.contrib import admin
from import_export.admin import ImportExportModelAdmin

from .models import *


@admin.register(Municipio)
class MunicipioAdmin(ImportExportModelAdmin):
    list_display = (
        'id',
        'naran',
        'posisaun',
        'obs',
    )
    search_fields = ('id', 'naran')
    list_filter = ('posisaun',)


@admin.register(Posto)
class PostoAdmin(ImportExportModelAdmin):
    list_display = (
        'id',
        'naran',
        'municipio_id',
        'obs',
    )
    search_fields = (
        'id',
        'naran',
    )
    list_filter = ('municipio_id',)


@admin.register(Suco)
class SucoAdmin(ImportExportModelAdmin):
    list_display = (
        'id',
        'naran',
        'posto_id',
        'obs',
    )
    search_fields = (
        'id',
        'naran',
    )
    list_filter = ('posto_id',)


@admin.register(Aldeia)
class AldeiaAdmin(ImportExportModelAdmin):
    list_display = (
        'id',
        'naran',
        'suco_id',
        'obs',
    )
    search_fields = (
        'id',
        'naran',
    )
    list_filter = ('suco_id',)


admin.site.register(Periodo)