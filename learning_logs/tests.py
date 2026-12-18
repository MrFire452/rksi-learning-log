from django.contrib.auth.models import User
from django.test import TestCase

from .models import Entry, Topic


class AccessTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user('rita')
        self.other = User.objects.create_user('oleg')
        self.client.force_login(self.owner)

    def test_home(self):
        self.client.logout()
        self.assertContains(self.client.get('/'), '/users/register/')

    def test_topic_and_entry(self):
        self.client.post('/new_topic/', {'text': 'Алгебра', 'owner': self.other.pk})
        topic = Topic.objects.get()
        self.assertEqual(topic.owner, self.owner)
        self.client.post(f'/new_entry/{topic.pk}/', {'text': 'Корни'})
        entry = Entry.objects.get()
        self.client.post(f'/edit_entry/{entry.pk}/', {'text': 'Квадратные корни'})
        self.assertContains(self.client.get(f'/topics/{topic.pk}/'), 'Квадратные корни')
        self.assertContains(self.client.get('/topics/'), 'Алгебра')

    def test_private(self):
        topic = Topic.objects.create(owner=self.owner, text='Личное')
        entry = Entry.objects.create(topic=topic, text='Заметка')
        url = f'/topics/{topic.pk}/'
        self.client.logout()
        self.assertRedirects(self.client.get(url), '/users/login/?next=' + url)
        self.client.force_login(self.other)
        self.assertNotContains(self.client.get('/topics/'), topic.text)
        self.assertEqual(self.client.get(url).status_code, 404)
        for link in [f'/new_entry/{topic.pk}/', f'/edit_entry/{entry.pk}/', f'/entries/{entry.pk}/delete/']:
            self.assertEqual(self.client.post(link, {'text': 'Х'}).status_code, 404)
        self.assertEqual(Entry.objects.get().text, 'Заметка')
