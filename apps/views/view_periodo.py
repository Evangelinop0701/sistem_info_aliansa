from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from custome.models import *
from apps.forms.form import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('custome.view_periodo')
def periodo_list(request):
    obj = Periodo.objects.all().order_by('-periodo')
    context = {
        'title': 'Lista Periodo',
        'data': obj,
    }
    return render(request, 'periodo/list.html', context)

@login_required
@permission_required_or_404('custome.add_periodo')
def add_periodo(request):
    if request.method == 'POST':
        form = FormPeriodo(request.POST)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.input_by = request.user    # Assign to instance, not form
            doc.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('periodo_list')
    else:
        form = FormPeriodo()
    context = {
        'title': 'Formuláriu Periodo',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'periodo/form.html', context)

@login_required
@permission_required_or_404('custome.change_periodo')
def edit_periodo(request, hashed):
    obj = get_object_or_404(Periodo, hashed=hashed)  # Better than .get()
    
    if request.method == 'POST':
        form = FormPeriodo(request.POST, instance=obj)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.update_by = request.user   # Assign to instance, not for
            doc.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('periodo_list')
    else:
        form = FormPeriodo(instance=obj)
    
    context = {
        'title': 'Formuláriu Periodo',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'periodo/form.html', context)

@login_required
@permission_required_or_404('custome.delete_periodo')
def delete_periodo(request, hashed):
    obj = get_object_or_404(Periodo, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('periodo_list')

@login_required
@permission_required_or_404('custome.change_periodo')
def update_status_periodo(request, hashed):
    Periodo.objects.filter(hashed=hashed).update(is_active=True)
    Periodo.objects.exclude(hashed=hashed).update(is_active=False)
    return redirect('periodo_list')
