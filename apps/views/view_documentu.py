from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from apps.forms.form import *
from apps.forms.form_selecsaun_doc import FormSelesaunDokumentos
from sistem_info_aliansa.decorators import permission_required_or_404
from custome.models import *
from django.contrib import messages

# ================= view bq dokumento =======================
@login_required
@permission_required_or_404('apps.view_kandidatu')
def page_kandidatu(request):
    # Koleka hotu kandidatu
    kandidatus = Kandidatu.objects.filter(is_delete=False)
    context = {
        'title': 'Lista Kandidatu',
        'data': kandidatus,
    }
    return render(request, 'documento/kandidatu_list.html', context)

@login_required
@permission_required_or_404('apps.view_selesaundokumento')
def selesaun_dokumentos_list(request, hashed):
    obj = get_object_or_404(Kandidatu, hashed=hashed, is_delete=False)  # Better than .get()
    data = SelesaunDokumento.objects.filter(is_delete=False, periodo_id__is_active=True, kandidatu_id=obj)
    
    context = {
        'title': 'Lista Selesaun Dokumentos',
        'data': data,
        'obj': obj,
    }
    return render(request, 'documento/list.html', context)

@login_required
@permission_required_or_404('apps.add_selesaundokumento')
def add_selesaun_dokumentos(request, hashed):
    kandidatu = get_object_or_404(Kandidatu, hashed=hashed, is_delete=False)
    # Kria instancia foun ho kandidatu
    selesaun_dokumento = SelesaunDokumento(kandidatu_id=kandidatu)
    if request.method == 'POST':
        form = FormSelesaunDokumentos(request.POST, request.FILES, instance=selesaun_dokumento)
        if form.is_valid():
            selesaun_dokumento = form.save(commit=False)  # Get the instance
            selesaun_dokumento.input_by = request.user      # Assign the related Kandidatu instance
            selesaun_dokumento.save()                     # Save the instance
            messages.success(request, 'Aumenta dadus ho susesu!')
            if request.user.groups.filter(name='kandidatu').exists():
                return redirect('home')
            else:
                return redirect('selesaun_dokumentos_list', hashed=hashed)
    else:
        form = FormSelesaunDokumentos(instance=selesaun_dokumento)
    context = {
        'title': 'Formuláriu Selesaun Dokumentos',
        'form': form,
        'btn': 'Save',
        'obj': kandidatu,  # Pass the Kandidatu instance to the template
    }
    return render(request, 'documento/form.html', context)

@login_required
@permission_required_or_404('apps.change_selesaundokumento')
def edit_selesaun_dokumentos(request, hashed):
    obj = get_object_or_404(SelesaunDokumento, hashed=hashed)  # Better than .get()
    
    if request.method == 'POST':
        form = FormSelesaunDokumentos(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            selesaun_dokumento = form.save(commit=False)  # Get the instance
            selesaun_dokumento.update_by = request.user   # Assign to instance, not form
            
            # Handle photo correctly
            if 'dokumen_file' in request.FILES:
                # Delete old file if it exists
                if obj.dokumen_file:
                    obj.dokumen_file.delete(save=False)
                selesaun_dokumento.dokumen_file = request.FILES['dokumen_file']
            # If no new photo, keep the existing one (already in the instance)
            
            selesaun_dokumento.save()  # Save the instance
            messages.success(request, 'Update dadus ho susesu!')
            if request.user.groups.filter(name='kandidatu').exists():
                return redirect('home')
            else:
                return redirect('selesaun_dokumentos_list', hashed=obj.kandidatu_id.hashed)
    else:
        form = FormSelesaunDokumentos(instance=obj)
    
    context = {
        'title': 'Formuláriu Selesaun Dokumentos',
        'form': form,
        'btn': 'Update',
        'obj': obj.kandidatu_id
    }
    return render(request, 'documento/form.html', context)

@login_required
@permission_required_or_404('apps.delete_selesaundokumento')
def delete_selesaun_dokumentos(request, hashed):
    obj = get_object_or_404(SelesaunDokumento, hashed=hashed, is_delete=False)  # Better than .get()
    hashed2=obj.kandidatu_id.hashed
    obj.is_delete = True
    obj.delete_by = request.user
    obj.save()
    messages.success(request, 'Hamos dadus ho susesu!')
    if request.user.groups.filter(name='kandidatu').exists():
        return redirect('home')
    else:
        return redirect('selesaun_dokumentos_list', hashed=hashed2)


@login_required
@permission_required_or_404('apps.change_selesaundokumento')
def verifikasaun_dokumentos(request, hashed):
    obj = get_object_or_404(SelesaunDokumento, hashed=hashed, is_delete=False)  # Better than .get()
    hashed2=obj.kandidatu_id.hashed
    obj.is_active = True
    obj.score = 100
    obj.update_by = request.user
    obj.save()
    messages.success(request, 'Verfikasaun ho Susesu!!')
    return redirect('verifica_apk', hashed=hashed2)

@login_required
@permission_required_or_404('apps.delete_selesaundokumento')
def kansela_verifikasaun_dokumentos(request, hashed):
    obj = get_object_or_404(SelesaunDokumento, hashed=hashed, is_delete=False)  # Better than .get()
    hashed2=obj.kandidatu_id.hashed
    obj.is_active = False
    obj.score = 0
    obj.update_by = request.user
    obj.save()
    messages.success(request, 'Kansela Verfikasaun ho Susesu!!')
    return redirect('verifica_apk', hashed=hashed2)

