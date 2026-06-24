from django.shortcuts import render, redirect
from .models import Task


def index(request):
    if request.method == 'POST':
        text = request.POST.get('task', '').strip()
        if text:
            Task.objects.create(text=text)
        return redirect('index')

    return render(request, 'index.html', {'tasks': Task.objects.order_by('-id')})
