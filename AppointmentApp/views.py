from django.http import Http404
from django.shortcuts import render
from django.views.generic import CreateView, DetailView, ListView

from AccountApp.models import Patient

from .models import Appointment


# ---------- Vues fonctions ----------

def RdvParStatut(request, status):
    statuts = {
        'en-attente': Appointment.Status.PENDING,
        'confirme': Appointment.Status.CONFIRMED,
        'annule': Appointment.Status.CANCELLED,
    }
    statut = statuts[status]
    appointments = Appointment.objects.filter(status=statut)
    context = {
        'appointments': appointments,
        'statut': statut.label,
    }
    return render(request, 'appointment/rdv_par_statut.html', context)


def DetailRdv(request, patient_id, rdv_id):
    try:
        rdv = Appointment.objects.get(pk=rdv_id, patient=patient_id)
    except Appointment.DoesNotExist:
        raise Http404("Ce rendez-vous n'existe pas pour ce patient")
    return render(request, 'appointment/rdv_detail.html', {'rdv': rdv})


# ---------- Vues génériques ----------

class ListRdv(ListView):
    model = Appointment
    template_name = 'appointment/list_rdv.html'
    context_object_name = 'appointments'


class DetailRdvGenerique(DetailView):
    model = Appointment
    template_name = 'appointment/rdv_detail.html'
    context_object_name = 'rdv'


class PrendreRdv(CreateView):
    model = Appointment
    template_name = 'appointment/rdv_form.html'
    fields = ['doctor', 'appointment_date', 'reason']

    def form_valid(self, form):
        try:
            patient = Patient.objects.get(pk=self.kwargs['patient_id'])
        except Patient.DoesNotExist:
            raise Http404("Ce patient n'existe pas")
        form.instance.patient = patient
        return super().form_valid(form)
