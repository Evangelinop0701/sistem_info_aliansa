from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from apps.forms.form import *
from sistem_info_aliansa.decorators import permission_required_or_404
from custome.models import *
from custome.forms.form_custome import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_documentos')
def documentos_list(request):
    obj = Documentos.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Documentos',
        'data': obj,
    }
    return render(request, 'doc/list.html', context)

@login_required
@permission_required_or_404('apps.add_documentos')
def add_documentos(request):
    if request.method == 'POST':
        form = FormDoc(request.POST)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.input_by = request.user    # Assign to instance, not form
            doc.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('documentos_list')
    else:
        form = FormDoc()
    context = {
        'title': 'Formuláriu Documentos',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'doc/form.html', context)

@login_required
@permission_required_or_404('apps.change_documentos')
def edit_documentos(request, hashed):
    obj = get_object_or_404(Documentos, hashed=hashed)  # Better than .get()
    
    if request.method == 'POST':
        form = FormDoc(request.POST, instance=obj)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.update_by = request.user   # Assign to instance, not for
            doc.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('documentos_list')
    else:
        form = FormDoc(instance=obj)
    
    context = {
        'title': 'Formuláriu Documentos',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'doc/form.html', context)

@login_required
@permission_required_or_404('apps.delete_documentos')
def delete_documentos(request, hashed):
    obj = get_object_or_404(Documentos, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('documentos_list')

@login_required
@permission_required_or_404('apps.change_documentos')
def update_status_documentos_true(request, hashed):
    obj = get_object_or_404(Documentos, hashed=hashed)  # Better than .get()
    obj.is_active = True
    obj.update_by = request.user
    obj.save()
    messages.success(request, 'Update estado ho susesu!')
    return redirect('documentos_list')

@login_required
@permission_required_or_404('apps.change_documentos')
def update_status_documentos_false(request, hashed):
    obj = get_object_or_404(Documentos, hashed=hashed)  # Better than .get()
    obj.is_active = False
    obj.update_by = request.user
    obj.save()
    messages.success(request, 'Update estado ho susesu!')
    return redirect('documentos_list')