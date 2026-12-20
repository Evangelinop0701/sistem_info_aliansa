from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from apps.models import *
from custome.models import Periodo
from apps.forms.form import *
from apps.forms.form_selecsaun_doc import *
from django.contrib import messages
from django.db.models import Sum
from django.utils import timezone

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_aplayaplikasaun')
def apk_list_view(request):
    obj = AplayAplikasaun.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Aplikantes',
        'data': obj,
    }
    return render(request, 'apk_aplay/list.html', context)

@login_required
@permission_required_or_404('apps.add_aplayaplikasaun')
def add_applay_apk(request, hashed):
    if request.method == 'POST':
        form = FormApalyKandidatu(request.POST, kandidatu=hashed)
        if form.is_valid():
            aplikasaun = form.save(commit=False)  # Get the instance
            aplikasaun.input_by = request.user    # Assign to instance, not form
            aplikasaun.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            if request.user.groups.filter(name='jerente').exists():
                return redirect('apk_list_view')
            elif request.user.groups.filter(name='kandidatu').exists():
                return redirect('view_applay_apk')
            else:
                return redirect('apk_list_view')
    else:
        form = FormApalyKandidatu(kandidatu=hashed)
    context = {
        'title': 'Formuláriu Aplay Aplikasaun',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'apk_aplay/form.html', context)

@login_required
@permission_required_or_404('apps.change_aplayaplikasaun')
def edit_applay_apk(request, hashed):
    obj = get_object_or_404(AplayAplikasaun, hashed=hashed)  # Better than .get()
    
    if request.method == 'POST':
        form = FormApalyKandidatu(request.POST, instance=obj)
        if form.is_valid():
            aplikasaun = form.save(commit=False)  # Get the instance
            aplikasaun.update_by = request.user   # Assign to instance, not for
            aplikasaun.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            if request.user.groups.filter(name='jerente').exists():
                return redirect('apk_list_view')
            elif request.user.groups.filter(name='kandidatu').exists():
                return redirect('view_applay_apk')
            else:
                return redirect('apk_list_view')
    else:
        form = FormApalyKandidatu(kandidatu=obj.kandidatu.hashed, instance=obj)
    
    context = {
        'title': 'Formuláriu Aplikasaun',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'apk_aplay/form.html', context)

@login_required
@permission_required_or_404('apps.delete_aplayaplikasaun')
def delete_applay_apk(request, hashed):
    obj = get_object_or_404(AplayAplikasaun, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    if request.user.groups.filter(name='jerente').exists():
        return redirect('apk_list_view')
    elif request.user.groups.filter(name='kandidatu').exists():
        return redirect('view_applay_apk')
    else:
        return redirect('apk_list_view')


@login_required
@permission_required_or_404('apps.view_aplayaplikasaun')
def view_applay_apk(request):
    kandidatu = get_object_or_404(Kandidatu, user=request.user)
    obj = AplayAplikasaun.objects.filter(kandidatu__hashed=kandidatu.hashed)
    context = {
        'title': 'Detalhes Aplikasaun',
        'data': obj,
        'obj':kandidatu,
    }
    return render(request, 'apk_aplay/lista_apk_kandidatu.html', context)

@login_required
@permission_required_or_404('apps.view_aplayaplikasaun')
def detallu_apk(request, hashed):
    data = get_object_or_404(AplayAplikasaun, hashed=hashed)
    question = Perguntas.objects.filter(is_active=True, is_delete=False)
    perguntas = RespostaPerguntas.objects.filter(apk_aplay=data)
    context = {
        'title': 'Detalhes Aplikasaun',
        'data': data,
        'pergunta':perguntas,
        'q': question
    }
    return render(request, 'apk_aplay/detallu_apk.html', context)


@login_required
# @permission_required_or_404(['apps.view_respostaperguntas', 'apps.view_aplayaplikasaun','apps.view_selecsaunperguntas'])
@permission_required_or_404('apps.view_respostaperguntas')
def verfikisaun_aplikantes_detallu(request, hashed):
    """
    Verifikasaun detallu ba aplikante ida.
    """
    
    # Hola dadus
    kandidatu = get_object_or_404(Kandidatu, hashed=hashed)
    data = get_object_or_404(AplayAplikasaun, kandidatu__hashed=kandidatu.hashed)
    
    # Dokumentu sira
    doc = SelesaunDokumento.objects.filter(kandidatu_id=kandidatu, is_delete=False, periodo_id__is_active=True)
    
    # Total score maksimu
    total_score_doc = Documentos.objects.filter(is_delete=False, is_active=True).count()
    total_score_pergunta = Perguntas.objects.filter(is_delete=False, is_active=True).count()
    
    # Score hetan husi kandidatu
    score_document = SelesaunDokumento.objects.filter(
        kandidatu_id=kandidatu,
        is_delete=False,
        periodo_id__is_active=True
    ).aggregate(total_score=Sum('score'))['total_score'] or 0
    
    score_pergunta = RespostaPerguntas.objects.filter(
        apk_aplay=data,
        is_delete=False
    ).aggregate(total_score=Sum('score'))['total_score'] or 0
    
    # ✅ Kalkula persentajen ho bobot 25% no 75% (LIMITA 100)
    percent_doc = (score_document / total_score_doc) if total_score_doc > 0 else 0
    percent_doc = min(100, max(0, percent_doc))  # Limita 0-100
    
    percent_pergunta = (score_pergunta / total_score_pergunta) if total_score_pergunta > 0 else 0
    percent_pergunta = min(100, max(0, percent_pergunta))  # Limita 0-100
    
    total_persen_dock = float(percent_doc) * 0.35
    total_persen_pergunta = float(percent_pergunta) * 0.65
    
    total_score = total_persen_dock + total_persen_pergunta
    total_score = min(100, max(0, total_score))  # ⭐ Limita 0-100
    total_score = round(total_score, 2)
    
    # Hola periodu ativu
    try:
        periodo = Periodo.objects.get(is_active=True)
    except Periodo.DoesNotExist:
        messages.error(request, '❌ Periodu ativu la hetan! Favor kontaktu administrador.')
        return redirect('dashboard')
    except Periodo.MultipleObjectsReturned:
        periodo = Periodo.objects.filter(is_active=True).first()
        messages.warning(request, '⚠️ Periodu ativu barak, uza periodu dahuluk.')
    
    # ⭐ VALIDASAUN: Kria ka atualiza Entrevista (LA DUPLIKADU)
    if total_score >= 75:
        # Atualiza status kandidatu
        kandidatu.is_intrevista = True
        kandidatu.is_complet_doc = True
        kandidatu.save()
        
        # ✅ Uza update_or_create ho defaults kompletu
        entrevista, created = Entrevista.objects.update_or_create(
            kandidatu_id=kandidatu,
            periodo_id=periodo,
            defaults={
                'is_delete': False,
                # 'status': 'pending',  # Se iha field status
                # 'data_entrevista': timezone.now(),
                # 'observasaun': 'Kandidatu liu fase seleksaun',
            }
        )
        
        # Mensajen se kria foun ka atualiza
        if created:
            messages.success(request, f'✅ Kandidatu {kandidatu.name} hetan entrevista!')
        else:
            messages.info(request, f'ℹ️ Entrevista ba {kandidatu.name} eziste ona, atualiza deit.')
            
    else:
        # Se kandidatu la liu, atualiza status
        if kandidatu.is_intrevista:
            kandidatu.is_intrevista = False
            kandidatu.save()
            
            # Opsional: Desativa entrevista (la hapagas)
            Entrevista.objects.filter(
                kandidatu_id=kandidatu,
                periodo_id=periodo
            ).update(is_delete=True)
        
        messages.warning(request, f'⚠️ Kandidatu {kandidatu.name} la liu. Score: {total_score}/100')
    
    # Hola dadus pergunta
    perguntas = RespostaPerguntas.objects.filter(apk_aplay=data, is_delete=False)
    
    context = {
        'title': 'Verifikasaun Aplikantes',
        'data': data,
        'pergunta': perguntas,
        'doc': doc,
        'obj': kandidatu,
        'total_score': total_score,
        'score_document': score_document,
        'score_pergunta': score_pergunta,
        'total_persen_dock': round(total_persen_dock, 2),
        'total_persen_pergunta': round(total_persen_pergunta, 2),
        # Variavel adisional
        'passing_grade': 75,
        'status_liu': total_score >= 75,
        'total_score_doc': total_score_doc,
        'total_score_pergunta': total_score_pergunta,
    }
    
    return render(request, 'apk_aplay/verifikasaun_aplikantes.html', context)



