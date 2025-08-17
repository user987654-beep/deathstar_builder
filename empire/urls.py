from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    DeathStarViewSet, PersonnelViewSet, TieFighterSquadronViewSet, SectorViewSet, WeaknessViewSet, TaskViewSet,
    home, deathstar_list, deathstar_create, personnel_list, personnel_create,
    squadron_list, squadron_create, sector_list, sector_create,
    weakness_list, weakness_create, task_list, task_create
)

router = DefaultRouter()
router.register(r'api/deathstars', DeathStarViewSet, basename='deathstar')
router.register(r'api/personnel', PersonnelViewSet, basename='personnel')
router.register(r'api/squadrons', TieFighterSquadronViewSet, basename='tiefightersquadron')
router.register(r'api/sectors', SectorViewSet, basename='sector')
router.register(r'api/weaknesses', WeaknessViewSet, basename='weakness')
router.register(r'api/tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('', home, name='home'),
    path('', include(router.urls)),

    path('deathstars/', deathstar_list, name='deathstar_list'),
    path('deathstars/new/', deathstar_create, name='deathstar_create'),

    path('personnel/', personnel_list, name='personnel_list'),
    path('personnel/new/', personnel_create, name='personnel_create'),

    path('squadrons/', squadron_list, name='squadron_list'),
    path('squadrons/new/', squadron_create, name='squadron_create'),

    path('sectors/', sector_list, name='sector_list'),
    path('sectors/new/', sector_create, name='sector_create'),

    path('weaknesses/', weakness_list, name='weakness_list'),
    path('weaknesses/new/', weakness_create, name='weakness_create'),

    path('tasks/', task_list, name='task_list'),
    path('tasks/new/', task_create, name='task_create'),
]
