from django.shortcuts import render

# Create your views here.

def caisse(request):
    return render(request, 'caisse/index.html')


def session(request):
    return render(request, 'caisse/session.html')




def caisse_form(request):
    return render(request, 'caisse/caisse_form.html')

