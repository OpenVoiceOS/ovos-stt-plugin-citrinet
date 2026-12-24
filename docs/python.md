# Use from Python

<!-- agent-hint
covers: the public methods of CitrinetSTT and of the Model engine class
source: ovos_stt_plugin_citrinet/__init__.py, ovos_stt_plugin_citrinet/engine.py
generated: no
verify: python3 docs/check_examples.py
see: ../README.md, models.md
-->

This page tells you how to call the plugin class and the engine class.
The [README](../README.md#example) has a complete example.

## `CitrinetSTT`

Import the class from `ovos_stt_plugin_citrinet`.
The `config` dictionary takes the keys `lang` and `model`.

| Member | Result |
|--------|--------|
| `CitrinetSTT(config=None)` | Loads one model at creation |
| `execute(audio, language=None)` | Returns the text of the audio |
| `load_model(lang)` | Returns the `Model` of a code, and first loads the default model of that code if the plugin has no model for it |
| `available_languages` | The set of codes that have a default model |

`execute` takes an `AudioData` object from `ovos_plugin_manager.utils.audio`.
Without `language`, it uses the configured language.
It raises `ValueError` for a language without a default model.
The text can be empty.

`load_model` takes a code without a region, such as `en`.

The plugin does not resample audio.
Give it audio at 16 kHz.

## `Model`

`Model` is the engine without the OpenVoiceOS plugin layer.
Import it from `ovos_stt_plugin_citrinet.engine`.

```python
from ovos_plugin_manager.utils.audio import AudioFile
from ovos_stt_plugin_citrinet.engine import Model

model = Model(lang="en")

with AudioFile("test/end2end/fixtures/command.wav") as source:
    audio = source.read()

print(model.stt(audio.get_np_float32())[0])
```

`Model(lang, hf_model=None, model_folder=None, sample_rate=16000, subfolder_name="onnx")` selects the model in this order:

1. `model_folder`, a local folder with the three [model files](models.md#use-your-own-model).
2. `hf_model`, a Hugging Face repository id. `subfolder_name` names the folder with the files.
3. The default model of `lang`.

`stt(audio_buffer)` takes samples at 16 kHz in a `float32` array, with values from -1 to 1.
It returns a list with one string.

---

[← Prev](models.md) · [Home](index.md)
