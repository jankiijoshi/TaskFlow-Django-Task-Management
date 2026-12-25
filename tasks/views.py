from django.db import models
from django.shortcuts import redirect, render

# Create your views here.
from django.http import HttpResponse #imports the response class.

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Task
from .serializers import TaskSerializer
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout


def home(request):
    return HttpResponse("Welcome to TaskFlow")

def about(request):
    return HttpResponse("About TaskFlow")


@api_view(['GET'])
def task_list(request):
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)

# GET API by ID
@api_view(['GET'])
def task_detail(request, pk):
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return Response({"error": "Task not found"}, status=404)

    serializer = TaskSerializer(task)
    return Response(serializer.data)

@api_view(['POST'])
def task_create(request):

    # Pass the data received from the client to the serializer
    serializer = TaskSerializer(data=request.data)

    # Validate the incoming data before saving it
    if serializer.is_valid():

        # Save the validated data as a new Task in the database
        serializer.save()

        # Return the newly created task with HTTP 201 Created status
        return Response(serializer.data, status=201)

    # Return validation errors with HTTP 400 Bad Request status
    return Response(serializer.errors, status=400)

@api_view(['PUT'])
def task_update(request, pk):

    # Get the task using its primary key
    try:
        task = Task.objects.get(pk=pk)

    except Task.DoesNotExist:
        return Response({"error": "Task not found"}, status=404)

    # Pass the existing task and incoming data to the serializer
    serializer = TaskSerializer(task, data=request.data)

    # Validate the incoming data
    if serializer.is_valid():

        # Update the existing task in the database
        serializer.save()

        # Return the updated task
        return Response(serializer.data, status=200)

    # Return validation errors
    return Response(serializer.errors, status=400)


@api_view(['DELETE'])
def task_delete(request, pk):

    # Find the task using its primary key
    try:
        task = Task.objects.get(pk=pk)

    except Task.DoesNotExist:
        return Response({"error": "Task not found"}, status=404)

    # Delete the task from the database
    task.delete()

    # Return a success message
    return Response(
        {"message": "Task deleted successfully"},
        status=200
    )
    
def task_list_html(request):
    # Fetch all tasks from the database
    tasks = Task.objects.all()

    # Send the tasks to the HTML template
    return render(request, 'task_list.html', {'tasks': tasks})

def task_create_html(request):

    if request.method == "POST":

        # Get data submitted through the HTML form
        title = request.POST.get('title')
        description = request.POST.get('description')
        status = request.POST.get('status')

        # Create a new task in the database
        Task.objects.create(
            title=title,
            description=description,
            status=status
        )

        # Redirect to the task list page
        return redirect('task_list_html')

    # Display the empty form for GET requests
    return render(request, 'task_create.html')

def task_update_html(request, id):
    task = Task.objects.get(id=id)

    if request.method == "POST":
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.status = request.POST.get('status')

        task.save()

        return redirect('task_list_html')

    return render(request,'task_update.html',{'task': task})

def task_filter_html(request, status):
    tasks = Task.objects.filter(status=status)

    return render(request, 'task_list.html', {
        'tasks': tasks,
        'total_tasks': tasks.count(),
        'pending_tasks': Task.objects.filter(status='PENDING').count(),
        'completed_tasks': Task.objects.filter(status='COMPLETED').count(),
    })