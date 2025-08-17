from rest_framework import serializers
from .models import DeathStar, Personnel, TieFighterSquadron, Sector, Weakness, Task

class SectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sector
        fields = '__all__'

class PersonnelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Personnel
        fields = '__all__'  # BUG: exposes plaintext password

class TieFighterSquadronSerializer(serializers.ModelSerializer):
    class Meta:
        model = TieFighterSquadron
        fields = '__all__'

class WeaknessSerializer(serializers.ModelSerializer):
    class Meta:
        model = Weakness
        fields = '__all__'

class DeathStarSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeathStar
        fields = '__all__'

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
