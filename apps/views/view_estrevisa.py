from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from apps.models import *
from custome.models import *
from apps.forms.form import *
from apps.forms.form_selecsaun_doc import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_entrevista')
def entrevista_list(request):
    obj = Entrevista.objects.filter(is_delete=False, periodo_id__is_active=True, kandidatu_id__is_intrevista=True)
    context = {
        'title': 'Lista Entrevista',
        'data': obj,
    }
    return render(request, 'entrevista/list.html', context)


@login_required
@permission_required_or_404('apps.change_entrevista')
def update_data_entrevista(request, hashed):
    obj = get_object_or_404(Entrevista, hashed=hashed)
    if request.method == 'POST':
        form = FormUpdateDataEntrevista(request.POST, instance=obj)
        if form.is_valid():
            entrevista = form.save(commit=False)
            entrevista.update_by = request.user
            entrevista.save()
            messages.success(request, 'Dadus Entrevista Atualiza ho susesu!')
            return redirect('entrevista_list')
    else:
        form = FormUpdateDataEntrevista(instance=obj)
    context = {
        'title': 'Update Data Entrevista',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'entrevista/form.html', context)

@login_required
@permission_required_or_404('apps.change_entrevista')
def fase_entrevista(request, hashed):
    obj = get_object_or_404(Entrevista, hashed=hashed)
    if request.method == 'POST':
        form = FormEntrevista(request.POST, instance=obj)
        if form.is_valid():
            entrevista = form.save(commit=False)
            entrevista.update_by = request.user
            entrevista.save()
            messages.success(request, 'Dadus Entrevista Atualiza ho susesu!')
            return redirect('entrevista_list')
    else:
        form = FormEntrevista(instance=obj)
    context = {
        'title': 'Entrevista APlikates',
        'form': form,
        'btn': 'Entrevista',
    }
    return render(request, 'entrevista/form.html', context)