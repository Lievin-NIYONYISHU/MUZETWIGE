from django.contrib.auth.models import User
from django.http import HttpResponse
from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser

from django_filters.rest_framework import DjangoFilterBackend

from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.views import TokenObtainPairView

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
    UserSerializer,
    MyTokenObtainPairSerializer,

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


# ======================================
# JWT LOGIN VIEW
# ======================================
#def home(request):
 # return HttpResponse("Bienvenue sur ma page d'accueil !")
     
def home(request):
    return render(request, 'home.html')
    
    
class MyTokenObtainPairView(TokenObtainPairView):

    serializer_class = MyTokenObtainPairSerializer


# ======================================
# USER VIEWSET
# ======================================
class UserViewSet(viewsets.ModelViewSet):

    queryset = User.objects.all()

    serializer_class = UserSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsAdminUser]


# ======================================
# PROVINCE VIEWSET
# ======================================
class ProvinceViewSet(viewsets.ModelViewSet):

    queryset = Province.objects.all()

    serializer_class = ProvinceSerializer

    permission_classes = [IsAdminUser]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {
        'name': ['iexact', 'icontains'],
    }


# ======================================
# COMMUNE VIEWSET
# ======================================
class CommuneViewSet(viewsets.ModelViewSet):

    queryset = Commune.objects.all()

    serializer_class = CommuneSerializer

    permission_classes = [IsAdminUser]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {
        'name': ['iexact', 'icontains'],
        'province': ['exact'],
    }


# ======================================
# SCHOOL TYPE VIEWSET
# ======================================
class SchoolTypeViewSet(viewsets.ModelViewSet):

    queryset = SchoolType.objects.all()

    serializer_class = SchoolTypeSerializer

    permission_classes = [IsAdminUser]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {
        'name': ['iexact', 'icontains'],
    }


# ======================================
# SCHOOL VIEWSET
# ======================================
class SchoolViewSet(viewsets.ModelViewSet):

    queryset = School.objects.all()

    serializer_class = SchoolSerializer

    permission_classes = [IsAdminUser]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {

        'name': ['iexact', 'icontains'],

        'province': ['exact'],

        'commune': ['exact'],

        'school_type': ['exact'],

        'is_internat': ['exact'],

        'school_fees': ['exact', 'gte', 'lte'],

        'founded_year': ['exact', 'gte', 'lte'],

        'created_at': ['gte', 'lte'],
    }


# ======================================
# SCHOOL IMAGE VIEWSET
# ======================================
class SchoolImageViewSet(viewsets.ModelViewSet):

    queryset = SchoolImage.objects.all()

    serializer_class = SchoolImageSerializer

    permission_classes = [IsAdminUser]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {
        'school': ['exact'],
        'uploaded_at': ['gte', 'lte'],
    }


# ======================================
# SECTION VIEWSET
# ======================================
class SectionViewSet(viewsets.ModelViewSet):

    queryset = Section.objects.all()

    serializer_class = SectionSerializer

    permission_classes = [IsAdminUser]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {
        'name': ['iexact', 'icontains'],
    }


# ======================================
# SCHOOL SECTION VIEWSET
# ======================================
class SchoolSectionViewSet(viewsets.ModelViewSet):

    queryset = SchoolSection.objects.all()

    serializer_class = SchoolSectionSerializer

    permission_classes = [IsAdminUser]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {
        'school': ['exact'],
        'section': ['exact'],
    }


# ======================================
# FAVORITE VIEWSET
# ======================================
class FavoriteViewSet(viewsets.ModelViewSet):

    queryset = Favorite.objects.all()

    serializer_class = FavoriteSerializer

    permission_classes = [IsAdminUser]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {
        'user': ['exact'],
        'school': ['exact'],
        'created_at': ['gte', 'lte'],
    }


# ======================================
# REVIEW VIEWSET
# ======================================
class ReviewViewSet(viewsets.ModelViewSet):

    queryset = Review.objects.all()

    serializer_class = ReviewSerializer

    permission_classes = [IsAdminUser]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {
        'school': ['exact'],
        'rating': ['exact', 'gte', 'lte'],
        'created_at': ['gte', 'lte'],
    }


# ======================================
# NOTIFICATION VIEWSET
# ======================================
class NotificationViewSet(viewsets.ModelViewSet):

    queryset = Notification.objects.all()

    serializer_class = NotificationSerializer

    permission_classes = [IsAdminUser]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {
        'user': ['exact'],
        'is_read': ['exact'],
        'created_at': ['gte', 'lte'],
    }


# ======================================
# CONTACT MESSAGE VIEWSET
# ======================================
class ContactMessageViewSet(viewsets.ModelViewSet):

    queryset = ContactMessage.objects.all()

    serializer_class = ContactMessageSerializer

    permission_classes = [IsAdminUser]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {
        'school': ['exact'],
        'email': ['iexact', 'icontains'],
        'created_at': ['gte', 'lte'],
    }