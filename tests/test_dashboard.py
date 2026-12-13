import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest

class DashboardTests(unittest.TestCase):
    def test_all_modules(self):
        app=AppTest.from_file(str(Path(__file__).resolve().parents[1] / 'app.py'),default_timeout=120).run()
        self.assertFalse(app.exception, str(app.exception))
        options=list(app.selectbox[0].options)
        for i in range(len(options)):
            with self.subTest(module=options[i]):
                app.selectbox[0].select_index(i).run()
                self.assertFalse(app.exception,str(app.exception))
