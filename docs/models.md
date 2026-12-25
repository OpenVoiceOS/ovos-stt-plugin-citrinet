# Models

<!-- agent-hint
covers: default model of each language, load time of models, custom model folder or repository
source: ovos_stt_plugin_citrinet/engine.py, ovos_stt_plugin_citrinet/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: ../README.md, python.md
-->

This page gives the default model of each language.
It also tells you how to use your own model.

## Default models

The plugin uses the part of a language tag before the first `-`.
For example, `es-MX` and `es-ES` both use the `es` model.

| Language | Code | Default model on Hugging Face |
|----------|------|-------------------------------|
| pt-PT | `pt` | `neongeckocom/stt_pt_citrinet_512_gamma_0_25` |
| pt-BR | `pt` | `neongeckocom/stt_pt_citrinet_512_gamma_0_25` |
| es-CO | `es` | `Jarbas/stt_es_citrinet_512_onnx` |
| fr-FR | `fr` | `neongeckocom/stt_fr_citrinet_512_gamma_0_25` |
| it-IT | `it` | `neongeckocom/stt_it_citrinet_512_gamma_0_25` |
| de-DE | `de` | `neongeckocom/stt_de_citrinet_512_gamma_0_25` |
| nl-NL | `nl` | `neongeckocom/stt_nl_citrinet_512_gamma_0_25` |
| da-DK | `da` | not supported |
| kab | `kab` | not supported |
| hi-IN | `hi` | not supported |
| bn-IN | `bn` | not supported |
| mwr | `mwr` | not supported |
| ca | `ca` | `neongeckocom/stt_ca_citrinet_512_gamma_0_25` |
| en | `en` | `neongeckocom/stt_en_citrinet_512_gamma_0_25` |
| uk | `uk` | `neongeckocom/stt_uk_citrinet_512_gamma_0_25` |

For the word error rate of a `neongeckocom` model, read its model page.
The page of the `es` model links to the NVIDIA model card for benchmark results.

## When the plugin loads a model

- At creation, the plugin loads the model of the configured language, or the model in `model`.
- A request in a different language loads the default model of that language at first use.
- The plugin keeps each loaded model in memory.
- A request in a language without a default model raises `ValueError`.
- If the configured language has no default model and `model` is not set, creation raises `ValueError`.

## Use your own model

Set `model` to a local folder or to a Hugging Face repository id:

```json
{
  "stt": {
    "module": "ovos-stt-plugin-citrinet",
    "ovos-stt-plugin-citrinet": {
      "lang": "ca",
      "model": "/path/to/model-folder"
    }
  }
}
```

If the value of `model` is a path that exists, the plugin reads it as a local folder.
If the path is a file, creation raises `ValueError`.
The plugin reads each other value as a repository id.

A model has three files:

| File | Content |
|------|---------|
| `preprocessor.ts` | The audio preprocessor, in TorchScript |
| `model.onnx` | The encoder, in ONNX |
| `tokenizer.spm` | The SentencePiece tokenizer |

A local folder holds the three files directly.
A Hugging Face repository holds them in the `onnx/` folder.
The plugin does not read NeMo `.nemo` files.

### The language of your model

Set `lang` in the plugin section to a code without a region, such as `ca`.
The plugin stores your model under the full `lang` value.
For a request, it searches with the part before the first `-`.

With `lang` set to `ca-ES`, the two values differ.
The plugin then loads your model at creation, but uses the default `ca` model for each Catalan request.
The same occurs when `stt` sets no `lang` and the language of OpenVoiceOS has a region, such as `ca-ES`.

A custom model works only for the nine languages with a default model.
A request in a different language raises `ValueError`.

---

[Home](index.md) · [Next →](python.md)
