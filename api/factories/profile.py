

import factory
from api.models import Profile
from .user import UserFactory

class ProfileFactory(factory.django.DjangoModelFactory):

    class Meta:
        model = Profile

    user = factory.SubFactory(UserFactory)

    bio = factory.Faker('sentence')
    birth_date = factory.Faker('date_of_birth', minimum_age=18, maximum_age=69)
    location = factory.Faker('city')
    phone_number = factory.Faker('phone_number')