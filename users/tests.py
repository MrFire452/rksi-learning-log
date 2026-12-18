from django.test import Client, TestCase


class AccountTests(TestCase):
    def test_registration_login_and_logout(self):
        password = 'Test-Only_4276!'
        response = self.client.post('/users/register/', {
            'username': 'lena', 'password1': password, 'password2': password,
        }, follow=True)
        self.assertContains(response, 'lena')
        self.assertIn('_auth_user_id', self.client.session)
        self.assertEqual(self.client.get('/users/logout/').status_code, 405)
        self.assertIn('_auth_user_id', self.client.session)
        self.client.post('/users/logout/')
        self.assertNotIn('_auth_user_id', self.client.session)
        self.client.post('/users/login/', {'username': 'lena', 'password': password})
        self.assertIn('_auth_user_id', self.client.session)

    def test_csrf_required(self):
        self.assertEqual(Client(enforce_csrf_checks=True).post('/users/logout/').status_code, 403)
