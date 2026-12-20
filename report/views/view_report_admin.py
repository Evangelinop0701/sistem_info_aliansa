from django.shortcuts import render, redirect, get_object_or_404
from apps.models import *
from custome.models import *
from django.db.models import Case, When, Value, CharField, Count, Sum, Min, Max
from django.db.models.functions import ExtractMonth, ExtractYear
from django.contrib.auth.decorators import login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from django.http import JsonResponse
from dateutil.relativedelta import relativedelta


@login_required
def pagina_report_admin(request):
    #================== gerente ================================================
    gerente_total_jeral = Gerente.objects.filter(is_delete=False).count()
    total_mane_g = Gerente.objects.filter(is_delete=False, sex='Mane').count()
    total_feto_g = Gerente.objects.filter(is_delete=False, sex='Feto').count()

    gerente = {
        'gerente_total_jeral':gerente_total_jeral,
        'total_mane_g':total_mane_g,
        'total_feto_g':total_feto_g,
    }

    #================== knadidatu ================================================
    total_kandidatu_jeral = Kandidatu.objects.filter(is_delete=False).count()
    total_mane_k = Kandidatu.objects.filter(is_delete=False, sex='Mane').count()
    total_feto_k = Kandidatu.objects.filter(is_delete=False, sex='Feto').count()
    
    kandidatu = {
        'total_kandidatu_jeral':total_kandidatu_jeral,
        'total_mane_k':total_mane_k,
        'total_feto_k':total_feto_k,
    }

    #================== knadidatu ================================================
    total_member = MembroOfisial.objects.filter(is_delete=False).count()
    total_mane_m = MembroOfisial.objects.filter(is_delete=False,  kandidatu_id__sex='Mane').count()
    total_feto_m = MembroOfisial.objects.filter(is_delete=False, kandidatu_id__sex='Feto').count()
        
    member = {
        'total_member':total_member,
        'total_mane_m':total_mane_m,
        'total_feto_m':total_feto_m,
    }

    # ============== programa no atividade =================
    if request.user.groups.filter(name='gerente').exists():
        obj = get_object_or_404(Gerente, user=request.user)
        total_progrmana = Programa.objects.filter(is_delete=False, gerente__hashed=obj.hashed).count()
        total_atividade = Atividade.objects.filter(is_delete=False,programa__gerente__hashed=obj.hashed).count()
        total_aporgres_atv = ProgeresuAtividade.objects.filter(is_delete=False,atividade__programa__gerente__hashed=obj.hashed).count()
    else:
        total_progrmana = Programa.objects.filter(is_delete=False).count()
        total_atividade = Atividade.objects.filter(is_delete=False).count()
        total_aporgres_atv = ProgeresuAtividade.objects.filter(is_delete=False).count()

    # ========= periodo=========
    periodo = Periodo.objects.filter(is_active=True).first()
    periodo_all = Periodo.objects.all().order_by('periodo')


    # ============ periodo atividade ==============
    if request.user.groups.filter(name='gerente').exists():
        datas = ProgeresuAtividade.objects.filter(is_delete=False, atividade__programa__gerente__user=request.user).aggregate(data_inicio=Min("data"), data_fim=Max("data"))
    else:
        datas = ProgeresuAtividade.objects.filter(is_delete=False).aggregate(data_inicio=Min("data"), data_fim=Max("data"))

    data_inicio = datas['data_inicio']
    data_fim = datas['data_fim']

    periodos = []
    if data_inicio and data_fim:
        inicio = data_inicio.replace(day=1)
        numero_periodo = 1

        while inicio <= data_fim:
            fim = inicio + relativedelta(months=12) - relativedelta(days=1)  # Ajusta ba ultimo dia
            
            # Busca atividade iha periodu refere
            if request.user.groups.filter(name='gerente').exists():
                atividades_periodo = ProgeresuAtividade.objects.filter(
                    data__range=(inicio, fim)
                )
            else:
                atividades_periodo = ProgeresuAtividade.objects.filter(
                data__range=(inicio, fim)
                )
            total_atividades = atividades_periodo.count()
            
            periodos.append({
                'no': numero_periodo,
                'data_inicio': inicio,
                'data_fim': fim,
                'periodo': f"{inicio.strftime('%B %Y')} - {fim.strftime('%B %Y')}",
                'total_atividades': total_atividades,  # Total atividade iha periodu
                'atividades': atividades_periodo,      # Lista atividade (opsional)
            })
            inicio = fim + relativedelta(days=1)  # Ba periodu tuir mai
            numero_periodo += 1

    context = {
        'title':'Relatorio Jeral',
        'gerente':gerente,
        'kandidatu':kandidatu,
        'member':member,
        'total_progrmana':total_progrmana,
        'total_atividade':total_atividade,
        'total_aporgres_atv':total_aporgres_atv,
        'periodo':periodo,
        'periodo_all':periodo_all,
        'periodos':periodos,
    }

    return render(request, 'report_admin/report_page.html', context)

@login_required
def report_poriodo(request, data_inicio, data_fim):
    progres_atv = ProgeresuAtividade.objects.filter(data__range=(data_inicio, data_fim))
    
    context = {
        'title': 'Relatorio husi Periodo',
        'progres_atv':progres_atv
    }

    return render(request, 'report_admin/periodo_page.html', context)

@login_required
def report_total_atividade_kata_fulan_base_periodo(request):
    periodo = Periodo.objects.filter(is_active=True).first()
    year = request.GET.get('year')
    if year:
        dados = (
            Atividade.objects.annotate(month=ExtractMonth('data_atividade'))
            .annotate(month_name=Case(
            When(month=1, then=Value('Janeiro')),
            When(month=2, then=Value('Fevreiro')),
            When(month=3, then=Value('Marco')),
            When(month=4, then=Value('Abril')),
            When(month=5, then=Value('Maio')),
            When(month=6, then=Value('Junhu')),
            When(month=7, then=Value('Jullu')),
            When(month=8, then=Value('Agostu')),
            When(month=9, then=Value('Setembru')),
            When(month=10, then=Value('Oubtobru')),
            When(month=11, then=Value('Novembro')),
            When(month=12, then=Value('Dezembro')),
            output_field=CharField()
            ))
            .values('month_name').annotate(total=Count('id')).filter(is_delete=False, data_atividade__year=year)
        )
    else:
        dados = (
            Atividade.objects.annotate(month=ExtractMonth('data_atividade'))
            .annotate(month_name=Case(
                When(month=1, then=Value('Janeiro')),
                When(month=2, then=Value('Fevreiro')),
                When(month=3, then=Value('Marco')),
                When(month=4, then=Value('Abril')),
                When(month=5, then=Value('Maio')),
                When(month=6, then=Value('Junhu')),
                When(month=7, then=Value('Jullu')),
                When(month=8, then=Value('Agostu')),
                When(month=9, then=Value('Setembru')),
                When(month=10, then=Value('Oubtobru')),
                When(month=11, then=Value('Novembro')),
                When(month=12, then=Value('Dezembro')),
                output_field=CharField()
            ))
            .values('month_name').annotate(total=Count('id')).filter(is_delete=False, data_atividade__year=periodo.periodo)
        )
   
   
    labels = []
    valores = []


    
    for item in dados:
        # Kria label ho kombinasaun Trimestre - Fulan - Week
        label = f"{item['month_name']}"
        labels.append(label)
        valores.append(item['total'])
    
    return JsonResponse({
        'labels': labels,
        'values': valores
    })