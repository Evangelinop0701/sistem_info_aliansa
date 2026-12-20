from django.shortcuts import redirect, render
from django.contrib.auth.decorators import permission_required, login_required
from apps.forms.form import FormKandidatu
from sistem_info_aliansa.decorators import permission_required_or_404
from custome.models import *
from custome.forms.form_custome import *
from django.contrib import messages

# ================= view bq munisipiu =======================
@login_required
@permission_required_or_404('apps.view_kandidatu')
def kandidatu_list(request):
    obj = Kandidatu.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Kandidatu',
        'data': obj,
    }
    return render(request, 'kandidatu/list.html', context)

@login_required
@permission_required_or_404('apps.view_kandidatu')
def offisial_memeber(request):
    obj = Kandidatu.objects.filter(is_delete=False, is_ofisial_member=True)
    context = {
        'title': 'Membro Ofisial',
        'data': obj,
    }
    return render(request, 'kandidatu/ofisial_member.html', context)

@login_required
@permission_required_or_404('apps.add_kandidatu')
def add_kandidatu(request):
    if request.method == 'POST':
        form = FormKandidatu(request.POST, request.FILES)
        if form.is_valid():
            kandidatu = form.save(commit=False)
            kandidatu.input_by = request.user
            kandidatu.save()
            messages.success(request, 'Aumenta dadus ho susesu!')
            return redirect('kandidatu_list')
    else:
        form = FormKandidatu()
    context = {
        'title': 'Formuláriu Kandidatu',
        'form': form,
        'btn': 'Save',
    }
    return render(request, 'kandidatu/form.html', context)

@login_required
@permission_required_or_404('apps.change_kandidatu')
def edit_kandidatu(request, hashed):
    obj = Kandidatu.objects.get(hashed=hashed, is_delete=False)
    if request.method == 'POST':
        form = FormKandidatu(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            kandidatu = form.save(commit=False)
            kandidatu.update_by = request.user

            kandidatu.save()
            messages.success(request, 'Update dadus ho susesu!')
            if request.user.groups.filter(name='kandidatu').exists():
                return redirect('detallu_kandidatu', hashed)
            else:
                return redirect('kandidatu_list')
    else:
        form = FormKandidatu(instance=obj)
    context = {
        'title': 'Formuláriu Kandidatu',
        'form': form,
        'btn': 'Update',
    }
    return render(request, 'kandidatu/form.html', context)

@login_required
@permission_required_or_404('apps.delete_kandidatu')
def delete_kandidatu(request, hashed):
    obj = Kandidatu.objects.get(hashed=hashed, is_delete=False)
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    return redirect('kandidatu_list')

@login_required
@permission_required_or_404('apps.view_kandidatu')
def detallu_kandidatu(request, hashed):
    obj = get_object_or_404(Kandidatu, hashed=hashed)
    context = {
        'title': f'Datallu [{obj.name}]',
        'data': obj
    }

    return render(request, 'kandidatu/detallu_kandidatu.html', context)

