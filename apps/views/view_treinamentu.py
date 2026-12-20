from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from apps.models import *
from apps.forms.form import *
from apps.forms.form_selecsaun_doc import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_treinamentumodul')
def treinamentu_list(request):
    obj = TreinamentuModul.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Treinamentu',
        'data': obj,
    }
    return render(request, 'treinamentu/list.html', context)

@login_required
@permission_required_or_404('apps.add_treinamentumodul')
def add_treinamentu(request):
    if request.method == 'POST':
        form = FormTreinamentu(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.input_by = request.user    # Assign to instance, not form
            doc.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('treinamentu_list')
    else:
        form = FormTreinamentu()
    context = {
        'title': 'Formuláriu Treinamentu',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'treinamentu/form.html', context)

@login_required
@permission_required_or_404('apps.change_treinamentumodul')
def edit_treinamentu(request, hashed):
    obj = get_object_or_404(TreinamentuModul, hashed=hashed)  # Better than .get()

    if request.method == 'POST':
        form = FormTreinamentu(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.update_by = request.user   # Assign to instance, not for
            doc.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('treinamentu_list')
    else:
        form = FormTreinamentu(instance=obj)
    
    context = {
        'title': 'Formuláriu Treinamentu',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'treinamentu/form.html', context)

@login_required
@permission_required_or_404('apps.delete_treinamentumodul')
def delete_treinamentu(request, hashed):
    obj = get_object_or_404(TreinamentuModul, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('treinamentu_list')

# @login_required
# @permission_required_or_404('apps.change_treinamentumodul')
# def update_status_treinamentu(request, hashed):
#     TreinamentuModul.objects.filter(hashed=hashed).update(is_active=True)
#     TreinamentuModul.objects.exclude(hashed=hashed).update(is_active=False)
#     return redirect('treinamentu_list')


# ========================= view Presensa ==================
@login_required
@permission_required_or_404('apps.view_entrevista')
def page_presensa(request):
    obj = Entrevista.objects.filter(is_delete=False, is_selected=True, kandidatu_id__is_intrevista=True, periodo_id__is_active=True)
    modul = TreinamentuModul.objects.filter(is_delete=False, is_active=True).count()
    if modul > 0:
        for i in obj:
            dadus = PresensaTreinamentu.objects.filter(kandidatu_id=i.kandidatu_id, is_active=True).count()
            if modul == dadus:
                i.kandidatu_id.is_completed_modul = True
                i.kandidatu_id.is_ofisial_member = True
                i.kandidatu_id.save()

                MembroOfisial.objects.update_or_create(
                    kandidatu_id=i.kandidatu_id,
                    obs='Sai ona Membro Ofisial'
                )
                
            else:
                i.kandidatu_id.is_completed_modul = False
                i.kandidatu_id.is_ofisial_member = False
                i.kandidatu_id.save()
                MembroOfisial.objects.filter(kandidatu_id=i.kandidatu_id).delete()
                

    context = {
        'title': 'Lista Aplikantes',
        'data': obj,
    }
    return render(request, 'treinamentu/page_presensa_list.html', context)

@login_required
@permission_required_or_404('apps.view_presensatreinamentu')
def presensa_list(request, hashed):
    obj = PresensaTreinamentu.objects.filter(is_delete=False, kandidatu_id__hashed=hashed)
    context = {
        'title': 'Lista Treinamentu',
        'data': obj,
        'obj': get_object_or_404(Kandidatu, hashed=hashed),
    }
    return render(request, 'treinamentu/lista_presensa.html', context)

@login_required
@permission_required_or_404('apps.add_presensatreinamentu')
def add_presensa(request, hashed):
    obj = get_object_or_404(Kandidatu, hashed=hashed)
    if request.method == 'POST':
        form = FormPresensa(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.input_by = request.user    # Assign to instance, not form
            doc.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('presensa_list', hashed=obj.hashed)
    else:
        form = FormPresensa(kandidatu_id=obj.hashed)
    context = {
        'title': 'Formuláriu Presensa',
        'form': form,
        'btn': 'Save',
        'obj': obj,
    }
    return render(request, 'treinamentu/form_presensa.html', context)

@login_required
@permission_required_or_404('apps.change_presensatreinamentu')
def edit_presensa(request, hashed):
    obj = get_object_or_404(PresensaTreinamentu, hashed=hashed)  # Better than .get()

    if request.method == 'POST':
        form = FormPresensa(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.update_by = request.user   # Assign to instance, not for
            doc.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('presensa_list', hashed=obj.kandidatu_id.hashed)
    else:
        form = FormPresensa(instance=obj, kandidatu_id=obj.kandidatu_id.hashed)
    
    context = {
        'title': 'Formuláriu Presensa',
        'form': form,
        'btn': 'Update',
        'obj': obj.kandidatu_id,
    }
    return render(request, 'treinamentu/form_presensa.html', context)

@login_required
@permission_required_or_404('apps.delete_presensatreinamentu')
def delete_presensa(request, hashed):
    obj = get_object_or_404(PresensaTreinamentu, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('presensa_list', hashed=obj.kandidatu_id.hashed)