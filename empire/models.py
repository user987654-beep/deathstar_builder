from django.db import models

class Sector(models.Model):
    name = models.CharField(max_length=100)
    importance_level = models.IntegerField(default=1)
    controlled_by = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Sector {self.name}"

class Personnel(models.Model):
    name = models.CharField(max_length=100)
    rank = models.CharField(max_length=50)  # BUG: no choices/validation
    force_sensitive = models.BooleanField(default=False)
    password = models.CharField(max_length=100)  # BUG: plaintext password

    def __str__(self):
        return f"{self.rank} {self.name}"

class TieFighterSquadron(models.Model):
    designation = models.CharField(max_length=50)
    num_fighters = models.IntegerField(default=12)
    commander = models.ForeignKey(Personnel, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"Squadron {self.designation}"

class Weakness(models.Model):
    description = models.TextField()
    exploited_in = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Weakness: {self.description[:20]}"

class DeathStar(models.Model):
    name = models.CharField(max_length=100, default="Death Star I")
    completion_percent = models.FloatField(default=0.0)  # BUG: can be negative or >100
    turbolaser_batteries = models.IntegerField(default=100)  # BUG: no min validation
    sector = models.ForeignKey(Sector, on_delete=models.SET_NULL, null=True)
    personnel = models.ManyToManyField(Personnel, blank=True)
    squadrons = models.ManyToManyField(TieFighterSquadron, blank=True)
    weaknesses = models.ManyToManyField(Weakness, blank=True)

    def __str__(self):
        return f"{self.name} ({self.completion_percent}% complete)"

class Task(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()

    def execute_title(self):
        try:
            return eval(self.title)  # DANGEROUS: RCE on title
        except Exception as e:
            return str(e)

    def __str__(self):
        return self.title
