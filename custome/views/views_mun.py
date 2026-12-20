from django.shortcuts import redirect, render
from django.contrib.auth.decorators import permission_required, login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from custome.models import *
from custome.forms.form_custome import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('custome.view_municipio')
def mun_list(request):
    obj = Municipio.objects.all()
    context = {
        'title': 'Lista Munisipiu',
        'data': obj,
    }
    return render(request, 'mun/list.html', context)

@login_required
@permission_required_or_404('custome.add_municipio')
def add_mun(request):
    if request.method == 'POST':
        form = FormMun(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('mun_list')
    else:
        form = FormMun()
    context = {
        'title': 'Formuláriu Munisipiu',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'mun/form.html', context)

@login_required
@permission_required_or_404('custome.change_municipio')
def edit_mun(request, hashed):
    obj = Municipio.objects.get(hashed=hashed)
    if request.method == 'POST':
        form = FormMun(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('mun_list')
    else:
        form = FormMun(instance=obj)
    context = {
        'title': 'Formuláriu Munisipiu',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'mun/form.html', context)

@login_required
@permission_required_or_404('custome.delete_municipio')
def delete_mun(request, hashed):
    obj = Municipio.objects.get(hashed=hashed)
    obj.delete()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('mun_list')