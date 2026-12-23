# OVOS Citrinet STT

<!-- agent-hint
covers: install, plugin configuration and one Python example of the Citrinet STT plugin
source: ovos_stt_plugin_citrinet/__init__.py, ovos_stt_plugin_citrinet/engine.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/models.md, docs/python.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) speech-to-text plugin runs [NVIDIA NeMo Citrinet](https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/asr/models.html#citrinet) models that are exported to ONNX.

> **This plugin is deprecated.** Use [ovos-stt-plugin-onnx-asr](https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr) instead.
> That plugin uses [onnx-asr](https://github.com/istupakov/onnx-asr) and does not need PyTorch or NeMo.
> ONNX exports of Citrinet models are in the [OpenVoiceOS STT/ASR collection](https://huggingface.co/collections/OpenVoiceOS/stt-asr-onnx-699321e8732462509c642fbe).

## Install

The plugin needs PyTorch. On Linux, the PyTorch package from PyPI can bring large NVIDIA CUDA libraries.
For a CPU build, install PyTorch from the PyTorch CPU index first:

```bash
uv pip install "torch>=1.13.1,<2.16" --index-url https://download.pytorch.org/whl/cpu
```

Then install the plugin:

```bash
uv pip install --prerelease=allow ovos-stt-plugin-citrinet
```

Use `--prerelease=allow`.
The stable release 0.1.0 does not limit the PyTorch version, and PyTorch 2.16 has no `torch.jit.load`.
The plugin needs that function to load a model.

Run the commands in the environment that runs OpenVoiceOS, and restart OpenVoiceOS.
The first load of a default model downloads it from Hugging Face, so it needs a network connection.

## Configuration

```json
{
  "stt": {
    "module": "ovos-stt-plugin-citrinet"
  }
}
```

The plugin reads these keys from `stt.ovos-stt-plugin-citrinet`:

| Key | Default | Effect |
|-----|---------|--------|
| `lang` | the `lang` of OpenVoiceOS, else `en` | Selects the default model. The plugin uses the part before the first `-`. |
| `model` | none | A local model folder or a Hugging Face repository that replaces the default model. |

Nine languages have a default model: `ca`, `de`, `en`, `es`, `fr`, `it`, `nl`, `pt` and `uk`.
If you use `model`, set `lang` to a code without a region, for example `ca`.
[Models](docs/models.md#use-your-own-model) gives the reason.

The plugin does not resample audio. Give it audio at 16 kHz.

## Example

```python
from ovos_plugin_manager.utils.audio import AudioFile
from ovos_stt_plugin_citrinet import CitrinetSTT

stt = CitrinetSTT({"lang": "en"})

with AudioFile("test/end2end/fixtures/command.wav") as source:
    audio = source.read()

print(stt.execute(audio, language="en"))
```

The file is part of this repository.
The end-to-end test transcribes it and expects `time` or `london` in the text.

## Documentation

| Page | What you get there |
|------|--------------------|
| [Models](docs/models.md) | The default model of each language, your own model and the model files |
| [Use from Python](docs/python.md) | The methods, their return values and their errors |
| [OVOS technical manual: STT plugins reference](https://openvoiceos.github.io/beta-technical-manual/stt-plugins-reference/) | This plugin next to the other OpenVoiceOS speech-to-text plugins |

## Credits

[TigreGotico](https://tigregotico.pt) developed this plugin for OpenVoiceOS under the [ILENIA](https://proyectoilenia.es) project.

<img src="img.png" alt="ILENIA logo" width="128"/>

> This plugin was funded by the Ministerio para la Transformación Digital y de la Función Pública and Plan de
> Recuperación, Transformación y Resiliencia - Funded by EU – NextGenerationEU within the framework of the project
> [ILENIA](https://proyectoilenia.es)
> with reference 2022/TL22/00215337

<img src="img_1.png" alt="Projecte AINA logo" width="64"/>

> [projecte-aina/stt-ca-citrinet-512](https://huggingface.co/projecte-aina/stt-ca-citrinet-512) was funded by the
> Generalitat de Catalunya within the framework
> of [Projecte AINA](https://politiquesdigitals.gencat.cat/ca/economia/catalonia-ai/aina).

<img src="img_2.png" alt="NeonGecko logo" width="64"/>

> [NeonGeckoCom/streaming-stt-nemo](https://github.com/NeonGeckoCom/streaming-stt-nemo) is the base of the Citrinet
> ONNX runtime code. Each default model except the `es` model comes from the
> [neongeckocom models](https://huggingface.co/collections/neongeckocom/neon-stt-663ca3c1a55b063463cb0167).

## License

[Apache-2.0](LICENSE).
`ovos_stt_plugin_citrinet/engine.py` is modified code from `streaming-stt-nemo`.
Its file header keeps the BSD-3-Clause notice.
