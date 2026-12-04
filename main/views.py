from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    
    task.is_done = not task.is_done
    task.save()
    return redirect('/')
def hello(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = TaskForm()   
    all_tasks = Task.objects.all()
    return render(request, 'index.html', {'tasks': all_tasks, "form": form})
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    
