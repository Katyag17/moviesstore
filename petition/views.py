from django.shortcuts import render, redirect, get_object_or_404
from .models import Petition
from django.contrib.auth.decorators import login_required
from .forms import PetitionForm

def petitions_list(request):
    petitions = Petition.objects.all().order_by("-count")
    return render(request, "petition/petitions_list.html", {"petitions": petitions})

@login_required
def create_petition(request):
    if request.method == 'POST':
        form = PetitionForm(request.POST)
        if form.is_valid():
            petition = form.save(commit=False)
            petition.count = 0
            petition.creator = request.user
            petition.save()
            return redirect('petition:petitions_list')
    else:
        form = PetitionForm()
    return render(request, "petition/create_petitions.html", {"form": form})
@login_required
def vote_petition(request, petition_id):
    petition = get_object_or_404(Petition, id=petition_id)
    if request.user not in petition.voters.all():
        petition.count += 1
        petition.voters.add(request.user)
        petition.save()
    return redirect('petition:petitions_list')


# Create your views here.
