from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Job, Application
from .forms import JobForm

def job_list(request):
    query = request.GET.get('q', '')
    jobs = Job.objects.all().order_by('-created_at')
    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query) |
            Q(location__icontains=query)
        )
    applied_ids = []
    if request.user.is_authenticated:
        applied_ids = list(
            Application.objects.filter(applicant=request.user).values_list('job_id', flat=True)
        )
    return render(request, 'jobs/job_list.html', {
        'jobs': jobs,
        'applied_ids': applied_ids,
        'query': query,
    })


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def apply_job(request, job_id):
    if request.method == 'POST':
        job = get_object_or_404(Job, id=job_id)
        Application.objects.get_or_create(job=job, applicant=request.user)
        messages.success(request, 'Applied successfully!')
    return redirect('job_list')


@login_required
def post_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = request.user
            job.save()
            messages.success(request, 'Job posted successfully!')
            return redirect('job_list')
    else:
        form = JobForm()
    return render(request, 'jobs/post_job.html', {'form': form})


@login_required
def my_applications(request):
    applications = Application.objects.filter(applicant=request.user).select_related('job').order_by('-applied_at')
    return render(request, 'jobs/my_applications.html', {'applications': applications})