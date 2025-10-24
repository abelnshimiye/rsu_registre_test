from rest_framework import serializers
from .models import PreEnregistrement

class PreEnregistrementSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreEnregistrement
        fields = '__all__'
        read_only_fields = ['date_creation', 'date_validation', 'statut']

class PreEnregistrementValidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreEnregistrement
        fields = ['statut']