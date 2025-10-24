from django.shortcuts import render
from rest_framework import viewsets
from .models import Province, Commune, Colline, AgentTerrain
from .serializers import ProvinceSerializer, CommuneSerializer, CollineSerializer, AgentTerrainSerializer
from django.views.generic import TemplateView

class HomePageView(TemplateView):  # new
    template_name = 'registre/home.html'


# ------------------ Province ViewSet ------------------
class ProvinceViewSet(viewsets.ModelViewSet):
    queryset = Province.objects.all()
    serializer_class = ProvinceSerializer
    


# ------------------ Commune ViewSet ------------------
class CommuneViewSet(viewsets.ModelViewSet):
    queryset = Commune.objects.all()
    serializer_class = CommuneSerializer
    


# ------------------ Colline ViewSet ------------------
class CollineViewSet(viewsets.ModelViewSet):
    queryset = Colline.objects.all()
    serializer_class = CollineSerializer
    


# ------------------ AgentTerrain ViewSet ------------------
class AgentTerrainViewSet(viewsets.ModelViewSet):
    queryset = AgentTerrain.objects.all()
    serializer_class = AgentTerrainSerializer
    
