import unittest
from unittest.mock import patch, MagicMock
import numpy as np
import speech_to_text  # Make sure your file is named `speech_to_text.py`

class TestSTTFunction(unittest.TestCase):

    @patch("speech_to_text.os.remove")  # Mock file deletion
    @patch("speech_to_text.langid.classify", return_value=("en", 0.99))  # Fake language detection
    @patch("speech_to_text.sr.Recognizer.recognize_google", return_value="Hello world!")  # Fake speech recognition
    @patch("speech_to_text.sr.AudioFile")  # Mock audio file loading
    @patch("speech_to_text.sr.Recognizer.record")  # Mock audio recording
    @patch("speech_to_text.write")  # Mock writing audio to a file
    @patch("speech_to_text.sd.InputStream")  # Mock microphone stream
    @patch("speech_to_text.webrtcvad.Vad")  # Mock VAD (Voice Activity Detection)
    @patch("speech_to_text.time.time")  # Mock system time
    @patch("speech_to_text.sd.play")  # Mock audio playback
    @patch("speech_to_text.sd.wait")  # Mock wait after playback
    @patch("speech_to_text.sd.query_devices", return_value={"default_samplerate": 48000})  # Fake device info
    def test_stt_success_with_internal_record(self,
                                              mock_query_devices,
                                              mock_wait,
                                              mock_play,
                                              mock_time,
                                              mock_vad_class,
                                              mock_inputstream,
                                              mock_write,
                                              mock_record,
                                              mock_audiofile,
                                              mock_recognize,
                                              mock_langid,
                                              mock_remove):

        # Simulate the passage of time (timeout after 10 seconds)
        mock_time.side_effect = [0, 1, 2, 3, 11]

        # Simulate VAD detecting speech once, then silence
        mock_vad = MagicMock()
        mock_vad.is_speech.side_effect = [True, False, False, False, False, False]
        mock_vad_class.return_value = mock_vad

        # Simulate silent audio frames
        dummy_frame = np.zeros((480, 1), dtype=np.int16)
        mock_stream = MagicMock()
        mock_stream.read.return_value = (dummy_frame, None)
        mock_inputstream.return_value.__enter__.return_value = mock_stream

        # Call the function and verify results
        usage = {"event": []}
        text, lang = speech_to_text.stt(usage, input_device_index=0, output_device_index=1)

        # Assertions to verify the expected behavior
        self.assertEqual(text, "Hello world!")
        self.assertEqual(lang, "en")
        self.assertIn("Starting STT", usage["event"][0])
        self.assertTrue(any("Ending STT" in e for e in usage["event"]))

if __name__ == "__main__":
    unittest.main()
