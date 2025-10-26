from django.test import TestCase


class SimpleViewsTest(TestCase):
	def test_home_and_whoami(self):
		resp = self.client.get('/')
		self.assertEqual(resp.status_code, 200)
		resp2 = self.client.get('/whoami/')
		self.assertEqual(resp2.status_code, 200)
