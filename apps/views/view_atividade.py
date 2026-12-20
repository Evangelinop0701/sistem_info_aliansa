from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from apps.forms.form import *
from sistem_info_aliansa.decorators import permission_required_or_404
from custome.models import *
from apps.forms.form_selecsaun_doc import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_atividade')
def atividade_list(request):
    obj = Atividade.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Atividade',
        'data': obj,
    }
    return render(request, 'atividade/list.html', context)

@login_required
@permission_required_or_404('apps.add_atividade')
def add_atividade(request):
    if request.method == 'POST':
        form = FormAtividade(request.POST, request.FILES)
        if form.is_valid():
            atividade = form.save(commit=False)  # Get the instance
            atividade.input_by = request.user    # Assign to instance, not form
            atividade.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('atividade_list')
    else:
        form = FormAtividade()
    context = {
        'title': 'Formuláriu Atividade',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'atividade/form.html', context)

@login_required
@permission_required_or_404('apps.change_atividade')
def edit_atividade(request, hashed):
    obj = get_object_or_404(Atividade, hashed=hashed)  # Better than .get()
    
    if request.method == 'POST':
        form = FormAtividade(request.POST, instance=obj)
        if form.is_valid():
            atividade = form.save(commit=False)  # Get the instance
            atividade.update_by = request.user   # Assign to instance, not for
            atividade.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('atividade_list')
    else:
        form = FormAtividade(instance=obj)
    
    context = {
        'title': 'Formuláriu Atividade',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'atividade/form.html', context)

@login_required
@permission_required_or_404('apps.delete_atividade')
def delete_atividade(request, hashed):
    obj = get_object_or_404(Atividade, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('atividade_list')


@login_required
@permission_required_or_404('apps.view_atividade')
def atividade_list_kandidatu(request):
    user = request.user
    kandidatu = get_object_or_404(Kandidatu, user=user)
    obj = Atividade.objects.filter(is_delete=False, fasilitador__kandidatu_id=kandidatu)
    progres = ProgeresuAtividade.objects.filter(is_delete=False, atividade__fasilitador__kandidatu_id=kandidatu)
    context = {
        'title': 'Lista Atividade',
        'data': obj,
        'progres': progres
    }
    return render(request, 'atividade/lista_atv_member.html', context)