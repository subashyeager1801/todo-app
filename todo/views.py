from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Todo

def index(request):
    return render(request, 'index.html')

# View all todos
@csrf_exempt
def get_todos(request):
    todos = Todo.objects.all().values()
    return JsonResponse(list(todos), safe=False)

# Add a todo
@csrf_exempt
def add_todo(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        todo = Todo.objects.create(title=data['title'])
        return JsonResponse({'id': todo.id, 'title': todo.title, 'completed': todo.completed})

# Update a todo
@csrf_exempt
def update_todo(request, id):
    if request.method == 'PUT':
        todo = get_object_or_404(Todo, id=id)
        data = json.loads(request.body)
        todo.title = data.get('title', todo.title)
        todo.completed = data.get('completed', todo.completed)
        todo.save()
        return JsonResponse({'id': todo.id, 'title': todo.title, 'completed': todo.completed})

# Delete a todo
@csrf_exempt
def delete_todo(request, id):
    if request.method == 'DELETE':
        todo = get_object_or_404(Todo, id=id)
        todo.delete()
        return JsonResponse({'message': 'Todo deleted!'})