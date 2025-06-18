# Tests Overview

This folder contains unit tests for the **Speech-to-Text** (STT) and **Text-to-Speech** (TTS) modules of the project, **and also for the LLM handlers and model registry components**.
Tests are written using Python’s `unittest` framework and make extensive use of `unittest.mock` to simulate devices, speech input, translation, HTTP calls, and model loading behavior.

## How to Run the Tests

Make sure you are inside the `tests/` directory, then run:

```bash
# To test the Speech-to-Text module
PYTHONPATH=../main python3 test_stt.py

# To test the Text-to-Speech module
PYTHONPATH=../main python3 test_tts.py

# To test the LLM handlers, model registry, OpenAI interface, and handler factory
PYTHONPATH=../main python3 test_llm.py
```

| File             | Test Function / Method                                  | Description                                                       | Status   |
| ---------------- | ------------------------------------------------------- | ----------------------------------------------------------------- | -------- |
| `test_stt.py`    | `test_stt_success_with_internal_record`                 | Simulates voice recording, VAD, language detection, transcription | ✅ Passed |
| `test_tts.py`    | `test_text_to_speech_basic`                             | Checks basic speech synthesis (`gTTS`, `ffmpeg`, `sounddevice`)   | ✅ Passed |
|                  | `test_normalize_text`                                   | Validates removal of accents and punctuation                      | ✅ Passed |
|                  | `test_remove_accents`                                   | Removes accented and special characters                           | ✅ Passed |
|                  | `test_match_response_affirmative`                       | Maps affirmative responses to `"yes"`                             | ✅ Passed |
|                  | `test_match_response_negative`                          | Maps negative responses to `"no"`                                 | ✅ Passed |
|                  | `test_match_response_unknown`                           | Handles ambiguous responses → `"unknown"`                         | ✅ Passed |
|                  | `test_match_response_empty_and_none`                    | Handles empty string or `None` input                              | ✅ Passed |
|                  | `test_translate_text`                                   | Tests text translation (Google Translate wrapper)                 | ✅ Passed |
|                  | `test_translate_text_calls_translator`                  | Ensures translator is correctly called                            | ✅ Passed |
|                  | `test_text_to_speech_removes_files`                     | Verifies `.mp3` temporary files are properly removed              | ✅ Passed |
|                  | `test_text_to_speech_conversion_error`                  | Tests error handling during MP3 → WAV conversion with `ffmpeg`    | ✅ Passed |
|                  | `test_get_user_response_with_timeout`                   | Simulates user voice input within timeout                         | ✅ Passed |
|                  | `test_get_user_response_with_timeout_timeout`           | Simulates timeout with no user input                              | ✅ Passed |
|                  | `test_ask_user_satisfaction_no`                         | Unsatisfied user → restarts main conversation                     | ✅ Passed |
|                  | `test_ask_user_satisfaction_yes_calls_handle_follow_up` | Satisfied user → proceeds to follow-up                            | ✅ Passed |
|                  | `test_ask_user_satisfaction_no_response`                | No response → repeats the satisfaction request                    | ✅ Passed |
|                  | `test_handle_follow_up_unknown`                         | `"unknown"` followed by `None` → exits flow                       | ✅ Passed |
| `tests.test_llm` | `test_ensure_gguf_model_downloads_if_missing`           | Tests model download when GGUF file missing                       | ✅ Passed |
|                  | `test_ensure_gguf_model_already_exists`                 | Checks behavior when model file is already present                | ✅ Passed |
|                  | `test_ensure_gguf_model_missing_key`                    | Tests error raised when model key not found in config             | ✅ Passed |
|                  | `test_ensure_gguf_model_missing_config_file`            | Tests error raised when config file missing                       | ✅ Passed |
|                  | `test_run_llama_cpp_success`                            | Tests successful run of LlamaCpp backend                          | ✅ Passed |
|                  | `test_run_llama_cpp_module_missing`                     | Tests error when LlamaCpp backend not available                   | ✅ Passed |
|                  | `test_run_transformer_model_success`                    | Tests successful run of Transformer backend                       | ✅ Passed |
|                  | `test_load_model_registry_success`                      | Loads model registry successfully                                 | ✅ Passed |
|                  | `test_load_model_registry_file_not_found`               | Error when registry file is missing                               | ✅ Passed |
|                  | `test_resolve_model_name_exact_match`                   | Resolves exact model name from registry                           | ✅ Passed |
|                  | `test_resolve_model_name_alias_match`                   | Resolves alias to actual model name                               | ✅ Passed |
|                  | `test_resolve_model_name_not_found`                     | Returns None when model name not found                            | ✅ Passed |
|                  | `test_get_openai_response`                              | Tests OpenAI chat completions call and response parsing           | ✅ Passed |
|                  | `test_huggingface_backend`                              | Tests handler factory with Transformers backend                   | ✅ Passed |
|                  | `test_gguf_backend_unavailable`                         | Tests handler factory fallback when GGUF backend unavailable      | ✅ Passed |
|                  | `test_gguf_backend_success`                             | Tests handler factory with GGUF backend success                   | ✅ Passed |
|                  | `test_unsupported_backend`                              | Tests handler factory rejection of unsupported backend            | ✅ Passed |
|                  | `test_exception_handling`                               | Tests exception handling in handler factory                       | ✅ Passed |

## Notes

* The `PYTHONPATH` environment variable is crucial to allow Python to locate your `main` or `src` modules when running tests.
* Tests extensively patch file system operations, network calls, and external libraries to ensure isolation and determinism.
* The `tests.test_llm` file is a consolidated test suite covering multiple modules related to LLM model handling, registry management, OpenAI integration, and handler factories.