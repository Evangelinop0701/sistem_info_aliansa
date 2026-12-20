from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from apps.models import *
from apps.forms.form import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_programa')
def programa_list(request):
    obj = Programa.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Programa',
        'data': obj,
    }
    return render(request, 'programa/list.html', context)

@login_required
@permission_required_or_404('apps.add_programa')
def add_programa(request):
    if request.method == 'POST':
        form = FormPrograma(request.POST)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.input_by = request.user    # Assign to instance, not form
            doc.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('programa_list')
    else:
        form = FormPrograma()
    context = {
        'title': 'Formuláriu Programa',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'programa/form.html', context)

@login_required
@permission_required_or_404('apps.change_programa')
def edit_programa(request, hashed):
    obj = get_object_or_404(Programa, hashed=hashed)  # Better than .get()
    
    if request.method == 'POST':
        form = FormPrograma(request.POST, instance=obj)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.update_by = request.user   # Assign to instance, not for
            doc.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('programa_list')
    else:
        form = FormPrograma(instance=obj)
    
    context = {
        'title': 'Formuláriu Programa',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'programa/form.html', context)

@login_required
@permission_required_or_404('apps.delete_programa')
def delete_programa(request, hashed):
    obj = get_object_or_404(Programa, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('programa_list')


