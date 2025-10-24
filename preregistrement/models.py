from django.db import models
from django.contrib.auth.models import User
from registre.models import Colline, AgentTerrain  # assuming core models are in core app
from django.utils import timezone


WORKFLOW_STATES = [
    ('draft', 'Draft'),
    ('validated', 'Validated'),
    ('rejected', 'Rejected'),
]

class PreEnregistrement(models.Model):
    # Personal info
    nom = models.CharField(max_length=255)
    prenoms = models.CharField(max_length=255, help_text="Multiple first names separated by ; or ,")
    date_naissance = models.DateField(null=True, blank=True)
    telephone = models.CharField(max_length=20, blank=True, null=True)

    # Location & assignment
    colline = models.ForeignKey(Colline, on_delete=models.SET_NULL, null=True, related_name='pre_enregistrements')
    agent = models.ForeignKey(AgentTerrain, on_delete=models.SET_NULL, null=True, blank=True, related_name='pre_enregistrements')

    # Workflow
    statut = models.CharField(max_length=20, choices=WORKFLOW_STATES, default='draft')
    date_creation = models.DateTimeField(auto_now_add=True)
    date_validation = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('nom', 'prenoms', 'date_naissance', 'colline')

    def __str__(self):
        return f"{self.nom} {self.prenoms} - {self.colline.nom if self.colline else 'N/A'}"

    def valider(self):
        self.statut = 'validated'
        self.date_validation = timezone.now()
        self.save()