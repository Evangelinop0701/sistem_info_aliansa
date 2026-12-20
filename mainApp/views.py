from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from apps.models import *
from django.db.models import Sum, Count
from django.db.models.functions import ExtractYear, ExtractMonth
from django.db.models import Case, When, Value, CharField


@login_required
def home_view(request):
    user = request.user

    if user.groups.filter(name='kandidatu').exists():
        obj = get_object_or_404(Kandidatu, is_delete=False, user=user)
        apk = Aplikasaun.objects.filter(is_delete=False, is_active=True).first()
        doc = SelesaunDokumento.objects.filter(is_delete=False, kandidatu_id=obj)
        apk_aplay = AplayAplikasaun.objects.filter(is_delete=False, kandidatu=obj)
        year = Periodo.objects.filter(is_active=True).first()
        atividade = Atividade.objects.filter(is_delete=False, fasilitador__kandidatu_id__hashed=obj.hashed)

        context = {
            'title': 'Home',
            'data': obj,
            'apk':apk,
            'doc':doc,
            'year':year,
            'apk_aplay':apk_aplay,
            'atv':atividade,
        }

    elif user.groups.filter(name='gerente').exists():
        obj = get_object_or_404(Gerente, user=request.user)
        total_membru = Kandidatu.objects.filter(is_active=True, is_ofisial_member=True).count()
        total_gerente = Gerente.objects.filter(is_active=True).count()
        total_atv = Atividade.objects.filter(programa__gerente__hashed=obj.hashed).count()
        total_atv_progress = ProgeresuAtividade.objects.filter(atividade__programa__gerente__hashed=obj.hashed).count()
        periodo = Periodo.objects.filter(is_active=True).first()
        periodo_all = Periodo.objects.all().order_by('periodo')

        context = {
                    'title': 'Home',
                    'total_membru':total_membru,
                    'total_gerente':total_gerente,
                    'total_atv':total_atv,
                    'total_atv_progress':total_atv_progress,
                    'periodo': periodo,
                    'periodo_all': periodo_all,
                }

    else:

        total_membru = Kandidatu.objects.filter(is_active=True, is_ofisial_member=True).count()
        total_gerente = Gerente.objects.filter(is_active=True).count()
        total_atv = Atividade.objects.all().count()
        total_atv_progress = ProgeresuAtividade.objects.all().count()
        periodo = Periodo.objects.filter(is_active=True).first()
        periodo_all = Periodo.objects.all().order_by('periodo')



        context = {
            'title': 'Home',
            'total_membru':total_membru,
            'total_gerente':total_gerente,
            'total_atv':total_atv,
            'total_atv_progress':total_atv_progress,
            'periodo': periodo,
            'periodo_all': periodo_all,
        }

    return render(request, 'home.html', context)

@login_required
def gage_404(request):
    return render(request, 'auth/404.html')

@login_required
def chart_data_progres(request):
    if request.user.groups.filter(name='gerente').exists():
        obj = get_object_or_404(Gerente, user=request.user)
        dados = (
            ProgeresuAtividade.objects
            .values('fulan__id', 'fulan__name')
            .annotate(total_partisipante=Sum('partisipante')).filter(atividade__periodo_id__is_active=True, atividade__programa__gerente__hashed=obj.hashed)
            .order_by('fulan__id')
        )
    else:
        dados = (
            ProgeresuAtividade.objects
            .values('fulan__id', 'fulan__name')
            .annotate(total_partisipante=Sum('partisipante')).filter(atividade__periodo_id__is_active=True)
        .order_by('fulan__id')
        )
    
    # Prepara dadus ba chart
    labels = []
    valores = []
    
    for item in dados:
        # Kria label ho kombinasaun Trimestre - Fulan - Week
        label = f"{item['fulan__name']}"
        labels.append(label)
        valores.append(item['total_partisipante'])
    
    return JsonResponse({
        'labels': labels,
        'values': valores
    })


@login_required
def total_atividade_trimestre(request):
    if request.user.groups.filter(name='gerente').exists():
        obj = get_object_or_404(Gerente, user=request.user,)
        dados = (
            ProgeresuAtividade.objects
            .values('trimestre__name', 'fulan__name')
            .annotate(total_partisipante=Sum('partisipante')).filter(atividade__periodo_id__is_active=True,  atividade__programa__gerente__hashed=obj.hashed)
            .order_by('fulan__id')
        )
    else:
        dados = (
            ProgeresuAtividade.objects
            .values('trimestre__name', 'fulan__name')
            .annotate(total_partisipante=Sum('partisipante')).filter(atividade__periodo_id__is_active=True)
            .order_by('fulan__id')
        )
    
    # Prepara dadus ba chart
    labels = []
    valores = []
    
    for item in dados:
        # Kria label ho kombinasaun Trimestre - Fulan - Week
        label = f"{item['trimestre__name']} - {item['fulan__name']}"
        labels.append(label)
        valores.append(item['total_partisipante'])
    
    return JsonResponse({
        'labels': labels,
        'values': valores
    })

@login_required
def total_membro_chart(request):
    year = request.GET.get('year')
    if year:
        dados = (
            MembroOfisial.objects.values('kandidatu_id__mun__naran').annotate(total_membro=Count('kandidatu_id__mun__naran')).filter(is_delete=False, data_membro__year=year).order_by('kandidatu_id__mun__naran')
        )
    else:

        dados = (
            MembroOfisial.objects.values('kandidatu_id__mun__naran').annotate(total_membro=Count('kandidatu_id__mun__naran')).filter(is_delete=False).order_by('kandidatu_id__mun__naran')
        )
    
    # Prepara dadus ba chart
    labels = []
    valores = []
    
    for item in dados:
        # Kria label ho kombinasaun Trimestre - Fulan - Week
        label = f"{item['kandidatu_id__mun__naran']}"
        labels.append(label)
        valores.append(item['total_membro'])
    
    return JsonResponse({
        'labels': labels,
        'values': valores
    })

@login_required
def total_membro_mane_feto(request):
    dados = (
            MembroOfisial.objects.values('kandidatu_id__sex').annotate(total=Count('kandidatu_id__sex')).filter(is_delete=False)
    )
   
    # Prepara dadus ba chart
    labels = []
    valores = []
    
    for item in dados:
        # Kria label ho kombinasaun Trimestre - Fulan - Week
        label = f"{item['kandidatu_id__sex']}"
        labels.append(label)
        valores.append(item['total'])
    
    return JsonResponse({
        'labels': labels,
        'values': valores
    })

@login_required
def total_atividade_kata_fulan_base_periodo(request):
    periodo = Periodo.objects.filter(is_active=True).first()
    year = request.GET.get('year')

    if year:
        if request.user.groups.filter(name='gerente').exists():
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
                .values('month_name').annotate(total=Count('id')).filter(is_delete=False, data_atividade__year=year, programa__gerente__user=request.user)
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
                output_field=CharField()))
                .values('month_name').annotate(total=Count('id')).filter(is_delete=False, data_atividade__year=year)
                        )
    else:
        if request.user.groups.filter(name='gerente').exists():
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
            output_field=CharField()))
            .values('month_name').annotate(total=Count('id')).filter(is_delete=False, data_atividade__year=year, programa__gerente__user=request.user)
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
                output_field=CharField()))
                .values('month_name').annotate(total=Count('id')).filter(is_delete=False, data_atividade__year=year)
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


