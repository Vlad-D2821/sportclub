from django.shortcuts import render, redirect
from .forms import CompetitionForm
from .models import Competition
from django.contrib.auth.decorators import login_required

@login_required
def competition_list(request):
    competitions = Competition.objects.filter(created_by=request.user)
    return render(request, 'competitions/competition_list.html', {'competitions': competitions})

@login_required
def add_competition(request):
    if request.method == 'POST':
        form = CompetitionForm(request.POST)
        if form.is_valid():
            competition = form.save(commit=False)
            competition.created_by = request.user
            competition.save()
            return redirect('competition_list')
    else:
        form = CompetitionForm()
    return render(request, 'competitions/add_competition.html', {'form': form})
