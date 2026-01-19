from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Task
# Create your views here.

def addtasks(request):
    if request.method == 'POST':
        task = request.POST['task']
        Task.objects.create(task=task)
        return redirect('home')

def markasdone(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = True
    task.save()
    return redirect('home')

def markasundone(request, pk):
    task = get_object_or_404(Task,pk=pk)
    task.is_completed=False
    task.save()
    return redirect('home')

def deletetask(request,pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('home')

def edittask(request,pk):
    get_task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        new_task = request.POST['task']
        get_task.task = new_task
        get_task.save()
        return redirect('home')
    else:
        context ={
            'get_task':get_task
        }
    return render(request,'edit-task.html',context)