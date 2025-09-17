from django.shortcuts import render


def accueil(request):
    return render(request, 'dossier/index.html')

# Create your views here.
def expedition(request):
    return render(request, 'dossier/expedition.html')


def intention(request):
    return render(request, 'dossier/intention.html')


def transport(request):
    return render(request, 'dossier/transport.html')


def transit(request):
    return render(request, 'dossier/transit.html')

def cloture(request):
    return render(request, 'dossier/cloture.html')


def form_expedition(request):
    return render(request, 'dossier/form_expedition.html')



def form_intention(request):
    return render(request, 'dossier/form_intention.html')



def form_transport(request):
    return render(request, 'dossier/form_transport.html')


def form_transit(request):
    return render(request, 'dossier/form_transit.html')




def form_cloture(request):
    return render(request, 'dossier/form_cloture.html')


def lire(request):
    return render(request, 'dossier/lire_dossier.html')