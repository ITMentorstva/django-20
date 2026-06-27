
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from ..models import Item

class ItemAPITests(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(username="merchant", password="password_123")
        self.client.force_authenticate(user=self.user)

        self.list_url = "/api/items/"

    def test_create_item(self):
        """
            Tests if a new item can be created via POST
        """
        data = {
            "name": "Gaming mouse",
            "description": "This is a gaming mouse",
            "price": "59.99"
        }

        response = self.client.post(self.list_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Item.objects.count(), 1)

        new_item = Item.objects.first()
        self.assertEqual(new_item.name, "Gaming mouse")
        self.assertEqual(str(new_item.price), "59.99")

    def test_update_item(self):
        """
            Tests if an item can be updated
        """

        item = Item.objects.create(
            name="Old keyboard",
            description="Dusty keys",
            price="19.99"
        )

        new_data = {
            "name": "New keyboard"
        }

        response = self.client.patch(f"/api/items/{item.id}/", new_data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        item.refresh_from_db()

        self.assertEqual(item.name, "New keyboard")