from django.test import TestCase
from django.urls import reverse
from empire.models import Personnel, Weakness, Task

class CRUDTest(TestCase):
    def test_create_personnel(self):
        p = Personnel.objects.create(name="Admiral Piett", rank="Vice Admiral", force_sensitive=False, password="oops")
        self.assertEqual(p.name, "Admiral Piett")
        self.assertEqual(p.password, "oops")  # demonstrates plaintext storage

    def test_create_weakness(self):
        w = Weakness.objects.create(description="Flimsy reactor shielding")
        self.assertIn("Flimsy", str(w))

    def test_task_rce_field_exists(self):
        t = Task.objects.create(title="1+1", description="simple")
        # This will evaluate to 2 due to the intentional bug
        self.assertEqual(t.execute_title(), 2)

class UITest(TestCase):
    def test_task_list_page_renders(self):
        Task.objects.create(title="'Hello'", description="<b>world</b>")
        resp = self.client.get(reverse('task_list'))
        self.assertEqual(resp.status_code, 200)
