# Это тестовая ветка для Pull Request
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import TaskSerializer
def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    
    task.is_done = not task.is_done
    task.save()
    return redirect('/')
def hello(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            if request.user.is_authenticated:
                task.user=request.user
            task.save()
            return redirect('/')
    else:
        form = TaskForm()   
    if request.user.is_authenticated:
        all_tasks = Task.objects.filter(user=request.user)
    else:
        all_tasks = Task.objects.all()
    return render(request, 'index.html', {'tasks': all_tasks, "form": form})
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    


@api_view(['GET', 'POST'])
def api_tasks(request):
    if request.method == 'GET':
        tasks = Task.objects.all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        # Передаем входящие данные из запроса в сериализатор
        serializer = TaskSerializer(data=request.data)
        
        # Проверяем, валидны ли данные (как form.is_valid() в обычном Django)
        if serializer.is_valid():
            serializer.save() # Сохраняем в базу данных
            return Response(serializer.data, status=201) # 201 - статус "Создано"
        
        # Если данные невалидны (например, пустое название), возвращаем ошибку
        return Response(serializer.errors, status=400) # 400 - статус "Ошибка запроса"