from django.contrib import admin

# Register your models here.
# schools/admin.py

from django.contrib import admin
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
# Province Admin
# =========================
@admin.register(Province)
class ProvinceAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


# =========================
# Commune Admin
# =========================
@admin.register(Commune)
class CommuneAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'province')
    list_filter = ('province',)
    search_fields = ('name',)


# =========================
# School Type Admin
# =========================
@admin.register(SchoolType)
class SchoolTypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


# =========================
# School Image Inline
# =========================
class SchoolImageInline(admin.TabularInline):
    model = SchoolImage
    extra = 1


# =========================
# School Admin
# =========================
@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'school_type',
        'province',
        'commune',
        'phone',
        'email',
        'school_fees',
        'is_internat',
        'created_at'
    )

    list_filter = (
        'school_type',
        'province',
        'commune',
        'is_internat'
    )

    search_fields = (
        'name',
        'address',
        'phone',
        'email'
    )

    readonly_fields = (
        'created_at',
        'updated_at'
    )

    inlines = [SchoolImageInline]


# =========================
# School Image Admin
# =========================
@admin.register(SchoolImage)
class SchoolImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'school', 'uploaded_at')
    list_filter = ('school',)


# =========================
# Section Admin
# =========================
@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


# =========================
# School Section Admin
# =========================
@admin.register(SchoolSection)
class SchoolSectionAdmin(admin.ModelAdmin):
    list_display = ('id', 'school', 'section')
    list_filter = ('section',)
    search_fields = ('school__name',)


# =========================
# Favorite Admin
# =========================
@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'school', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'school__name')


# =========================
# Review Admin
# =========================
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'school',
        'rating',
        'created_at'
    )

    list_filter = (
        'rating',
        'created_at'
    )

    search_fields = (
        'user__username',
        'school__name',
        'comment'
    )


# =========================
# Notification Admin
# =========================
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'title',
        'is_read',
        'created_at'
    )

    list_filter = (
        'is_read',
        'created_at'
    )

    search_fields = (
        'title',
        'message'
    )


# =========================
# Contact Message Admin
# =========================
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'school',
        'name',
        'email',
        'created_at'
    )

    list_filter = ('created_at',)

    search_fields = (
        'name',
        'email',
        'message'
    )
