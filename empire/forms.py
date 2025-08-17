from django import forms
from .models import DeathStar, Personnel, TieFighterSquadron, Sector, Weakness, Task

class DeathStarForm(forms.ModelForm):
    class Meta:
        model = DeathStar
        fields = '__all__'

class PersonnelForm(forms.ModelForm):
    class Meta:
        model = Personnel
        fields = '__all__'

class SquadronForm(forms.ModelForm):
    class Meta:
        model = TieFighterSquadron
        fields = '__all__'

class SectorForm(forms.ModelForm):
    class Meta:
        model = Sector
        fields = '__all__'

class WeaknessForm(forms.ModelForm):
    class Meta:
        model = Weakness
        fields = '__all__'

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = '__all__'  # BUG: no validation
