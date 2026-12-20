from django.shortcuts import render,redirect
from apps.models import *
from apps.forms.form import FormKandidatu
from django.contrib.auth import login, authenticate
from django.db.models import Sum, Count

# Create your views here.
def firs_page(request):
    apk = Aplikasaun.objects.filter(is_delete=False, is_active=True).first()
    context = {
            'title': 'Sistema Informsaun Girl Alience',
            'apk': apk
    }

    return render(request, 'front_end/home.html', context)

def about_us(request):
    context = {
        'title': 'About US'
    }

    return render(request, 'about_us.html', context)

def membros(request):
    total_memebro = Kandidatu.objects.filter(is_delete=False, is_ofisial_member=True).count()
    total_m_mane = Kandidatu.objects.filter(is_delete=False, sex='Mane', is_ofisial_member=True).count()
    total_m_feto = Kandidatu.objects.filter(is_delete=False, sex='Feto', is_ofisial_member=True).count()

    total_atv_mun = (
            ProgeresuAtividade.objects
            .values('atividade__fasilitador__kandidatu_id__name')
            .annotate(total_atv=Count('atividade')).order_by('-total_atv')
        )

    total_fasilitador_mun = (
                ProgeresuAtividade.objects
                .values('mun__naran')
                .annotate(total_atv=Count('atividade__fasilitador')).order_by('-total_atv')
            )


    membro = MembroOfisial.objects.all()
    context = {
        'title': 'Membros',
        'total_memebro':total_memebro,
        'total_m_feto':total_m_feto,
        'total_m_mane':total_m_mane,
        'membro':membro,
        'total_atv_mun':total_atv_mun,
        'total_fasilitador_mun':total_fasilitador_mun,
    }
    return render(request, 'membro.html', context)

def aplikasaun(request):
    apk = Aplikasaun.objects.filter(is_delete=False, is_active=True).first()
    kriteria = apk.kriteria.all()
    doc = apk.doc.all()
    perguntas = apk.perguntas.all()
   
    context = {
        'title': 'Aplikasaun',
        'apk': apk,
        'kriteria': kriteria,
        'doc': doc,
        'perguntas': perguntas,
    }
    return render(request, 'apk_page.html', context)

def registo_kandidatu(request):
    if request.method == 'POST':
        form = FormKandidatu(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save()

            usuario = authenticate(
                request,
                username=obj.email,
                password='password123'
            )
            
            if usuario is not None:
                login(request, usuario)
                return redirect('home')
    else:
        form = FormKandidatu()
    apk = Aplikasaun.objects.filter(is_delete=False, is_active=True).first()
    context = {
        'title':'Formulario Registo',
        'form': form,
        'apk': apk,
        'btn':'Save'
    }

    return render(request, 'form_register_aplikante.html', context)

def aplikasaun(request):
    apk = Aplikasaun.objects.filter(is_delete=False, is_active=True).first()
    kriteria = apk.kriteria.all()
    doc = apk.doc.all()
    perguntas = apk.perguntas.all()
   
    context = {
        'title': 'Aplikasaun',
        'apk': apk,
        'kriteria': kriteria,
        'doc': doc,
        'perguntas': perguntas,
    }
    return render(request, 'apk_page.html', context)

def registo_membru(request):
    if request.method == 'POST':
        form = FormKandidatu(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save()
            usuario = authenticate(request,username=obj.email,password='password123')
                        
            if usuario is not None:
               login(request, usuario)
               return redirect('home')

    else:
        form = FormKandidatu()
    context = {
        'title':'Formulario Registo',
        'form': form,
        'btn':'Save'
    }

    return render(request, 'forms.html', context)


def programa(request):
    programa = Programa.objects.filter(is_delete=False)
    context = {
        'title':'Programa Sira',
        'data': programa
    }

    return render(request, 'programa.html', context)

def atividade_sira(request):
    atv = Atividade.objects.filter(is_delete=False)
    context = {
        'title':'Atividade Sira',
        'data': atv
    }

    return render(request, 'atividade.html', context)
        