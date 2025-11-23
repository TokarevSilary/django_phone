import argparse
import csv

from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):

    def handle(self, *args, **options):
        with open('phones.csv', 'r') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for phone in phones:
            save_model = Phone(id=phone['id'],
                               name=phone['name'],
                               price=phone['price'],
                               image=phone['image'],
                               release_date=phone['release_date'],
                               lte_exists=phone['lte_exists'])

            save_model.save()
        if options['name']:
            name = options.get('name')
            self.stdout.write(f'привет {name}')

    def add_arguments(sels, parser):
        parser.add_argument('-s',
                            '--name',
                            type=str,
                            default=None,
                            help='это все равно тренировка')
