from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from apps.models import *
from apps.forms.form import *
from apps.forms.form_selecsaun_doc import *
from django.contrib import messages
from apps.services.ai_correction import *



@login_required
@permission_required_or_404('apps.add_respostaperguntas')
def add_resposta_pergunta(request, hashed):
    data = get_object_or_404(AplayAplikasaun, is_delete=False, hashed=hashed)
    if request.method == 'POST':
        form = FormRespondePerguntas(request.POST, apk_aplay=data.hashed)
        if form.is_valid():
            aplikasaun = form.save(commit=False)  # Get the instance
            aplikasaun.input_by = request.user    # Assign to instance, not form
            aplikasaun.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('detallu_apk', hashed=data.hashed)
    else:
        form = FormRespondePerguntas(apk_aplay=data.hashed)
    context = {
        'title': 'Formuláriu Reposta Perguntas',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'apk_aplay/form.html', context)

@login_required
@permission_required_or_404('apps.change_respostaperguntas')
def edit_resposta_pergunta(request, hashed):
    obj = get_object_or_404(RespostaPerguntas, is_delete=False, hashed=hashed)  # Better than .get()

    if request.method == 'POST':
        form = FormRespondePerguntas(request.POST, instance=obj)
        if form.is_valid():
            aplikasaun = form.save(commit=False)  # Get the instance
            aplikasaun.update_by = request.user   # Assign to instance, not for
            aplikasaun.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('detallu_apk', hashed=obj.apk_aplay.hashed)
    else:
        form = FormRespondePerguntas(instance=obj)
    
    context = {
        'title': 'Formuláriu Reposta Perguntas',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'apk_aplay/form.html', context)

@login_required
@permission_required_or_404('apps.delete_respostaperguntas')
def delete_resposta_pergunta(request, hashed):
    obj = get_object_or_404(RespostaPerguntas, is_delete=False, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('detallu_apk', hashed=obj.apk_aplay.hashed)



@login_required
def coresaun_ho_ai(request, hashed):
    obj = get_object_or_404(RespostaPerguntas, is_delete=False, hashed=hashed)
    
    # Check if already corrected
    if obj.score and obj.score > 0:
        messages.warning(request, '⚠️ Resposta já foi corrigida anteriormente.')
        return redirect('verifica_apk', hashed=obj.apk_aplay.kandidatu.hashed)
    
    try:
        pergunta = obj.pergunta.perguntas
        resposta_estudante = obj.resposta

        # Call the AI correction service
        result = korrige_resposta(pergunta, resposta_estudante)

        # Update the object with the AI correction results
        obj.score = result.get('score', 0)
        obj.resposta_korrige = result.get('resposta_korrige', '')
        obj.feedback = result.get('feedback', '')
        obj.sugestaun = result.get('sugestaun', '')
        obj.save()

        messages.success(request, f'✅ Correção AI aplicada! Score: {obj.score}/100')
        
    except Exception as e:
        messages.error(request, f'❌ Erro: {str(e)}')
    
    return redirect('verifica_apk', hashed=obj.apk_aplay.kandidatu.hashed)


@login_required
def coresaun_ho_ai_all(request, hashed):
    obj = get_object_or_404(Kandidatu, is_delete=False, hashed=hashed)
    data = RespostaPerguntas.objects.filter(apk_aplay__kandidatu__hashed=obj.hashed, is_delete=False)
    # Check if already corrected
    for item in data:
        if item.score and item.score > 0:
            messages.warning(request, f'⚠️ Resposta para pergunta "{item.pergunta.perguntas}" já foi corrigida anteriormente.')
            continue  # Skip to the next item
        
        try:
            pergunta = item.pergunta.perguntas
            resposta_estudante = item.resposta

            # Call the AI correction service
            result = korrige_resposta(pergunta, resposta_estudante)

            # Update the object with the AI correction results
            item.score = result.get('score', 0)
            item.resposta_korrige = result.get('resposta_korrige', '')
            item.feedback = result.get('feedback', '')
            item.sugestaun = result.get('sugestaun', '')
            item.save()

            messages.success(request, f'✅ Correção AI aplicada para pergunta "{item.pergunta.perguntas}"! Score: {item.score}/100')
            
        except Exception as e:
            messages.error(request, f'❌ Erro ao corrigir pergunta "{item.pergunta.perguntas}": {str(e)}')
   
    
    return redirect('verifica_apk', hashed=obj.hashed)