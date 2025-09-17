from django.shortcuts import render

# Create your views here.
def facture(request):
    return render(request, 'facture/facture.html')


def facture_list(request):
    return render(request, 'facture/facture_list.html')