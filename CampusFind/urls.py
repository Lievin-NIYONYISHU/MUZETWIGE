from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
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
    ContactMessageViewSet
)

router = DefaultRouter()

router.register('provinces', ProvinceViewSet, basename='province')
router.register('communes', CommuneViewSet, basename='commune')
router.register('school-types', SchoolTypeViewSet, basename='schooltype')
router.register('schools', SchoolViewSet, basename='school')
router.register('school-images', SchoolImageViewSet, basename='schoolimage')
router.register('sections', SectionViewSet, basename='section')
router.register('school-sections', SchoolSectionViewSet, basename='schoolsection')
router.register('favorites', FavoriteViewSet, basename='favorite')
router.register('reviews', ReviewViewSet, basename='review')
router.register('notifications', NotificationViewSet, basename='notification')
router.register('contact-messages', ContactMessageViewSet, basename='contactmessage')

urlpatterns = [
    path('', include(router.urls)),
]
