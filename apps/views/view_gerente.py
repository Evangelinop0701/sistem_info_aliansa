from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from apps.forms.form import FormGerente, FormKandidatu
from sistem_info_aliansa.decorators import permission_required_or_404
from custome.models import *
from custome.forms.form_custome import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_gerente')
def gerente_list(request):
    obj = Gerente.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Gerente',
        'data': obj,
    }
    return render(request, 'gerente/list.html', context)

@login_required
@permission_required_or_404('apps.add_gerente')
def add_gerente(request):
    if request.method == 'POST':
        form = FormGerente(request.POST, request.FILES)
        if form.is_valid():
            gerente = form.save(commit=False)  # Get the instance
            gerente.input_by = request.user    # Assign to instance, not form
            gerente.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('gerente_list')
    else:
        form = FormGerente()
    context = {
        'title': 'Formuláriu Gerente',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'gerente/form.html', context)

@login_required
@permission_required_or_404('apps.change_gerente')
def edit_gerente(request, hashed):
    obj = get_object_or_404(Gerente, hashed=hashed)  # Better than .get()
    
    if request.method == 'POST':
        form = FormGerente(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            gerente = form.save(commit=False)  # Get the instance
            gerente.update_by = request.user   # Assign to instance, not form
            
            # Handle photo correctly
            if 'photo' in request.FILES:
                # Delete old photo if it exists
                if obj.photo:
                    obj.photo.delete(save=False)
                gerente.photo = request.FILES['photo']
            # If no new photo, keep the existing one (already in the instance)
            
            gerente.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('gerente_list')
    else:
        form = FormGerente(instance=obj)
    
    context = {
        'title': 'Formuláriu Gerente',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'gerente/form.html', context)

@login_required
@permission_required_or_404('apps.delete_gerente')
def delete_gerente(request, hashed):
    obj = get_object_or_404(Gerente, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('gerente_list')