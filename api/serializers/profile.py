
from rest_framework import serializers
from ..models import Profile

class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = Profile
        fields = ['bio', 'profile_picture', 'location', 'phone_number', 'birth_date']