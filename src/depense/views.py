from django.shortcuts import render

# Create your views here.
def depense(request):
    return render(request, 'depense/depense.html')


def form_depense(request):
    return render(request, 'depense/form_depense.html')




def depense_detail(request):
    return render(request, 'depense/depense_detail.html')