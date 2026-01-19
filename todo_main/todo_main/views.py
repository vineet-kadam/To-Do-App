from django.shortcuts import render
from todo.models import Task
def home(request):
    task = Task.objects.filter(is_completed=False)
    completed_tasks = Task.objects.filter(is_completed = True)
    context = {
        'tasks':task,
        'completed_tasks': completed_tasks
    }
    return render(request, 'home-todo.html', context)
