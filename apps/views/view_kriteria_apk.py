from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from apps.forms.form import *
from apps.models import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_kriteriaaplikasaun')
def kriteria_apk_list(request):
    obj = KriteriaAplikasaun.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Kriteria Aplikasaun',
        'data': obj,
    }
    return render(request, 'kriteria_apk/list.html', context)

@login_required
@permission_required_or_404('apps.add_kriteriaaplikasaun')
def add_kriteria_apk(request):
    if request.method == 'POST':
        form = FormKriteriaApk(request.POST)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.input_by = request.user    # Assign to instance, not form
            doc.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('kriteria_apk_list')
    else:
        form = FormKriteriaApk()
    context = {
        'title': 'Formuláriu Kriteria',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'kriteria_apk/form.html', context)

@login_required
@permission_required_or_404('apps.change_kriteriaaplikasaun')
def edit_kriteria_apk(request, hashed):
    obj = get_object_or_404(KriteriaAplikasaun, hashed=hashed)  # Better than .get()
    
    if request.method == 'POST':
        form = FormKriteriaApk(request.POST, instance=obj)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.update_by = request.user   # Assign to instance, not for
            doc.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('kriteria_apk_list')
    else:
        form = FormKriteriaApk(instance=obj)
    
    context = {
        'title': 'Formuláriu Kriteria',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'kriteria_apk/form.html', context)

@login_required
@permission_required_or_404('apps.delete_kriteriaaplikasaun')
def delete_kriteria_apk(request, hashed):
    obj = get_object_or_404(KriteriaAplikasaun, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('kriteria_apk_list')


