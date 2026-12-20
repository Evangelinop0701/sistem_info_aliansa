from django.db import models
import uuid


class Periodo(models.Model):
   periodo = models.IntegerField(null=True, blank=False, verbose_name='Períodu Akademiku')
   hashed = models.UUIDField(default=uuid.uuid4, null=True, blank=False, editable=False, unique=True)
   is_active = models.BooleanField(default=False, verbose_name='Estado')

   def __str__(self):
      return f"{self.periodo}"

class Municipio(models.Model):
   id = models.CharField(max_length=11, primary_key=True, verbose_name='Id Municipio')
   naran = models.CharField(max_length=80, null=True, blank=False, verbose_name='Municipio')
   obs = models.CharField(max_length=100, null=True, blank=False, verbose_name='Observasaun')
   posisaun = models.CharField(max_length=15, null=True, blank=False, choices=[('Nacional','Nacional'),('Estrangeiru','Estrangeiru')], verbose_name='Posisaun')
   hashed = models.UUIDField(default=uuid.uuid4, null=True, blank=False, editable=False, unique=True)

   def __str__(self):
      return f"{self.naran}"

class Posto(models.Model):
   id = models.CharField(max_length=11, primary_key=True, verbose_name='Id Posto')
   naran = models.CharField(max_length=80, null=True, blank=False, verbose_name='Postu Admistrativo')
   municipio_id = models.ForeignKey(Municipio, on_delete=models.CASCADE, verbose_name='Municipio')
   obs = models.CharField(max_length=100, null=True, blank=False, verbose_name='Observasaun')
   hashed = models.UUIDField(default=uuid.uuid4, null=True, blank=False, editable=False, unique=True)

   def __str__(self):
      return f"{self.naran}"

class Suco(models.Model):
   id = models.CharField(max_length=11, primary_key=True, verbose_name='Id Suco')
   naran = models.CharField(max_length=80, null=True, blank=False, verbose_name='Suco')
   posto_id = models.ForeignKey(Posto, on_delete=models.CASCADE, null=True, blank=False, verbose_name='Posto Admistrativo')
   obs = models.CharField(max_length=100, null=True, blank=False, verbose_name='Observasaun')
   hashed = models.UUIDField(default=uuid.uuid4, null=True, blank=False, editable=False, unique=True)

   def __str__(self):
     return f"{self.naran}"

class Aldeia(models.Model):
   id = models.CharField(max_length=11, primary_key=True, verbose_name='Id Aldeia')
   naran = models.CharField(max_length=80, null=True, blank=False, verbose_name='Aldeia')
   suco_id = models.ForeignKey(Suco, on_delete=models.CASCADE, null=True, blank=False, verbose_name='Suco')
   obs = models.CharField(max_length=100, null=True, blank=False, verbose_name='Observasaun')
   hashed = models.UUIDField(default=uuid.uuid4, null=True, blank=False, editable=False, unique=True)

   def __str__(self):
      return f"{self.naran}"


