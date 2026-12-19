from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models
from django.utils import timezone


# Format à 8 chiffres (téléphone et CIN)
digits_8_validator = RegexValidator(
    regex=r'^\d{8}$',
    message="Ce champ doit contenir exactement 8 chiffres."
)


def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError(
            "La date de naissance doit être antérieure à aujourd'hui."
        )


class User(AbstractUser):
    pass


class Specialty(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)]
    )
    phone = models.CharField(
        max_length=8,
        validators=[digits_8_validator]
    )
    specialties = models.ManyToManyField(Specialty)


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[digits_8_validator]
    )
    phone = models.CharField(
        max_length=8,
        validators=[digits_8_validator]
    )
    birth_date = models.DateField(
        validators=[validate_past_date]
    )
