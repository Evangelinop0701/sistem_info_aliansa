# sistem_info_aliansa/context_processors.py
from apps.models import *

def kandidatu_global(request):
    if request.user.is_authenticated:
        try:
            kandidatu = Kandidatu.objects.get(user=request.user)
            return {'kandidatu': kandidatu}
        except Kandidatu.DoesNotExist:
            return {'kandidatu': None}
    return {'kandidatu': None}

def apk_global(request):
    try:
        apk_global = Aplikasaun.objects.filter(is_delete=False, is_active=True).first()
        return {'apk_global':apk_global}
    except Aplikasaun.DoesNotExist:
        return {'apk_global':None}

def total_atividade_global(request):
    try:
        if request.user.groups.filter(name='kandidatu').exists():
            total_atv = Atividade.objects.filter(is_delete=False, fasilitador__kandidatu_id__user=request.user).count()
            return {'total_atv':total_atv}
        else:
            return {'total_atv':0}
    except Atividade.DoesNotExist:
        return {'total_atv':None}

def tota_treinamentu_global(request):
    try:
        if request.user.groups.filter(name='kandidatu').exists():
            tota_treinamentu = PresensaTreinamentu.objects.filter(is_delete=False, kandidatu_id__user=request.user).count()
            return {'tota_treinamentu':tota_treinamentu}
        else:
            return {'tota_treinamentu':0}
    except PresensaTreinamentu.DoesNotExist:
        return {'tota_treinamentu':None}