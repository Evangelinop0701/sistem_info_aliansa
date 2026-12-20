from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from sistem_info_aliansa.decorators import permission_required_or_404
from custome.models import *
from apps.forms.form import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('custome.view_posisaun')
def posisaun_list(request):
    obj = Posisaun.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Posisaun',
        'data': obj,
    }
    return render(request, 'posisaun/list.html', context)

@login_required
@permission_required_or_404('custome.add_posisaun')
def add_posisaun(request):
    if request.method == 'POST':
        form = FormPosisaun(request.POST)
        if form.is_valid():
            doc = form.save(commit=False)  # Get the instance
            doc.input_by = request.user    # Assign to instance, not form
            doc.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('posisaun_list')
    else:
        form = FormPosisaun()
    context = {
        'title': 'Formuláriu Posisaun',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'posisaun/form.html', context)

@login_required
@permission_required_or_404('custome.change_posisaun')
def edit_posisaun(request, hashed):
    obj = get_object_or_404(Posisaun, hashed=hashed)  # Better than .get()
    
    if request.method == 'POST':
        form = FormPosisaun(request.POST, instance=obj)
        if form.is_valid():
            posisaun = form.save(commit=False)  # Get the instance
            posisaun.update_by = request.user   # Assign to instance, not for
            posisaun.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            return redirect('posisaun_list')
    else:
        form = FormPosisaun(instance=obj)
    
    context = {
        'title': 'Formuláriu Posisaun',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'posisaun/form.html', context)

@login_required
@permission_required_or_404('custome.delete_posisaun')
def delete_posisaun(request, hashed):
    obj = get_object_or_404(Posisaun, hashed=hashed)  # Better than .get()
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('posisaun_list')


