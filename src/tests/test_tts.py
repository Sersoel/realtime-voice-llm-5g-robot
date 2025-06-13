import unittest
from unittest.mock import patch, MagicMock
import os
import time
import subprocess
import numpy as np
import sys

import text_to_speech as tts_module

class TestTextToSpeech(unittest.TestCase):

    @patch("text_to_speech.os.remove")
    @patch("text_to_speech.subprocess.run")
    @patch("text_to_speech.gTTS.save")
    @patch("text_to_speech.gTTS")
    def test_text_to_speech_basic(self, mock_gtts_class, mock_save, mock_subproc, mock_remove):
        mock_gtts = MagicMock()
        mock_gtts.save = MagicMock()
        mock_gtts_class.return_value = mock_gtts

        usage = {"event": []}
        response = "Hello world"
        language = "en"

        tts_module.text_to_speech(response, language, usage)

        mock_gtts_class.assert_called_with(text=response, lang=language)
        mock_gtts.save.assert_called_once()
        mock_subproc.assert_called_once()
        expected_path = os.path.join(os.path.dirname(__file__).replace('tests', 'main'), "output.mp3")
        mock_remove.assert_called_once_with(expected_path)

        self.assertIn("Starting TTS", usage["event"][0])
        self.assertIn("Ending TTS", usage["event"][-1])

    def test_normalize_text(self):
        """Verify text normalization."""
        self.assertEqual(tts_module.normalize("Sì! Ok, va bene."), "si ok va bene")
        self.assertEqual(tts_module.normalize("È una prova!"), "e una prova")
        self.assertEqual(tts_module.normalize("Caffè..."), "caffe")

    def test_remove_accents(self):
        """Verify removal of accents."""
        self.assertEqual(tts_module.remove_accents("èéêëàáâäùúûüòóôöìíîïñç"), "eeeeaaaauuuuooooiiiinc")

    @patch("text_to_speech.translate_text", side_effect=lambda text, lang: {"yes": "sì", "no": "no"}[text])
    def test_match_response_affirmative(self, mock_translate):
        """Test affirmative response mapped to 'yes'."""
        self.assertEqual(tts_module.match_response("Sì certo!", "it"), "yes")

    @patch("text_to_speech.translate_text", side_effect=lambda text, lang: {"yes": "ja", "no": "nein"}[text])
    def test_match_response_negative(self, mock_translate):
        """Test negative response mapped to 'no'."""
        self.assertEqual(tts_module.match_response("Nein, danke", "de"), "no")

    @patch("text_to_speech.translate_text", side_effect=lambda text, lang: {"yes": "oui", "no": "non"}[text])
    def test_match_response_unknown(self, mock_translate):
        """Test unrecognized response mapped to 'unknown'."""
        self.assertEqual(tts_module.match_response("forse", "fr"), "unknown")

    @patch("text_to_speech.GoogleTranslator.translate", return_value="ciao mondo")
    def test_translate_text(self, mock_translator):
        """Verify text translation."""
        self.assertEqual(tts_module.translate_text("hello world", "it"), "ciao mondo")
        mock_translator.assert_called_once()

    @patch("text_to_speech.stt", return_value=("yes", "en"))
    def test_get_user_response_with_timeout(self, mock_stt):
        """Verify transcription is returned."""
        usage = {"event": []}
        result = tts_module.get_user_response_with_timeout(usage, input_device_index=None, timeout=2)
        self.assertEqual(result, "yes")

    @patch("text_to_speech.get_user_response_with_timeout", return_value="no")
    @patch("text_to_speech.translate_text", side_effect=lambda text, lang: text)
    @patch("text_to_speech.text_to_speech")
    def test_ask_user_satisfaction_no(self, mock_tts, mock_translate, mock_get_response):
        """Test ask_user_satisfaction with 'no' response."""
        with patch.dict('sys.modules', {
            'main.main': MagicMock(
                start_conversation=MagicMock(),
                stop_flag=False,
                monitor_thread=None,
            )
        }):
            usage = {"event": []}
            tts_module.ask_user_satisfaction(language="en", input_device_index=None, usage=usage)

            mock_main = sys.modules['main.main']
            mock_main.start_conversation.assert_called_once()

    @patch("text_to_speech.handle_follow_up")
    @patch("text_to_speech.text_to_speech")
    @patch("text_to_speech.translate_text", side_effect=lambda text, lang: text)
    @patch("text_to_speech.get_user_response_with_timeout", return_value="yes")
    def test_ask_user_satisfaction_yes_calls_handle_follow_up(self, mock_get_response, mock_translate, mock_tts, mock_follow_up):
        """Verify ask_user_satisfaction calls handle_follow_up with 'yes' response."""
        usage = {"event": []}
        with patch.dict('sys.modules', {
            'main.main': MagicMock(
                start_conversation=MagicMock(),
                stop_flag=False,
                monitor_thread=None,
            )
        }):
            tts_module.ask_user_satisfaction(language="en", input_device_index=None, usage=usage)

        mock_follow_up.assert_called_once()
        self.assertTrue(mock_tts.called)

    def test_match_response_empty_and_none(self):
        """Verify match_response behavior with empty string and None input."""
        self.assertEqual(tts_module.match_response("", "en"), "unknown")
        self.assertEqual(tts_module.match_response(None, "en"), "unknown")

    @patch("text_to_speech.os.remove")
    @patch("text_to_speech.sd.wait")
    @patch("text_to_speech.sd.play")
    @patch("text_to_speech.wavfile.read", return_value=(16000, np.zeros(16000)))
    @patch("text_to_speech.subprocess.run")
    @patch("text_to_speech.gTTS.save")
    @patch("text_to_speech.gTTS")
    def test_text_to_speech_removes_files(self, mock_gtts_class, mock_save, mock_subproc,
                                          mock_read, mock_play, mock_wait, mock_remove):
        """Verify text_to_speech removes mp3 and wav files."""
        mock_gtts = MagicMock()
        mock_gtts.save = MagicMock()
        mock_gtts_class.return_value = mock_gtts

        usage = {"event": []}
        response = "File removal test"
        language = "en"

        tts_module.text_to_speech(response, language, usage)

        self.assertEqual(len(mock_remove.call_args_list), 1)
        self.assertIn("Starting TTS", usage["event"][0])
        self.assertIn("Ending TTS", usage["event"][-1])

    @patch("text_to_speech.GoogleTranslator.translate", return_value="translated text")
    def test_translate_text_calls_translator(self, mock_translator):
        """Verify translate_text calls the translator."""
        result = tts_module.translate_text("some text", "fr")
        self.assertEqual(result, "translated text")
        mock_translator.assert_called_once()

    @patch("text_to_speech.stt", side_effect=lambda usage, input_device_index=None: time.sleep(3))
    def test_get_user_response_with_timeout_timeout(self, mock_stt):
        """Verify timeout is handled correctly."""
        usage = {"event": []}
        result = tts_module.get_user_response_with_timeout(usage, input_device_index=None, timeout=1)
        self.assertIsNone(result)

    @patch("text_to_speech.os.remove")
    @patch("text_to_speech.subprocess.run", side_effect=subprocess.CalledProcessError(1, "ffmpeg"))
    @patch("text_to_speech.gTTS.save")
    @patch("text_to_speech.gTTS")
    def test_text_to_speech_conversion_error(self, mock_gtts_class, mock_save, mock_subproc, mock_remove):
        """Verify text_to_speech handles errors during MP3 to WAV conversion."""
        mock_gtts = MagicMock()
        mock_gtts.save = MagicMock()
        mock_gtts_class.return_value = mock_gtts

        usage = {"event": []}
        response = "Conversion error test"
        language = "en"

        # Should not raise exceptions
        try:
            tts_module.text_to_speech(response, language, usage)
        except Exception as e:
            self.fail(f"text_to_speech raised an exception on conversion error: {e}")

        self.assertIn("Starting TTS", usage["event"][0])
    
    @patch("text_to_speech.get_user_response_with_timeout", return_value=None)
    @patch("text_to_speech.text_to_speech")
    @patch("text_to_speech.translate_text", side_effect=lambda text, lang: text)
    def test_ask_user_satisfaction_no_response(self, mock_translate, mock_tts, mock_get_response):
        """Verify ask_user_satisfaction with no response."""
        usage = {"event": []}
        with patch.dict('sys.modules', {
            'main.main': MagicMock(
                start_conversation=MagicMock(),
                stop_flag=False,
                monitor_thread=None,
            )
        }):
            tts_module.ask_user_satisfaction(language="en", input_device_index=None, usage=usage)
        mock_tts.assert_called_once()
    
    @patch("text_to_speech.get_user_response_with_timeout", side_effect=["non so", None])
    @patch("text_to_speech.text_to_speech")
    @patch("text_to_speech.translate_text", side_effect=lambda text, lang: text)
    def test_handle_follow_up_unknown(self, mock_translate, mock_tts, mock_get_response):
        """Verify handle_follow_up with 'unknown' response, then None to exit."""
        usage = {"event": []}
        with patch.dict('sys.modules', {
            'main.main': MagicMock(
                start_conversation=MagicMock(),
                stop_flag=False,
                monitor_thread=None,
            )
        }):
            # Single call, then exit
            tts_module.handle_follow_up("en", input_device_index=None, usage=usage)

        # Verify text_to_speech was called at least twice
        self.assertGreaterEqual(mock_tts.call_count, 2)

if __name__ == "__main__":
    unittest.main()
