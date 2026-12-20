from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Field, HTML
from django.shortcuts import get_object_or_404
from apps.models import *
from sistem_info_aliansa.core.base_form import BaseModelForm
from custome.models import *

# ====================== Base Form Classes ===============================
class FormMun(BaseModelForm):
    class Meta:
        model = Municipio
        fields = ['id','naran','obs','posisaun'] 

