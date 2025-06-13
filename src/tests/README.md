This folder contains unit tests for the **Speech-to-Text** (STT) and **Text-to-Speech** (TTS) modules of the project.  
Tests are written using Python’s `unittest` framework and make extensive use of `unittest.mock` to simulate devices, speech input, and translation.

## How to Run the Tests

Make sure you are inside the `test/` directory, then run:

```bash
# To test the Speech-to-Text module
PYTHONPATH=../main python3 test_stt.py

# To test the Text-to-Speech module
PYTHONPATH=../main python3 test_tts.py
````

## Test Overview

| File          | Test                                                    | Description                                                       | Status   |
| ------------- | ------------------------------------------------------- | ----------------------------------------------------------------- | -------- |
| `test_stt.py` | `test_stt_success_with_internal_record`                 | Simulates voice recording, VAD, language detection, transcription | ✅ Passed |
| `test_tts.py` | `test_text_to_speech_basic`                             | Checks basic speech synthesis (`gTTS`, `ffmpeg`, `sounddevice`)   | ✅ Passed |
|               | `test_normalize_text`                                   | Validates removal of accents and punctuation                      | ✅ Passed |
|               | `test_remove_accents`                                   | Removes accented and special characters                           | ✅ Passed |
|               | `test_match_response_affirmative`                       | Maps affirmative responses to `"yes"`                             | ✅ Passed |
|               | `test_match_response_negative`                          | Maps negative responses to `"no"`                                 | ✅ Passed |
|               | `test_match_response_unknown`                           | Handles ambiguous responses → `"unknown"`                         | ✅ Passed |
|               | `test_match_response_empty_and_none`                    | Handles empty string or `None` input                              | ✅ Passed |
|               | `test_translate_text`                                   | Tests text translation (Google Translate wrapper)                 | ✅ Passed |
|               | `test_translate_text_calls_translator`                  | Ensures translator is correctly called                            | ✅ Passed |
|               | `test_text_to_speech_removes_files`                     | Verifies `.mp3` temporary files are properly removed              | ✅ Passed |
|               | `test_text_to_speech_conversion_error`                  | Tests error handling during MP3 → WAV conversion with `ffmpeg`    | ✅ Passed |
|               | `test_get_user_response_with_timeout`                   | Simulates user voice input within timeout                         | ✅ Passed |
|               | `test_get_user_response_with_timeout_timeout`           | Simulates timeout with no user input                              | ✅ Passed |
|               | `test_ask_user_satisfaction_no`                         | Unsatisfied user → restarts main conversation                     | ✅ Passed |
|               | `test_ask_user_satisfaction_yes_calls_handle_follow_up` | Satisfied user → proceeds to follow-up                            | ✅ Passed |
|               | `test_ask_user_satisfaction_no_response`                | No response → repeats the satisfaction request                    | ✅ Passed |
|               | `test_handle_follow_up_unknown`                         | `"unknown"` followed by `None` → exits flow                       | ✅ Passed |