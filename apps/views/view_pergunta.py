from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from apps.models import *
from apps.forms.form import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_perguntas')
def perguntas_list(request):
    obj = Perguntas.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Perguntas',
        'data': obj,
    }
    return render(request, 'perguntas/list.html', context)

@login_required
@permission_required_or_404('apps.add_perguntas')
def add_perguntas(request):
    if request.method == 'POST':
        form = FormPergunta(request.POST)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.input_by = request.user    # Assign to instance, not form
            doc.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('perguntas_list')
    else:
        form = FormPergunta()
    context = {
        'title': 'Formuláriu Perguntas',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'perguntas/form.html', context)

@login_required
@permission_required_or_404('apps.change_perguntas')
def edit_perguntas(request, hashed):
    obj = get_object_or_404(Perguntas, hashed=hashed)  # Better than .get()
    
    if request.method == 'POST':
        form = FormPergunta(request.POST, instance=obj)
        if form.is_valid():
            perguntas = form.save(commit=False)  # Get the instance
            perguntas.update_by = request.user   # Assign to instance, not for
            perguntas.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('perguntas_list')
    else:
        form = FormPergunta(instance=obj)
    
    context = {
        'title': 'Formuláriu Perguntas',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'perguntas/form.html', context)

@login_required
@permission_required_or_404('apps.delete_perguntas')
def delete_perguntas(request, hashed):
    obj = get_object_or_404(Perguntas, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('perguntas_list')


