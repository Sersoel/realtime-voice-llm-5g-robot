import unittest
from unittest.mock import patch, MagicMock, mock_open
from pathlib import Path
import json
import os

# Import modules to test
from llm.handlers import shared_handler
from llm.handlers.registry_loader import load_model_registry, resolve_model_name
from llm.handlers.openai_handler import get_openai_response
import llm.handlers.handler_factory as handler_factory
from llm.handlers.handler_factory import create_model_handler


class TestSharedHandler(unittest.TestCase):

    # Test downloading the GGUF model when it doesn't already exist
    @patch("llm.handlers.shared_handler.urllib.request.urlretrieve")
    @patch("llm.handlers.shared_handler.Path.mkdir")
    @patch("llm.handlers.shared_handler.Path.exists", return_value=False)
    @patch("llm.handlers.shared_handler.Path.is_file", return_value=True)
    @patch("llm.handlers.shared_handler.Path.open", new_callable=mock_open, read_data=json.dumps({
        "test_model": {
            "gguf_path": "models/gguf/test_model.gguf",
            "download_url": "http://fake-url.com/test_model.gguf"
        }
    }))
    def test_ensure_gguf_model_downloads_if_missing(self, mock_open_file, mock_is_file, mock_exists, mock_mkdir, mock_urlretrieve):
        path = shared_handler.ensure_gguf_model("test_model")
        self.assertIn("models/gguf/test_model.gguf", path)
        mock_urlretrieve.assert_called_once()  # Verify the download was triggered

    # Test when the model file already exists — download shouldn't occur
    @patch("llm.handlers.shared_handler.Path.exists", return_value=True)
    @patch("llm.handlers.shared_handler.Path.is_file", return_value=True)
    @patch("llm.handlers.shared_handler.Path.open", new_callable=mock_open, read_data=json.dumps({
        "test_model": {
            "gguf_path": "models/gguf/test_model.gguf",
            "download_url": "http://fake-url.com/test_model.gguf"
        }
    }))
    def test_ensure_gguf_model_already_exists(self, mock_open_file, mock_is_file, mock_exists):
        path = shared_handler.ensure_gguf_model("test_model")
        self.assertTrue(path.endswith("models/gguf/test_model.gguf"))  # Ensure correct path is returned

    # Test behavior when the model key is not found in the registry
    @patch("llm.handlers.shared_handler.Path.is_file", return_value=True)
    @patch("llm.handlers.shared_handler.Path.open", new_callable=mock_open, read_data="{}")
    def test_ensure_gguf_model_missing_key(self, mock_open_file, mock_is_file):
        with self.assertRaises(ValueError):  # Expect error for unknown model key
            shared_handler.ensure_gguf_model("unknown_model")

    # Test when the registry config file itself is missing
    @patch("llm.handlers.shared_handler.Path.is_file", return_value=False)
    def test_ensure_gguf_model_missing_config_file(self, mock_is_file):
        with self.assertRaises(FileNotFoundError):  # Expect FileNotFoundError
            shared_handler.ensure_gguf_model("any_key")

    # Test successful inference using the LlamaCpp backend
    @patch("llm.handlers.shared_handler.LlamaCpp")
    def test_run_llama_cpp_success(self, mock_llama):
        with patch("llm.handlers.shared_handler.LLAMA_CPP_AVAILABLE", new=True):
            mock_llama_instance = MagicMock()
            mock_llama_instance.return_value = {"choices": [{"text": "response from llama"}]}
            mock_llama.return_value = mock_llama_instance
            result = shared_handler.run_llama_cpp("/fake/model.gguf", "prompt")
            self.assertEqual(result, "response from llama")

    # Test error raised when LlamaCpp backend is not available
    def test_run_llama_cpp_module_missing(self):
        with patch("llm.handlers.shared_handler.LLAMA_CPP_AVAILABLE", new=False):
            with self.assertRaises(RuntimeError):
                shared_handler.run_llama_cpp("/fake/model.gguf", "prompt")

    # Test successful inference using HuggingFace transformers backend
    @patch("llm.handlers.shared_handler.pipeline")
    @patch("llm.handlers.shared_handler.AutoModelForCausalLM.from_pretrained")
    @patch("llm.handlers.shared_handler.AutoTokenizer.from_pretrained")
    def test_run_transformer_model_success(self, mock_tokenizer, mock_model, mock_pipeline):
        mock_tokenizer.return_value = MagicMock()
        mock_model.return_value = MagicMock()
        generator = MagicMock(return_value=[{"generated_text": "transformer response"}])
        mock_pipeline.return_value = generator

        result = shared_handler.run_transformer_model("fake_model_id", "prompt")
        self.assertEqual(result, "transformer response")


class TestRegistry(unittest.TestCase):

    # Test loading a model registry file correctly
    @patch("llm.handlers.registry_loader.Path.is_file", return_value=True)
    @patch("llm.handlers.registry_loader.Path.open", new_callable=mock_open, read_data=json.dumps({
        "model1": {"hf_id": "hf/model1", "aliases": ["m1", "alias1"]},
        "model2": {"hf_id": "hf/model2", "aliases": []}
    }))
    def test_load_model_registry_success(self, mock_open_file, mock_is_file):
        registry = load_model_registry()
        self.assertIn("model1", registry)
        self.assertEqual(registry["model1"]["hf_id"], "hf/model1")

    # Test error if the registry file is not found
    @patch("llm.handlers.registry_loader.Path.is_file", return_value=False)
    def test_load_model_registry_file_not_found(self, mock_is_file):
        with self.assertRaises(FileNotFoundError):
            load_model_registry()

    # Test model name resolution by exact match
    def test_resolve_model_name_exact_match(self):
        registry = {
            "modelA": {"hf_id": "hf/modelA", "aliases": ["mA"]},
        }
        result = resolve_model_name("modelA", registry)
        self.assertEqual(result, "modelA")

    # Test model name resolution by alias match
    def test_resolve_model_name_alias_match(self):
        registry = {
            "modelB": {"hf_id": "hf/modelB", "aliases": ["aliasB1", "aliasB2"]},
        }
        result = resolve_model_name("aliasB2", registry)
        self.assertEqual(result, "modelB")

    # Test model name resolution when name not found
    def test_resolve_model_name_not_found(self):
        registry = {
            "modelC": {"hf_id": "hf/modelC", "aliases": ["aliasC"]},
        }
        result = resolve_model_name("unknown", registry)
        self.assertIsNone(result)


class TestOpenAIResponse(unittest.TestCase):

    # Test OpenAI completions call with a mocked client and response
    @patch("llm.handlers.openai_handler.openai.OpenAI")
    def test_get_openai_response(self, mock_openai_class):
        mock_client = MagicMock()
        mock_openai_class.return_value = mock_client
        
        mock_response = MagicMock()
        mock_response.choices = [
            MagicMock(message=MagicMock(content=" Hello from OpenAI! "))
        ]
        mock_client.chat.completions.create.return_value = mock_response
        
        result = get_openai_response("Test prompt")
        self.assertEqual(result, "Hello from OpenAI!")  # Whitespace trimmed
        
        mock_client.chat.completions.create.assert_called_once_with(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Test prompt"}
            ]
        )


class TestCreateModelHandler(unittest.TestCase):

    # Test handler using HuggingFace Transformers backend
    @patch("llm.handlers.handler_factory.run_transformer_model", return_value="HF Response")
    def test_huggingface_backend(self, mock_run_transformer):
        handler = create_model_handler("hf/test-model", "gguf/test-model", "TestModel")
        result = handler("Hello", backend="transformers")
        self.assertEqual(result, "HF Response")
        mock_run_transformer.assert_called_once_with("hf/test-model", "Hello")

    # Test handler fallback when GGUF backend is not available
    @patch("llm.handlers.handler_factory.LLAMA_CPP_AVAILABLE", False)
    def test_gguf_backend_unavailable(self):
        handler = create_model_handler("hf/test-model", "gguf/test-model", "TestModel")
        result = handler("Hello", backend="gguf")
        self.assertIn("GGUF backend unavailable", result)

    # Test handler using GGUF backend with mocked model and download
    @patch("llm.handlers.handler_factory.run_llama_cpp", return_value="GGUF Response")
    @patch("llm.handlers.handler_factory.ensure_gguf_model", return_value="/fake/path/model.gguf")
    def test_gguf_backend_success(self, mock_ensure_gguf, mock_run_llama):
        # Temporarily override availability flag
        original = handler_factory.LLAMA_CPP_AVAILABLE
        handler_factory.LLAMA_CPP_AVAILABLE = True
        try:
            handler = create_model_handler("hf/test-model", "gguf/test-model", "TestModel")
            result = handler("Hello", backend="gguf", threads=2)
            self.assertEqual(result, "GGUF Response")
            mock_ensure_gguf.assert_called_once_with("gguf/test-model")
            mock_run_llama.assert_called_once_with("/fake/path/model.gguf", "Hello", 2)
        finally:
            handler_factory.LLAMA_CPP_AVAILABLE = original  # Restore original flag

    # Test handling of an unknown backend
    def test_unsupported_backend(self):
        handler = create_model_handler("hf/test-model", "gguf/test-model", "TestModel")
        result = handler("Hello", backend="unknown")
        self.assertIn("Unsupported backend", result)

    # Test handler catching an exception from the transformer backend
    @patch("llm.handlers.handler_factory.run_transformer_model", side_effect=RuntimeError("fail"))
    def test_exception_handling(self, mock_run_transformer):
        handler = create_model_handler("hf/test-model", "gguf/test-model", "TestModel")
        result = handler("Hello", backend="transformers")
        self.assertIn("[EXCEPTION] TestModel: fail", result)


if __name__ == "__main__":
    unittest.main()