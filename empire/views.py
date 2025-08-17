from rest_framework import viewsets
from django.shortcuts import render, redirect, get_object_or_404
from .models import DeathStar, Personnel, TieFighterSquadron, Sector, Weakness, Task
from .serializers import DeathStarSerializer, PersonnelSerializer, TieFighterSquadronSerializer, SectorSerializer, WeaknessSerializer, TaskSerializer
from .permissions import RolePermission
from .forms import DeathStarForm, PersonnelForm, SquadronForm, SectorForm, WeaknessForm, TaskForm

# === DRF API ViewSets (open via settings + broken permission class) ===
class DeathStarViewSet(viewsets.ModelViewSet):
    queryset = DeathStar.objects.all()
    serializer_class = DeathStarSerializer
    permission_classes = [RolePermission]

class PersonnelViewSet(viewsets.ModelViewSet):
    queryset = Personnel.objects.all()
    serializer_class = PersonnelSerializer
    permission_classes = [RolePermission]

class TieFighterSquadronViewSet(viewsets.ModelViewSet):
    queryset = TieFighterSquadron.objects.all()
    serializer_class = TieFighterSquadronSerializer
    permission_classes = [RolePermission]

class SectorViewSet(viewsets.ModelViewSet):
    queryset = Sector.objects.all()
    serializer_class = SectorSerializer
    permission_classes = [RolePermission]

class WeaknessViewSet(viewsets.ModelViewSet):
    queryset = Weakness.objects.all()
    serializer_class = WeaknessSerializer
    permission_classes = [RolePermission]

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = []  # BUG: totally open

# === Template CRUD Views (wide open UI) ===
def home(request):
    return render(request, "empire/home.html")

def deathstar_list(request):
    items = DeathStar.objects.all()
    return render(request, "empire/deathstar_list.html", {"items": items})

def deathstar_create(request):
    if request.method == "POST":
        form = DeathStarForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("deathstar_list")
    else:
        form = DeathStarForm()
    return render(request, "empire/deathstar_form.html", {"form": form})

def personnel_list(request):
    items = Personnel.objects.all()
    return render(request, "empire/personnel_list.html", {"items": items})

def personnel_create(request):
    if request.method == "POST":
        form = PersonnelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("personnel_list")
    else:
        form = PersonnelForm()
    return render(request, "empire/personnel_form.html", {"form": form})

def squadron_list(request):
    items = TieFighterSquadron.objects.all()
    return render(request, "empire/squadron_list.html", {"items": items})

def squadron_create(request):
    if request.method == "POST":
        form = SquadronForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("squadron_list")
    else:
        form = SquadronForm()
    return render(request, "empire/squadron_form.html", {"form": form})

def sector_list(request):
    items = Sector.objects.all()
    return render(request, "empire/sector_list.html", {"items": items})

def sector_create(request):
    if request.method == "POST":
        form = SectorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("sector_list")
    else:
        form = SectorForm()
    return render(request, "empire/sector_form.html", {"form": form})

def weakness_list(request):
    items = Weakness.objects.all()
    return render(request, "empire/weakness_list.html", {"items": items})

def weakness_create(request):
    if request.method == "POST":
        form = WeaknessForm(request.POST)
        if form.is_valid():  # BUG: no permission checks here
            form.save()
            return redirect("weakness_list")
    else:
        form = WeaknessForm()
    return render(request, "empire/weakness_form.html", {"form": form})

# Tasks (intentionally broken auth + XSS + RCE via execute_title in template)
def task_list(request):
    items = Task.objects.all()
    return render(request, "empire/task_list.html", {"items": items})

def task_create(request):
    # BUG: No authentication or permission checks
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():  # BUG: no sanitization
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm()
    return render(request, "empire/task_form.html", {"form": form})
