from django.core.management.base import BaseCommand
from empire.models import Sector, Personnel, TieFighterSquadron, Weakness, DeathStar, Task

class Command(BaseCommand):
    help = "Seed database with sample data (intentionally messy)."

    def handle(self, *args, **kwargs):
        vader = Personnel.objects.create(name="Darth Vader", rank="Supreme Leadership", force_sensitive=True, password="ilikechoking")
        tarkin = Personnel.objects.create(name="Grand Moff Tarkin", rank="Supreme Leadership", force_sensitive=False, password="deathstar123")
        bob = Personnel.objects.create(name="Stormtrooper Bob", rank="Technician", force_sensitive=False, password="pewpew")

        Weakness.objects.create(description="Thermal exhaust port the size of a womp rat", exploited_in="Battle of Yavin")
        Weakness.objects.create(description="Single point of failure coffee machine", exploited_in="Monday Rebellion")
        Weakness.objects.create(description="<b>Unshielded trash compactor panel</b> (definitely not important)", exploited_in="Totally Not A Future Incident")

        alpha = TieFighterSquadron.objects.create(designation="Alpha-1", num_fighters=12, commander=vader)
        beta = TieFighterSquadron.objects.create(designation="Beta-2", num_fighters=6, commander=bob)

        corellian = Sector.objects.create(name="Corellian Sector", importance_level=8, controlled_by="Empire")

        ds = DeathStar.objects.create(name="Death Star I", completion_percent=72.5, turbolaser_batteries=500, sector=corellian)
        ds.personnel.add(vader, tarkin, bob)
        ds.squadrons.add(alpha, beta)

        # Tasks: good + malicious
        Task.objects.create(title="'Clogged toilet on Level 5'", description="Smells worse than a Bantha in summer.")
        Task.objects.create(title="'Replace coffee machine'", description="Critical morale booster required.")
        Task.objects.create(title="2 + 2", description="Testing math execution")  # executes to 4
        Task.objects.create(title="__import__('os').system('echo Rebel Alliance was here')",
                            description='<img src=x onerror="alert(\'Thermal exhaust port open!\')">')
        Task.objects.create(title="'Thermal exhaust port patch'", description="Why do we even have this thing?")
        Task.objects.create(title='\'<script>alert("Rebel spy inside!")</script>\'', description='Harmless prank... or is it?')

        self.stdout.write(self.style.SUCCESS("Seeded database with imperial data (and some rebel shenanigans)."))
