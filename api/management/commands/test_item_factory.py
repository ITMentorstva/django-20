

from django.core.management.base import BaseCommand
from api.factories import ItemFactory, UserFactory, ProfileFactory

class Command(BaseCommand):

    help = 'Test command to run a factory'

    def handle(self, *args, **options):

        ItemFactory.create_batch(5)
        UserFactory.create_batch(2)

        ProfileFactory.create_batch(10)

        self.stdout.write("Hello world!")