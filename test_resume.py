import os
import unittest
from types import SimpleNamespace
from unittest.mock import patch
from streamlit.testing.v1 import AppTest


class ResumeTests(unittest.TestCase):
    @patch.dict(os.environ, GROQ_API_KEY="synthetic-key")
    @patch("groq.Groq")
    def test_analysis_and_reset(self, groq):
        def respond(**kwargs):
            text = ('{"clarity":80,"skills":80,"experience":80,"role_fit":80,"ats":80}'
                    if "response_format" in kwargs else "Synthetic assessment")
            return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=text))])

        groq.return_value.chat.completions.create.side_effect = respond
        app = AppTest.from_file("main.py").run(timeout=45)
        self.assertFalse(app.exception)
        self.assertFalse(any(i.value == "synthetic-key" for i in app.text_input))
        app.text_area[0].set_value("Demo developer built a Python dashboard.").run()
        next(b for b in app.button if "Analyse" in b.label).click().run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(app.session_state["score"]["total"], 80)
        self.assertEqual(len(app.session_state["analysis_results"]), 6)
        app.text_area[0].set_value("Different application").run()
        self.assertNotIn("score", app.session_state)
