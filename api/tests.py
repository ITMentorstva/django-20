from django.test import TestCase
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import Profile

class ProfileAPITests(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(username="testuser", password="1231312312")
        self.client.force_authenticate(user=self.user)

        self.profile = Profile.objects.create(user=self.user, bio="", birth_date="1993-03-03")

        self.url = f"/api/profiles/{self.user.profile.id}/"

    def test_new(self):
        """
            Tests if profile birth-date can be updated
        """
        self.assertIsNotNone(self.profile.birth_date)

        data = {"birth_date": "1993-09-05"}

        response = self.client.patch(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.user.profile.refresh_from_db()
        self.assertEqual(str(self.user.profile.birth_date), "1993-09-05")