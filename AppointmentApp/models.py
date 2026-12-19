from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.urls import reverse
from django.utils import timezone


class Appointment(models.Model):

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'

    reason = models.TextField()
    prescription = models.FileField(
        blank=True,
        upload_to='prescriptions/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])]
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE
    )
    patient = models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unicite_appointment_doctor_date',
                violation_error_message="Un rendez-vous existe déjà pour ce médecin à cette date."
            )
        ]
        ordering = ['appointment_date']

    def clean(self):
        super().clean()

        # La règle s'applique à la création ou lorsque la date est modifiée :
        # un rendez-vous passé reste modifiable (ex. ajout de l'ordonnance).
        date_modifiee = self._state.adding or not Appointment.objects.filter(
            pk=self.pk,
            appointment_date=self.appointment_date
        ).exists()

        if date_modifiee and self.appointment_date:
            if self.appointment_date <= timezone.now():
                raise ValidationError(
                    "La date du rendez-vous doit être postérieure à la date et l'heure actuelles."
                )

    def __str__(self):
        date = timezone.localtime(self.appointment_date).strftime('%d/%m/%Y %H:%M')
        return f"{self.patient.username} avec Dr. {self.doctor.username} le {date}"

    def get_absolute_url(self):
        return reverse('rdv_detail', args=[str(self.id)])
