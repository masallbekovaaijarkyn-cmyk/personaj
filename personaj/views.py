from django.shortcuts import render
from .models import Personaj
def personaj_list(request):
    characters = Personaj.objects.all()
    return render(request, 'personaj_list.html',
                  {'characters': characters})

# Create your views here.
