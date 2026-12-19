from django.http import Http404, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import DeleteView, ListView, UpdateView

from AppointmentApp.models import Appointment

from .models import Doctor, Patient


# ---------- Vues fonctions ----------

def bonjour(request, classe):
    return HttpResponse("Bonjour %s" % classe)


def DetailMedecin(request, doctor_id):
    try:
        doctor = Doctor.objects.get(pk=doctor_id)
    except Doctor.DoesNotExist:
        raise Http404("Ce médecin n'existe pas")
    appointments = Appointment.objects.filter(doctor=doctor)
    context = {
        'doctor': doctor,
        'appointments': appointments,
    }
    return render(request, 'account/detail_medecin.html', context)


def MesRdv(request, patient_id):
    try:
        patient = Patient.objects.get(pk=patient_id)
    except Patient.DoesNotExist:
        raise Http404("Ce patient n'existe pas")
    appointments = Appointment.objects.filter(patient=patient)
    context = {
        'patient': patient,
        'appointments': appointments,
    }
    return render(request, 'account/mes_rdv.html', context)


def AnnulerRdv(request, pk):
    try:
        rdv = Appointment.objects.get(pk=pk)
    except Appointment.DoesNotExist:
        raise Http404("Ce rendez-vous n'existe pas")
    if request.method == 'POST':
        rdv.status = Appointment.Status.CANCELLED
        rdv.save()
    return redirect('mes_rdv', rdv.patient.id)


# ---------- Vues génériques ----------

class ListMedecin(ListView):
    queryset = Doctor.objects.all().order_by('username')
    template_name = 'account/list_medecin.html'
    context_object_name = 'doctors'


class ListPatient(ListView):
    model = Patient
    template_name = 'account/list_patient.html'
    context_object_name = 'patients'


class UpdateRdv(UpdateView):
    # Modification possible tant que le rendez-vous est « En attente »
    queryset = Appointment.objects.filter(status=Appointment.Status.PENDING)
    template_name = 'account/rdv_update.html'
    context_object_name = 'rdv'
    fields = ['appointment_date', 'reason']


class DeleteRdv(DeleteView):
    model = Appointment
    template_name = 'account/rdv_confirm_delete.html'
    context_object_name = 'rdv'
    success_url = reverse_lazy('list_patient')
