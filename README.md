# Model-Qwen2.5-Coder-1.5B-QLoRA-SFT-

Mirror of the Hugging Face model [`Mytho0610/slm-sql-gretel-qwen2.5-coder-1.5b`](https://huggingface.co/Mytho0610/slm-sql-gretel-qwen2.5-coder-1.5b).

## Model Details

- **Architecture:** `Qwen2ForCausalLM` (`qwen2`)
- **Precision:** `float16` (~1.54B parameters)
- **Context Length:** `32768`
- **Source Repository:** https://huggingface.co/Mytho0610/slm-sql-gretel-qwen2.5-coder-1.5b

## Repository Layout

- Configuration & tokenizer files (`config.json`, `generation_config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`) are stored directly in Git.
- Because GitHub limits individual Git files to 100 MB and GitHub Free Releases to 2 GiB per asset, the `model.safetensors` weights (~3.09 GB) are split into two standard `transformers`-compatible shards and hosted under the [`v1.0.0` GitHub Release](https://github.com/mytho06102005-gif/Model-Qwen2.5-Coder-1.5B-QLoRA-SFT-/releases/tag/v1.0.0):
  - `model.safetensors.index.json`
  - `model-00001-of-00002.safetensors`
  - `model-00002-of-00002.safetensors`

## Usage

1. Clone this repository and download the weight shards from the release:

```bash
git clone https://github.com/mytho06102005-gif/Model-Qwen2.5-Coder-1.5B-QLoRA-SFT-.git
cd Model-Qwen2.5-Coder-1.5B-QLoRA-SFT-
python download_weights.py
```

2. Load the model with `transformers`:

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_dir = "."
tokenizer = AutoTokenizer.from_pretrained(model_dir)
model = AutoModelForCausalLM.from_pretrained(model_dir, device_map="auto")
```

Alternatively, you can load directly from Hugging Face:

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "Mytho0610/slm-sql-gretel-qwen2.5-coder-1.5b"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")
```
