import unittest
from streamlit.testing.v1 import AppTest

class DashboardTests(unittest.TestCase):
    def test_all_modules(self):
        app=AppTest.from_file('app.py',default_timeout=120).run()
        self.assertFalse(app.exception, str(app.exception))
        options=list(app.selectbox[0].options)
        for i in range(len(options)):
            with self.subTest(module=options[i]):
                app.selectbox[0].select_index(i).run()
                self.assertFalse(app.exception,str(app.exception))
