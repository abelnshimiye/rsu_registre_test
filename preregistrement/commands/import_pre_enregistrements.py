

from django.core.management.base import BaseCommand
from preregistrement.views import PreEnregistrementViewSet
from django.core.files import File

class Command(BaseCommand):
    help = 'Import pre-enregistrements from CSV'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='CSV file path')

    def handle(self, *args, **kwargs):
        csv_file = kwargs['csv_file']
        from django.core.files import File
        with open(csv_file, 'rb') as f:
            file_obj = File(f)
            viewset = PreEnregistrementViewSet()
            request = type('Request', (), {'FILES': {'file': file_obj}})()
            response = viewset.batch_upload(request)
            self.stdout.write(str(response.data))