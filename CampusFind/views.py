from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets

from .models import (
    Province,
    Commune,
    SchoolType,
    School,
    SchoolImage,
    Section,
    SchoolSection,
    Favorite,
    Review,
    Notification,
    ContactMessage
)

from .serializers import (
    ProvinceSerializer,
    CommuneSerializer,
    SchoolTypeSerializer,
    SchoolSerializer,
    SchoolImageSerializer,
    SectionSerializer,
    SchoolSectionSerializer,
    FavoriteSerializer,
    ReviewSerializer,
    NotificationSerializer,
    ContactMessageSerializer
)


# =========================
# Province ViewSet
# =========================
class ProvinceViewSet(viewsets.ModelViewSet):
    queryset = Province.objects.all()
    serializer_class = ProvinceSerializer


# =========================
# Commune ViewSet
# =========================
class CommuneViewSet(viewsets.ModelViewSet):
    queryset = Commune.objects.all()
    serializer_class = CommuneSerializer


# =========================
# SchoolType ViewSet
# =========================
class SchoolTypeViewSet(viewsets.ModelViewSet):
    queryset = SchoolType.objects.all()
    serializer_class = SchoolTypeSerializer


# =========================
# School ViewSet
# =========================
class SchoolViewSet(viewsets.ModelViewSet):
    queryset = School.objects.all()
    serializer_class = SchoolSerializer


# =========================
# SchoolImage ViewSet
# =========================
class SchoolImageViewSet(viewsets.ModelViewSet):
    queryset = SchoolImage.objects.all()
    serializer_class = SchoolImageSerializer


# =========================
# Section ViewSet
# =========================
class SectionViewSet(viewsets.ModelViewSet):
    queryset = Section.objects.all()
    serializer_class = SectionSerializer


# =========================
# SchoolSection ViewSet
# =========================
class SchoolSectionViewSet(viewsets.ModelViewSet):
    queryset = SchoolSection.objects.all()
    serializer_class = SchoolSectionSerializer


# =========================
# Favorite ViewSet
# =========================
class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer


# =========================
# Review ViewSet
# =========================
class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


# =========================
# Notification ViewSet
# =========================
class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer


# =========================
# ContactMessage ViewSet
# =========================
class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer