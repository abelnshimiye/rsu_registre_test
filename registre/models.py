from django.db import models
from django.contrib.auth.models import User

class Province(models.Model):
    code = models.CharField(max_length=10, unique=True)
    nom = models.CharField(max_length=100)
    population_estimee = models.PositiveIntegerField()

    def __str__(self):
        return self.nom


class Commune(models.Model):
    province = models.ForeignKey(Province, on_delete=models.CASCADE, related_name='communes')
    code = models.CharField(max_length=10)
    nom = models.CharField(max_length=100)
    nombre_collines = models.PositiveIntegerField()

    class Meta:
        unique_together = ('province', 'code')  # Ensures code uniqueness per province

    def __str__(self):
        return f"{self.nom} ({self.province.nom})"


class Colline(models.Model):
    commune = models.ForeignKey(Commune, on_delete=models.CASCADE, related_name='collines')
    code = models.CharField(max_length=10)
    nom = models.CharField(max_length=100)
    chef_colline_phone = models.CharField(max_length=15, blank=True, null=True)
    coordonnees_gps = models.JSONField(blank=True, null=True)
    accessible_en_saison_pluies = models.BooleanField(default=True)

    class Meta:
        unique_together = ('commune', 'code')  # Ensures code uniqueness per commune

    def __str__(self):
        return f"{self.nom} ({self.commune.nom})"


class AgentTerrain(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    telephone = models.CharField(max_length=15)
    communes_assignees = models.ManyToManyField(Commune, related_name='agents_terrain')
    date_formation = models.DateField()
    actif = models.BooleanField(default=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

