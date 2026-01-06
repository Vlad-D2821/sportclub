from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Athlete
from .forms import AthleteForm

@login_required
def athletes_list(request):
    athletes = request.user.athletes.all()
    return render(request, 'athletes/athletes_list.html', {'athletes': athletes})

@login_required
def add_athlete(request):
    if request.method == 'POST':
        form = AthleteForm(request.POST)
        if form.is_valid():
            athlete = form.save(commit=False)
            athlete.user = request.user
            athlete.save()
            return redirect('athletes_list')
    else:
        form = AthleteForm()
    return render(request, 'athletes/add_athlete.html', {'form': form})



