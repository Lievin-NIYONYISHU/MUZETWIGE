from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    MyTokenObtainPairView,
    UserViewSet,
    ProvinceViewSet,
    CommuneViewSet,
    SchoolTypeViewSet,
    SchoolViewSet,
    SchoolImageViewSet,
    SectionViewSet,
    SchoolSectionViewSet,
    FavoriteViewSet,
    ReviewViewSet,
    NotificationViewSet,
    ContactMessageViewSet,
)

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'provinces', ProvinceViewSet)
router.register(r'communes', CommuneViewSet)
router.register(r'school-types', SchoolTypeViewSet)
router.register(r'schools', SchoolViewSet)
router.register(r'school-images', SchoolImageViewSet)
router.register(r'sections', SectionViewSet)
router.register(r'school-sections', SchoolSectionViewSet)
router.register(r'favorites', FavoriteViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'notifications', NotificationViewSet)
router.register(r'contact-messages', ContactMessageViewSet)

urlpatterns = [

    # LOGIN JWT personnalisé
    path('api/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),

    # Refresh token
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # API routes (ViewSets)
    path('api/', include(router.urls)),
     path('', views.home, name='home'),
]
