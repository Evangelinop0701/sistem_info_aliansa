from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Field, HTML
from apps.models import *
from custome.models import *
from sistem_info_aliansa.core.base_form import *
from django_summernote.widgets import SummernoteWidget

class FormSelesaunDokumentos(BaseModelForm):
    foreignkey_lock = {
        'kandidatu_id': {
            'lookup': 'hashed'
        },
        'periodo_id': {
            'lookup': 'id'
        }
    }
    
    foreignkey_filters = {
        'kandidatu_id': {
            'hashed': 'hashed'
        },
        'periodo_id': {
            'is_active': 'is_active'
        }
    }
    
    class Meta:
        model = SelesaunDokumento
        fields = ['kandidatu_id', 'periodo_id', 'document', 'dokumen_file', 'obs']

    def __init__(self, *args, **kwargs):
        # Pop additional kwargs
        kandidatu_hashed = kwargs.pop('kandidatu_hashed', None)
        periodo_id = kwargs.pop('periodo_id', None)
        
        # Set lock_values
        lock_values = kwargs.get('lock_values', {})
        if kandidatu_hashed:
            lock_values['hashed'] = kandidatu_hashed
            lock_values['kandidatu_id'] = kandidatu_hashed

        
        kwargs['lock_values'] = lock_values
        
        super().__init__(*args, **kwargs)
        
        # Additional customization for document
        self.fields['document'].queryset = Documentos.objects.filter(is_active=True)
        self.fields['periodo_id'].queryset = Periodo.objects.filter(is_active=True)


class FormAplikasaun(BaseModelForm):
    summernote_fields =['dsc']
    
    class Meta:
        model = Aplikasaun
        fields = ['name', 'kriteria', 'doc', 'data_loke', 'data_taka','perguntas','dsc','is_active']
        

    def __init__(self, *args, **kwargs):
        # Pop additional kwargs
        # kandidatu_hashed = kwargs.pop('kandidatu_hashed', None)
        # periodo_id = kwargs.pop('periodo_id', None)
        
        super().__init__(*args, **kwargs)

        
        
        # Additional customization for document
        self.fields['doc'].queryset = Documentos.objects.filter(is_active=True)
        self.fields['perguntas'].queryset = Perguntas.objects.filter(is_active=True)


class FormApalyKandidatu(BaseModelForm):
    class Meta:
        model = AplayAplikasaun
        fields = ['aplikasaun','kandidatu','data_aplika'] 
        

    def __init__(self, *args, **kwargs):
        # Pop additional kwargs
        # kandidatu_hashed = kwargs.pop('kandidatu_hashed', None)
        kandidatu = kwargs.pop('kandidatu', None)
        
        super().__init__(*args, **kwargs)

        
        
        # Additional customization for document
        self.fields['aplikasaun'].queryset = Aplikasaun.objects.filter(is_active=True)
        if kandidatu:
            self.fields['kandidatu'].queryset = Kandidatu.objects.filter(is_active=True, hashed=kandidatu)

class FormRespondePerguntas(BaseModelForm):
    class Meta:
        model = RespostaPerguntas
        fields = ['apk_aplay','pergunta','resposta'] 
        

    def __init__(self, *args, **kwargs):
        # Pop additional kwargs
        # kandidatu_hashed = kwargs.pop('kandidatu_hashed', None)
        apk_aplay = kwargs.pop('apk_aplay', None)
        
        super().__init__(*args, **kwargs)

        
        
        # Additional customization for document
        self.fields['pergunta'].queryset = Perguntas.objects.filter(is_active=True)
        if apk_aplay:
            self.fields['apk_aplay'].queryset = AplayAplikasaun.objects.filter(hashed=apk_aplay)

class FormPresensa(BaseModelForm):
    class Meta:
        model = PresensaTreinamentu
        fields = ['kandidatu_id','data_presensa','step_presensa','modul','obs','is_active'] 
        

    def __init__(self, *args, **kwargs):
        # Pop additional kwargs
        # kandidatu_hashed = kwargs.pop('kandidatu_hashed', None)
        kandidatu_id = kwargs.pop('kandidatu_id', None)
        
        super().__init__(*args, **kwargs)

        
        
        # Additional customization for document
        self.fields['modul'].queryset = TreinamentuModul.objects.filter(is_active=True)
        if kandidatu_id:
            self.fields['kandidatu_id'].queryset = Kandidatu.objects.filter(hashed=kandidatu_id)


class FormAtividade(BaseModelForm):
    class Meta:
        model = Atividade
        fields = ['programa','naran_atividade','data_atividade','fasilitador','periodo', 'obs'] 
        

    def __init__(self, *args, **kwargs):
        # Pop additional kwargs
        # kandidatu_hashed = kwargs.pop('kandidatu_hashed
        
        super().__init__(*args, **kwargs)

        
        
        # Additional customization for document
        self.fields['periodo'].queryset = Periodo.objects.filter(is_active=True)
        self.fields['fasilitador'].queryset = MembroOfisial.objects.filter(kandidatu_id__is_ofisial_member=True)


class FormProgresAtividade(BaseModelForm):
    class Meta:
        model = ProgeresuAtividade
        fields = ['atividade','name','data','trimestre','fulan','week', 'partisipante','mun','posto','suco','aldeia','obs'] 
        

    def __init__(self, *args, **kwargs):
        # Pop additional kwargs
        kandidatu_hashed = kwargs.pop('kandidatu_hashed')
        
        super().__init__(*args, **kwargs)
        if kandidatu_hashed:
            self.fields['atividade'].queryset = Atividade.objects.filter(fasilitador__kandidatu_id__hashed=kandidatu_hashed, is_delete=False)

        