from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Province, Commune, Colline, AgentTerrain

# ------------------ Province Serializer ------------------
class ProvinceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Province
        fields = ['id', 'code', 'nom', 'population_estimee']


# ------------------ Commune Serializer ------------------
class CommuneSerializer(serializers.ModelSerializer):
    province = serializers.PrimaryKeyRelatedField(queryset=Province.objects.all())

    class Meta:
        model = Commune
        fields = ['id', 'province', 'code', 'nom', 'nombre_collines']


# ------------------ Colline Serializer ------------------
class CollineSerializer(serializers.ModelSerializer):
    commune = serializers.PrimaryKeyRelatedField(queryset=Commune.objects.all())

    class Meta:
        model = Colline
        fields = [
            'id',
            'commune',
            'code',
            'nom',
            'chef_colline_phone',
            'coordonnees_gps',
            'accessible_en_saison_pluies',
        ]


# ------------------ AgentTerrain Serializer ------------------
class AgentTerrainSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    communes_assignees = serializers.PrimaryKeyRelatedField(
        queryset=Commune.objects.all(),
        many=True
    )

    class Meta:
        model = AgentTerrain
        fields = [
            'id',
            'user',
            'telephone',
            'communes_assignees',
            'date_formation',
            'actif',
        ]

    def create(self, validated_data):
        communes = validated_data.pop('communes_assignees', [])
        agent = AgentTerrain.objects.create(**validated_data)
        agent.communes_assignees.set(communes)
        return agent

    def update(self, instance, validated_data):
        communes = validated_data.pop('communes_assignees', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if communes is not None:
            instance.communes_assignees.set(communes)
        instance.save()
        return instance
