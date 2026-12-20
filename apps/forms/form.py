from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Field, HTML
from django.shortcuts import get_object_or_404
from apps.models import *
from sistem_info_aliansa.core.base_form import BaseModelForm
from apps.models import *
from custome.models import *

# ====================== Base Form Classes ===============================
class FormGerente(BaseModelForm):
    class Meta:
        model = Gerente
        fields = ['name','sex','pob','dob','posisaun','adress','mun','postu','suco','aldeia','no_tlf','email','photo'] 


class FormKandidatu(BaseModelForm):
    class Meta:
        model = Kandidatu
        fields = ['name','sex','idade','adress', 'dob', 'email','is_use_fb','id_facebook','estadu_civil','no_tlf','mun','postu','suco','aldeia','photo'] 


class FormDoc(BaseModelForm):
    class Meta:
        model = Documentos
        fields = ['name', 'obs','is_active'] 

class FormPeriodo(BaseModelForm):
    class Meta:
        model = Periodo
        fields = ['periodo','is_active'] 

class FormPosisaun(BaseModelForm):
    class Meta:
        model = Posisaun
        fields = ['name'] 

class FormKriteriaApk(BaseModelForm):
    class Meta:
        model = KriteriaAplikasaun
        fields = ['name','dsc'] 

class FormPergunta(BaseModelForm):
    class Meta:
        model = Perguntas
        fields = ['perguntas','is_active'] 

class FormAplay(BaseModelForm):
    class Meta:
        model = AplayAplikasaun
        fields = ['aplikasaun','kandidatu','data_aplika'] 

class FormUpdateDataEntrevista(BaseModelForm):
    class Meta:
        model = Entrevista
        fields = ['data_entrevista'] 

class FormEntrevista(BaseModelForm):
    class Meta:
        model = Entrevista
        fields = ['data_entrevista', 'obs', 'is_active', 'score', 'is_selected'] 

class FormTreinamentu(BaseModelForm):
    class Meta:
        model = TreinamentuModul
        fields = ['naran_modul', 'ktg', 'file_modul', 'obs','is_active'] 

class FormPrograma(BaseModelForm):
    class Meta:
        model = Programa
        fields = ['gerente', 'name','deskrisaun'] 