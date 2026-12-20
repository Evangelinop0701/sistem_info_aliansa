from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from apps.models import *
from apps.forms.form import *
from apps.forms.form_selecsaun_doc import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_aplikasaun')
def apk_list(request):
    obj = Aplikasaun.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Alpikasaun',
        'data': obj,
    }
    return render(request, 'apk/list.html', context)

@login_required
@permission_required_or_404('apps.add_aplikasaun')
def add_apk(request):
    if request.method == 'POST':
        form = FormAplikasaun(request.POST)
        if form.is_valid():
            aplikasaun = form.save(commit=False)  # Get the instance
            aplikasaun.input_by = request.user    # Assign to instance, not form
            aplikasaun.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('apk_list')
    else:
        form = FormAplikasaun()
    context = {
        'title': 'Formuláriu Aplikasaun',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'apk/form.html', context)

@login_required
@permission_required_or_404('apps.change_aplikasaun')
def edit_apk(request, hashed):
    obj = get_object_or_404(Aplikasaun, hashed=hashed)  # Better than .get()
    
    if request.method == 'POST':
        form = FormAplikasaun(request.POST, instance=obj)
        if form.is_valid():
            aplikasaun = form.save(commit=False)  # Get the instance
            aplikasaun.update_by = request.user   # Assign to instance, not for
            aplikasaun.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('apk_list')
    else:
        form = FormAplikasaun(instance=obj)
    
    context = {
        'title': 'Formuláriu Aplikasaun',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'apk/form.html', context)

@login_required
@permission_required_or_404('apps.delete_aplikasaun')
def delete_apk(request, hashed):
    obj = get_object_or_404(Aplikasaun, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('apk_list')

@login_required
@permission_required_or_404('apps.change_aplikasaun')
def ativo_status_apk(request, hashed):
    obj = Aplikasaun.objects.get(hashed=hashed)
    if obj.is_active:
        obj.is_active=False
        messages.success(request, 'Desativa ho Susesu!')
    else:
        obj.is_active=True
        messages.success(request, 'Ativa ho Susesu!')

    obj.save()
    return redirect('apk_list')


