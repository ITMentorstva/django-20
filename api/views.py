from django.shortcuts import render

from .models import Item, Profile
from .serializers import ItemSerializer, RegisterSerializer, ProfileSerializer
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from .permissions import IsProfileOwnerOrReadOnly
from rest_framework.permissions import IsAuthenticated
from django.core.cache import cache
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_headers

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer

    permission_classes = [IsAuthenticated, IsProfileOwnerOrReadOnly]

    # /api/profiles
    @method_decorator(cache_page(60 * 15))
    @method_decorator(vary_on_headers('Authorization'))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    # /api/profiles/{ID} -> cache treba da traje 60 minuta
    @method_decorator(cache_page(3600))
    @method_decorator(vary_on_headers('Authorization'))
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

    filter_backends = [SearchFilter, DjangoFilterBackend]
    search_fields = ['name','description','created_at']

    filterset_fields = {
        'price': ['gte', 'lte', 'exact'],
        'created_at': ['gte', 'lte', 'exact', 'date']
    }

    @action(detail=False, methods=['get'])
    def cheapest(self, request):

        cache_key = "items:cheapest"
        cached_data = cache.get(cache_key) #izvlacimo podatke iz REDIS-a

        if cached_data:
            return Response(cached_data)

        article = Item.objects.order_by('price').first()
        if article:
            serializer = ItemSerializer(article)
            cache.set(cache_key, serializer.data, timeout=3600)
            return Response(serializer.data)

        return Response({'error': 'There is no data at the moment'}, status=400)


class RegisterView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()
            tokens = serializer.get_tokens(user)

            return Response({
                'message': 'Created new user',
                'data': serializer.data,
                'tokens': tokens
            }, status=201)

        return Response(serializer.errors, status=400)
