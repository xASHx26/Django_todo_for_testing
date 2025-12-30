from django.shortcuts import render, get_object_or_404, redirect
from todo.models import Todo
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
# Create your views here.
def home(request):
    todos = Todo.objects.all()
    context = {
        'todos': todos
    }
    return render(request, 'home.html', context)

@api_view(['GET'])
def getall(request):
    todos = Todo.objects.all().values()
    return JsonResponse(list(todos), safe=False)

@api_view(['GET'])
def get_status(request):
    status_todos = Todo.objects.all().filter(status=False).values()
    return JsonResponse(list(status_todos), safe=False)

@api_view(['GET'])
def completed_task(request):
    staus=Todo.objects.all().filter(status=True).values()
    return JsonResponse(list(staus), safe=False)

@api_view(['GET', 'POST'])
def done(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.status = True
    todo.save()
    return redirect('home')
@api_view(['GET', 'POST'])
def undone(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.status = False
    todo.save()
    return redirect('home')
@api_view(['DELETE', 'GET', 'POST'])
def delete(request ,pk):
    todo=get_object_or_404(Todo ,pk=pk)
    todo.delete()
    return redirect('home')
@api_view(['POST'])
def add(request):
    task = request.POST.get('task')
    description = request.POST.get('description', '')
    due_date = request.POST.get('due_date', None)
    
    if not task:
        return Response({'error': 'Task is not found'}, status=status.HTTP_400_BAD_REQUEST)
    
    todo = Todo.objects.create(task=task, description=description, due_date=due_date, status=False)
    return redirect('home')
@api_view(['GET', 'POST'])
def edit(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    
    if request.method == 'POST':
        task = request.POST.get('task', todo.task)
        description = request.POST.get('description', todo.description)
        due_date = request.POST.get('due_date', todo.due_date)
        
        todo.task = task
        todo.description = description
        todo.due_date = due_date
        todo.save()
        return redirect('home')
    
    context = {'todo': todo}
    return render(request, 'edit.html', context)


    