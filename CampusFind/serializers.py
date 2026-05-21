# CampusFind/serializers.py

from rest_framework import serializers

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


# =========================
# Province Serializer
# =========================
class ProvinceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Province
        fields = '__all__'


# =========================
# Commune Serializer
# =========================
class CommuneSerializer(serializers.ModelSerializer):

    province = ProvinceSerializer(read_only=True)

    class Meta:
        model = Commune
        fields = '__all__'


# =========================
# School Type Serializer
# =========================
class SchoolTypeSerializer(serializers.ModelSerializer):

    class Meta:
        model = SchoolType
        fields = '__all__'


# =========================
# School Image Serializer
# =========================
class SchoolImageSerializer(serializers.ModelSerializer):

    class Meta:
        model = SchoolImage
        fields = '__all__'


# =========================
# Section Serializer
# =========================
class SectionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Section
        fields = '__all__'


# =========================
# School Section Serializer
# =========================
class SchoolSectionSerializer(serializers.ModelSerializer):

    school = serializers.StringRelatedField()
    section = serializers.StringRelatedField()

    class Meta:
        model = SchoolSection
        fields = '__all__'


# =========================
# Review Serializer
# =========================
class ReviewSerializer(serializers.ModelSerializer):

    user = serializers.StringRelatedField()

    class Meta:
        model = Review
        fields = '__all__'


# =========================
# Favorite Serializer
# =========================
class FavoriteSerializer(serializers.ModelSerializer):

    user = serializers.StringRelatedField()
    school = serializers.StringRelatedField()

    class Meta:
        model = Favorite
        fields = '__all__'


# =========================
# Notification Serializer
# =========================
class NotificationSerializer(serializers.ModelSerializer):

    user = serializers.StringRelatedField()

    class Meta:
        model = Notification
        fields = '__all__'


# =========================
# Contact Message Serializer
# =========================
class ContactMessageSerializer(serializers.ModelSerializer):

    school = serializers.StringRelatedField()

    class Meta:
        model = ContactMessage
        fields = '__all__'


# =========================
# School Serializer
# =========================
class SchoolSerializer(serializers.ModelSerializer):

    province = ProvinceSerializer(read_only=True)

    commune = CommuneSerializer(read_only=True)

    school_type = SchoolTypeSerializer(read_only=True)

    images = SchoolImageSerializer(
        many=True,
        read_only=True
    )

    reviews = ReviewSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = School
        fields = '__all__'