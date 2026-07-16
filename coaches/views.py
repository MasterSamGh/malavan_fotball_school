from django.shortcuts import render,redirect,get_object_or_404
from accounts.models import *


# Create your views here.
def coach_list(request):
    coaches = CoachProfile.objects.select_related('user')
    return render(request, 'coaches/coach_list.html', {
        'coaches': coaches
    })


def coach_detail(request, slug):
    coach = get_object_or_404(
        CoachProfile.objects.select_related('user'),
        slug=slug
    )
    return render(request, 'coaches/coach_detail.html', {'coach': coach})



