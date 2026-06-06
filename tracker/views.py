from django.shortcuts import render, redirect
from .models import Assignment
from .forms import AssignmentForm, SubmissionForm


def home(request):
    return render(request, 'home.html')


def assignments(request):
    data = Assignment.objects.all()

    return render(
        request,
        'assignments.html',
        {'assignments': data}
    )


def add_assignment(request):

    if request.method == 'POST':
        form = AssignmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('assignments')

    else:
        form = AssignmentForm()

    return render(
        request,
        'add_assignment.html',
        {'form': form}
    )


def submit_assignment(request, id):

    assignment = Assignment.objects.get(id=id)

    if request.method == 'POST':
        form = SubmissionForm(request.POST)

        if form.is_valid():
            obj = form.save(commit=False)
            obj.assignment = assignment
            obj.save()

            return redirect('assignments')

    else:
        form = SubmissionForm()

    return render(
        request,
        'submit_assignment.html',
        {
            'form': form,
            'assignment': assignment
        }
    )