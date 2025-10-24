from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import PreEnregistrement
from .serializers import PreEnregistrementSerializer, PreEnregistrementValidateSerializer
import csv, io, chardet
from datetime import datetime
import re

class PreEnregistrementViewSet(viewsets.ModelViewSet):
    queryset = PreEnregistrement.objects.all().order_by('-date_creation')
    serializer_class = PreEnregistrementSerializer

    @action(detail=False, methods=['post'])
    def batch_upload(self, request):
        """
        Upload CSV of pre-registrations
        """
        file = request.FILES.get('file')
        if not file:
            return Response({"error": "No file provided"}, status=status.HTTP_400_BAD_REQUEST)

        # Detect encoding
        raw_data = file.read()
        result = chardet.detect(raw_data)
        encoding = result['encoding'] if result['encoding'] else 'utf-8'
        file.seek(0)

        decoded_file = io.StringIO(raw_data.decode(encoding))
        reader = csv.DictReader(decoded_file)

        created = []
        duplicates = []

        for row in reader:
            nom = row.get('nom', '').strip()
            prenoms = row.get('prenoms', '').strip()
            date_naissance = self.parse_date(row.get('date_naissance', ''))
            telephone = self.clean_phone(row.get('telephone', ''))
            colline_code = row.get('colline_code', '').strip()

            # Find colline
            from core.models import Colline
            colline = Colline.objects.filter(code=colline_code).first()

            # Duplicate detection
            existing = PreEnregistrement.objects.filter(
                Q(nom__iexact=nom) &
                Q(prenoms__iexact=prenoms) &
                Q(date_naissance=date_naissance) &
                Q(colline=colline)
            ).first()

            if existing:
                duplicates.append({'nom': nom, 'prenoms': prenoms})
                continue

            pre = PreEnregistrement.objects.create(
                nom=nom,
                prenoms=prenoms,
                date_naissance=date_naissance,
                telephone=telephone,
                colline=colline
            )
            created.append(pre.id)

        return Response({"created": created, "duplicates": duplicates})

    @action(detail=False, methods=['get'])
    def by_colline(self, request):
        colline_id = request.query_params.get('colline')
        if not colline_id:
            return Response({"error": "colline param required"}, status=status.HTTP_400_BAD_REQUEST)
        queryset = self.queryset.filter(colline_id=colline_id)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def valider(self, request, pk=None):
        pre = self.get_object()
        pre.valider()
        return Response({'status': 'validated'})

    # Utilities
    def clean_phone(self, phone):
        if not phone:
            return ''
        phone = phone.strip().replace(' ', '').replace('-', '')
        if not phone.startswith('+257'):
            phone = '+257' + phone.lstrip('0')
        return phone

    def parse_date(self, date_str):
        if not date_str:
            return None
        date_str = date_str.lower().replace('vers ', '')
        for fmt in ['%d/%m/%Y', '%m/%d/%Y', '%Y']:
            try:
                return datetime.strptime(date_str, fmt).date()
            except:
                continue
        return None