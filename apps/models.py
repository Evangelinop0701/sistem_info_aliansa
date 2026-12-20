from django.db import models
from django.contrib.auth.models import User
import uuid
import random
from django.utils import timezone
from django.core.validators import FileExtensionValidator
from custome.models import Periodo, Municipio, Posto, Suco, Aldeia
from django_summernote.fields import SummernoteTextField
from smart_selects.db_fields import ChainedForeignKey, ChainedManyToManyField

# ======================== Base Model ===============================
class BaseModel(models.Model):
    input_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="created_%(class)s")
    update_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="updated_%(class)s")
    delete_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="deleted_%(class)s")
    is_delete = models.BooleanField(default=False, verbose_name="Deletadu")
    hashed = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Posisaun(BaseModel):
     name = models.CharField(max_length=225, null=True, blank=False, verbose_name='Posisaun')

     def __str__(self):
          return self.name

class Gerente(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Usuário")
    name = models.CharField(max_length=255, null=True, blank=False, verbose_name="Naran Staff")
    sex = models.CharField(max_length=10, choices=[('Mane', 'Mane'), ('Feto', 'Feto')], verbose_name="Sexu")
    pob = models.CharField(max_length=255, null=True, blank=False, verbose_name="Fatin Moris")
    dob = models.DateField(null=True, blank=False, verbose_name="Data Moris")
    posisaun = models.ForeignKey(Posisaun, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Posisaun")
    adress = models.TextField(null=True, blank=False, verbose_name="Hela Fatin")
    mun = models.ForeignKey(Municipio, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Munisipiu")
    postu = models.ForeignKey(Posto, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Postu Administrativu")
    suco = models.ForeignKey(Suco, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Suco")
    aldeia = models.ForeignKey(Aldeia, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Aldeia")
    no_tlf = models.CharField(max_length=20, null=True, unique=True, blank=False, verbose_name="Númeru Telefóne")
    email = models.EmailField(max_length=255, null=True, blank=False, verbose_name="Email")
    photo = models.ImageField(upload_to='gerente_photos/', validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png'])], null=True, blank=True, verbose_name="Foto Staff")
    is_active = models.BooleanField(default=True, verbose_name="Estado")

    def __str__(self):
        return f"{self.name} - {self.no_tlf} - {self.adress}"


class Kandidatu(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Usuário")
    name = models.CharField(max_length=255, null=True, blank=False, verbose_name="Naran Kandidatu")
    sex = models.CharField(max_length=10, choices=[('Mane', 'Mane'), ('Feto', 'Feto')], verbose_name="Sexu")
    idade = models.PositiveIntegerField(null=True, blank=False, verbose_name="Idade")
    adress = models.TextField(null=True, blank=False, verbose_name="Hela Fatin")
    dob = models.DateField(null=True, blank=False, verbose_name="Data Moris")
    email = models.EmailField(max_length=255, unique=True, null=True, blank=False, verbose_name="Email")
    is_use_fb = models.BooleanField(default=False, verbose_name="Iha Facebook")
    id_facebook = models.CharField(max_length=255, null=True, blank=True, verbose_name="ID Facebook")
    estadu_civil = models.CharField(max_length=20, choices=[('Casadu', 'Casadu'), ('Estudante', 'Estudante'), ('Universidade', 'Universidade')], verbose_name="Estadu Civil")
    no_tlf = models.CharField(max_length=20, null=True, blank=False, verbose_name="Númeru Telefóne")
    mun = models.ForeignKey(Municipio, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Munisipiu")
    postu = models.ForeignKey(Posto, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Postu Administrativu")
    suco = models.ForeignKey(Suco, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Suco")
    aldeia = models.ForeignKey(Aldeia, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Aldeia")
    photo = models.ImageField(upload_to='kandidatu_photos/', validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png'])], null=True, blank=True, verbose_name="Foto Kandidatu")

    is_active = models.BooleanField(default=True, verbose_name="Estado")
    is_complet_doc = models.BooleanField(default=False, verbose_name="Documentos Kompletu")
    is_intrevista = models.BooleanField(default=False, verbose_name="Entrevista")
    is_completed_modul = models.BooleanField(default=False, verbose_name="Treinamentu Kompleta")
    is_ofisial_member = models.BooleanField(default=False, verbose_name="Membro Ofisial")


    def save(self, *args, **kwargs):
        # Apaga foto antigu se troka
        if self.hashed:
            try:
                old_instance = Kandidatu.objects.get(hashed=self.hashed)
                # Verifica se foto troka no foto antigu existe
                if old_instance.photo and old_instance.photo != self.photo:
                    # Apaga ficheiru físiku
                    old_instance.photo.delete(save=False)
            except Kandidatu.DoesNotExist:
                pass
        
        super().save(*args, **kwargs)
    
    def delete(self, *args, **kwargs):
        # Apaga foto bainhira rekord delete
        if self.photo:
            self.photo.delete(save=False)
        super().delete(*args, **kwargs)

    def __str__(self):
        return f"{self.name} - {self.idade} - {self.adress}"

class Documentos(BaseModel):
    name = models.CharField(max_length=255, null=True, blank=False, verbose_name="Tipo Documentos")
    obs = models.TextField(null=True, blank=True, verbose_name='Obs')
    is_active = models.BooleanField(default=False, null=True, blank=False, verbose_name='Estado')

    def __str__(self):
        return f"{self.name}"

class SelesaunDokumento(BaseModel):
    kandidatu_id = models.ForeignKey(Kandidatu, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Kandidatu")
    periodo_id = models.ForeignKey(Periodo, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Períodu Akademiku")
    document = models.ForeignKey(Documentos, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Tipo Documento")
    dokumen_file = models.FileField(upload_to='dokumen_kandidatu/', validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx'])], verbose_name="Dokumentu Kandidatu")
    obs = models.TextField(null=True, blank=True, verbose_name="Observasaun")
    is_active = models.BooleanField(default=False, null=True, blank=False, verbose_name='Estado')
    score = models.DecimalField(default=0, max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='Scoore')
    def __str__(self):
        return f"{self.kandidatu_id.name} - {self.is_delete}"


class Entrevista(BaseModel):
    kandidatu_id = models.ForeignKey(Kandidatu, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Kandidatu")
    periodo_id = models.ForeignKey(Periodo, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Períudu Akademiku")
    data_entrevista = models.DateTimeField(null=True, blank=True, verbose_name="Data Entrevista")
    is_active = models.BooleanField(default=False, null=True, blank=False, verbose_name='Estado')
    score = models.DecimalField(default=0, max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='Scoore')
    is_selected = models.BooleanField(default=False, null=True, blank=False, verbose_name='Selecionadu')
    obs = models.TextField(null=True, blank=True, verbose_name="Observasaun")

    def __str__(self):
        return f"{self.kandidatu_id.name} - {self.periodo_id.periodo}"

class TreinamentuModul(BaseModel):
    CHOISES = [
        ('Mane','Mane'),
        ('Feto','Feto'),
    ]
    naran_modul = models.CharField(max_length=255, null=True, blank=False, verbose_name="Naran Modul Treinamentu")
    file_modul = models.FileField(upload_to='modul_treinamentu/', validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx'])], verbose_name="Modul Treinamentu")
    ktg = models.CharField(max_length=100, null=True,choices=CHOISES, blank=False, verbose_name='Kategoria Modulo')
    obs = models.TextField(null=True, blank=True, verbose_name="Observasaun")
    is_active = models.BooleanField(default=False, null=True, blank=False, verbose_name='Estado')

    def __str__(self):
        return f"{self.naran_modul} - {self.file_modul.name}"

class PresensaTreinamentu(BaseModel):
    kandidatu_id = models.ForeignKey(Kandidatu, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Kandidatu")
    data_presensa = models.DateTimeField(default=timezone.now, verbose_name="Data Presensa")
    step_presensa = models.CharField(max_length=50, choices=[('1', '1'), ('2', '2'), ('3', '3')], verbose_name="Step Presensa")
    modul = models.ForeignKey(TreinamentuModul, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Modul Treinamentu")
    obs = models.TextField(null=True, blank=True, verbose_name="Observasaun")
    is_active = models.BooleanField(default=False, null=True, blank=False, verbose_name='Estado')

    def __str__(self):
        return f"{self.kandidatu_id.name} - {self.data_presensa}"
    

class MembroOfisial(BaseModel):
    kandidatu_id = models.ForeignKey(Kandidatu, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Kandidatu")
    data_membro = models.DateTimeField(default=timezone.now, verbose_name="Data Membro")
    end_data = models.DateTimeField(null=True, blank=True, verbose_name="Data Membro Remata")
    obs = models.TextField(null=True, blank=True, verbose_name="Observasaun")

    def __str__(self):
        return f"{self.kandidatu_id.name}"

class Programa(BaseModel):
    gerente = models.ForeignKey(Gerente, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Kordenador Programa")
    name = models.CharField(max_length=255, null=True, blank=False, verbose_name="Naran Programa")
    deskrisaun = models.TextField(null=True, blank=True, verbose_name='Descrisaun Programa')

    def __str__(self):
            return f"{self.name} - {self.gerente.name}"

class Atividade(BaseModel):
    programa =  models.ForeignKey(Programa, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Programa")
    naran_atividade = models.CharField(max_length=255, null=True, blank=False, verbose_name="Naran Atividade")
    data_atividade = models.DateTimeField(default=timezone.now, verbose_name="Data Atividade")
    fasilitador =  models.ForeignKey(MembroOfisial, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Fasilitador")
    periodo =  models.ForeignKey(Periodo, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Periodo")
    obs = models.TextField(null=True, blank=True, verbose_name="Observasaun")

    def __str__(self):
        return f"{self.naran_atividade} - {self.data_atividade}"

class Trimestre(BaseModel):
    TRIMESTRE_CHOICES = [
            ('T1-Primeiro Trimestre', 'Primeiro Trimestre'),
            ('T2-Segundo Trimestre', 'Segundo Trimestre'),
            ('T3-Terseiro Trimestre', 'Terseiro Trimestre'),
            ('T4-Quarta Trimestre', 'Quarta Trimestre'),
            ('T5-Quinto Trimestre', 'Quinto Trimestre'),
        ]
    name = models.CharField(max_length=255, null=True, blank=False, choices=TRIMESTRE_CHOICES, verbose_name="Naran Trimestre")

    def __str__(self):
            return f"{self.name}"
    
class FulanKadaTrimestre(BaseModel):
    MES_CHOICES = [
        ('Janeiru', 'Janeiru'),
        ('Febreiru', 'Febreiru'),
        ('Marsu', 'Marsu'),
        ('Abril', 'Abril'),
        ('Maiu', 'Maiu'),
        ('Juñu', 'Juñu'),
        ('Jullu', 'Jullu'),
        ('Agostu', 'Agostu'),
        ('Setembru', 'Setembru'),
        ('Outubru', 'Outubru'),
        ('Novembru', 'Novembru'),
        ('Dezembru', 'Dezembru'),
    ]
    name = models.CharField(max_length=255, null=True, blank=False, choices=MES_CHOICES, verbose_name="Naran Fulan")

    def __str__(self):
                return f"{self.name}"

class WeekAtividade(BaseModel):
    WEEK_CHOICES = [
            ('w1', 'W1'),
            ('w2', 'W2'),
            ('w3', 'W3'),
            ('w4', 'W4'),
            ('5w', 'W5'),
            ('w6', 'W6'),
        ]
    name = models.CharField(max_length=255, null=True, choices=WEEK_CHOICES, blank=False, verbose_name="Naran Fulan")

    def __str__(self):
                return f"{self.name}"

class ProgeresuAtividade(BaseModel):
    atividade = models.ForeignKey(Atividade, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Atividade")
    name = models.TextField(null=True, blank=True, verbose_name='Naran Atividade')
    data = models.DateField(null=True, blank=False, verbose_name='Data Registu')
    trimestre = models.ForeignKey(Trimestre, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Trimestre")
    fulan = models.ForeignKey(FulanKadaTrimestre, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Atividade Kada Fulan")
    week = models.ForeignKey(WeekAtividade, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Semana dahira")
    partisipante = models.PositiveBigIntegerField(default=0, null=True, blank=False, verbose_name='Partsipante')
    mun = models.ForeignKey(
        Municipio, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=False, 
        verbose_name="Municipio"
    )
    
    # ✅ KORRETO: chained_model_field = "municipio" (field iha model Posto)
    posto = ChainedForeignKey(
        Posto,
        chained_field="mun",                 # Field iha model atual
        chained_model_field="municipio_id",     # Field iha model Posto (husu "municipio")
        show_all=False,
        auto_choose=True,
        sort=True,
        null=True,
        blank=False,
        verbose_name="Posto Admistrativo",
        on_delete=models.CASCADE
    )
    
    # ✅ KORRETO: chained_model_field = "posto" (field iha model Suco)
    suco = ChainedForeignKey(
        Suco,
        chained_field="posto",               # Field iha model atual
        chained_model_field="posto_id",         # Field iha model Suco (husu "posto")
        show_all=False,
        auto_choose=True,
        sort=True,
        null=True,
        blank=False,
        verbose_name="Suco",
        on_delete=models.CASCADE
    )
    
    # ✅ KORRETO: chained_model_field = "suco" (field iha model Aldeia)
    aldeia = ChainedForeignKey(
        Aldeia,
        chained_field="suco",                # Field iha model atual
        chained_model_field="suco_id",          # Field iha model Aldeia (husu "suco")
        show_all=False,
        auto_choose=True,
        sort=True,
        null=True,
        blank=False,
        verbose_name="Aldeia",
        on_delete=models.CASCADE
    )
    obs = models.TextField(null=True, blank=True, verbose_name="Observasaun")

    def __str__(self):
        return f"{self.atividade.naran_atividade}"


# ================= model ba aplikasaun ========================
class KriteriaAplikasaun(BaseModel):
     name = models.CharField(max_length=255, null=True, blank=False, verbose_name="Naran Kriteria")
     dsc = models.TextField(null=True, blank=True, verbose_name="Deskrisaun")

     def __str__(self):
             return f"{self.name}"

class Perguntas(BaseModel):
    perguntas = models.TextField(null=True, blank=True, verbose_name="Deskrisaun")
    is_active = models.BooleanField(default=False, null=True, blank=False, verbose_name='Estado Perguntas')

    def __str__(self):
        return f"{self.perguntas}"

class Aplikasaun(BaseModel):
    name = models.CharField(max_length=255, null=True, blank=False, verbose_name="Naran Aplikasaun")
    kriteria = models.ManyToManyField(KriteriaAplikasaun, blank=True, related_name='kriteria_aplikasaun_set', verbose_name='Kriteria Sira')
    doc = models.ManyToManyField(Documentos, null=True, related_name='documentos_set', verbose_name='Documentos Presisa')
    data_loke = models.DateField(null=True, blank=False, verbose_name='Data Loke Aplikasaun')
    data_taka = models.DateField(null=True, blank=False, verbose_name='Data Taka Aplikasaun')
    is_active = models.BooleanField(default=False, null=True, blank=False, verbose_name='Estado Aplikasaun')
    perguntas = models.ManyToManyField(Perguntas, blank=False, related_name='perguntas_set', verbose_name='Perguntas Atribuidos')
    dsc = SummernoteTextField(null=True, verbose_name='Informasaun Kriteria & Benefisio Aplikasaun')

    def __str__(self):
        return f"{self.name}"

class AplayAplikasaun(BaseModel):
    aplikasaun = models.ForeignKey(Aplikasaun, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Aplikasaun")
    kandidatu = models.ForeignKey(Kandidatu, on_delete=models.CASCADE, null=True, blank=False, verbose_name='Kandidatu')
    data_aplika = models.DateField(verbose_name='Data Aplika')
    is_active = models.BooleanField(default=False, null=True, blank=False, verbose_name='Estado')
    is_expire = models.BooleanField(default=False, null=True, blank=False, verbose_name='Expire')

    def __str__(self):
        return f"{self.aplikasaun.name}"

class RespostaPerguntas(BaseModel):
    apk_aplay = models.ForeignKey(AplayAplikasaun, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Aplikasaun")
    pergunta = models.ForeignKey(Perguntas, on_delete=models.CASCADE, null=True, blank=False, verbose_name="Perguntas")
    resposta = models.TextField(null=True, blank=False, verbose_name='Reposta Perguntas')
    score = models.DecimalField(default=0, max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='Scoore')
    resposta_korrige = models.TextField(null=True, blank=False, verbose_name='Reposta Curigido')
    sugestaun = models.TextField(null=True, blank=False, verbose_name='Sugestaun')
    feedback = models.TextField(null=True, blank=False, verbose_name='Feedback')

    def __str__(self):
            return f"{self.pergunta.perguntas}"





