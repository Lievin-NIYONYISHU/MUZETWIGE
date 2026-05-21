from django.db import models
from django.contrib.auth.models import User


# Province
class Province(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# Commune
class Commune(models.Model):
    province = models.ForeignKey(
        Province,
        on_delete=models.CASCADE,
        related_name='communes'
    )

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# Type d'école
class SchoolType(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# École
class School(models.Model):

    school_type = models.ForeignKey(
        SchoolType,
        on_delete=models.CASCADE
    )

    province = models.ForeignKey(
        Province,
        on_delete=models.CASCADE
    )

    commune = models.ForeignKey(
        Commune,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=255)

    description = models.TextField()

    address = models.CharField(max_length=255)

    phone = models.CharField(max_length=30)

    email = models.EmailField()

    website = models.URLField(blank=True, null=True)

    logo = models.ImageField(
        upload_to='schools/logos/',
        blank=True,
        null=True
    )

    latitude = models.FloatField()

    longitude = models.FloatField()

    school_fees = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    is_internat = models.BooleanField(default=False)

    founded_year = models.IntegerField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# Images des écoles
class SchoolImage(models.Model):

    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='schools/images/'
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.school.name


# Sections / Filières
class Section(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# Relation école-section
class SchoolSection(models.Model):

    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE
    )

    section = models.ForeignKey(
        Section,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.school.name} - {self.section.name}"


# Favoris
class Favorite(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'school')

    def __str__(self):
        return f"{self.user.username} - {self.school.name}"


# Avis / Reviews
class Review(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    rating = models.IntegerField()

    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.school.name


# Notifications
class Notification(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=255)

    message = models.TextField()

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# Messages de contact
class ContactMessage(models.Model):

    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)

    email = models.EmailField()

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name