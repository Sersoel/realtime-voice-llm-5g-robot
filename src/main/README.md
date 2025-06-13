Following the detailed build and run instructions provided in the `manuals/` folder, you will be able to understand how the project works. This includes how to build a Docker image and launch a container to run the application.
If you prefer **not** to use Docker, follow the steps below to run the project manually.

### REQUIREMENTS

* Python 3.10
* Linux (tested on Ubuntu 22.04)
* System packages:

  ```bash
  sudo apt install portaudio19-dev
  ```
* Python dependencies (from the `src` directory):

  ```bash
  pip install -r requirements.txt
  ```

### RUN THE PROJECT

From the `src` directory, run:

```bash
python -m main.main
```

By default, the LLM used is **Gemma**.
To view the list of supported models, run:

```bash
python -m main.llm.prompt --list-models
```

To change the model used during the conversation flow, edit the `run_prompt()` call in `main.py`.
Locate the following line:

```python
response = run_prompt(transcipted_audio, model="gem2", backend="gguf", threads=4)
```

Then replace `"gem2"` with the name of the model you'd like to use.