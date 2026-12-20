from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from apps.forms.form import FormGerente, FormKandidatu
from sistem_info_aliansa.decorators import permission_required_or_404
from custome.models import *
from apps.forms.form_selecsaun_doc import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_progeresuatividade')
def progres_atv_list(request):
    obj = ProgeresuAtividade.objects.filter(is_delete=False, atividade__periodo_id__is_active=True)
    context = {
        'title': 'Lista Progresu Atividade',
        'data': obj,
    }
    return render(request, 'progres_atv/list.html', context)

@login_required
@permission_required_or_404('apps.add_progeresuatividade')
def add_progres_atv(request):
    if request.method == 'POST':
        if request.user.groups.filter(name='kandidatu').exists():
            kandidatu = get_object_or_404(Kandidatu, is_delete=False, user=request.user)
            form = FormProgresAtividade(request.POST, kandidatu_hashed=kandidatu.hashed)
        else:
            form = FormProgresAtividade(request.POST)
        if form.is_valid():
            progres_atv = form.save(commit=False)  # Get the instance
            progres_atv.input_by = request.user    # Assign to instance, not form
            progres_atv.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            if request.user.groups.filter(name='kandidatu').exists():
                return redirect('atv_kandidatu')
            else:
                return redirect('progres_atv_list')
    else:
        if request.user.groups.filter(name='kandidatu').exists():
            kandidatu = get_object_or_404(Kandidatu, is_delete=False, user=request.user)
            form = FormProgresAtividade(kandidatu_hashed=kandidatu.hashed)
        else:
            form = FormProgresAtividade()

    context = {
        'title': 'Formuláriu Progresu Atividade',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'progres_atv/form.html', context)

@login_required
@permission_required_or_404('apps.change_progeresuatividade')
def edit_progres_atv(request, hashed):
    obj = get_object_or_404(ProgeresuAtividade, hashed=hashed)  # Better than .get()

    if request.method == 'POST':
        if request.user.groups.filter(name='kandidatu').exists():
            kandidatu = get_object_or_404(Kandidatu, is_delete=False, user=request.user)
            form = FormProgresAtividade(request.POST, instance=obj, kandidatu_hashed=kandidatu.hashed)
        else:
            form = FormProgresAtividade(request.POST, instance=obj)
        if form.is_valid():
            progres_atv = form.save(commit=False)  # Get the instance
            progres_atv.update_by = request.user   # Assign to instance, not form
            
           
            messages.success(request, 'Update dadus ho susesu!')
            progres_atv.save()  # Save the instance
            if request.user.groups.filter(name='kandidatu').exists():
                return redirect('atv_kandidatu')
            else:
                return redirect('progres_atv_list')
    else:
        if request.user.groups.filter(name='kandidatu').exists():
            kandidatu = get_object_or_404(Kandidatu, is_delete=False, user=request.user)
            form = FormProgresAtividade(instance=obj, kandidatu_hashed=kandidatu.hashed)
        else:
            form = FormProgresAtividade(instance=obj)

    context = {
        'title': 'Formuláriu Progresu Atividade',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'progres_atv/form.html', context)

@login_required
@permission_required_or_404('apps.delete_progeresuatividade')
def delete_progres_atv(request, hashed):
    obj = get_object_or_404(ProgeresuAtividade, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    if request.user.groups.filter(name='kandidatu').exists():
        return redirect('atv_kandidatu')
    else:   
        return redirect('progres_atv_list')