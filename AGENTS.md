# ovos-stt-plugin-citrinet

OpenVoiceOS speech-to-text plugin that runs NeMo Citrinet models exported to ONNX.
The README marks it deprecated in favour of `ovos-stt-plugin-onnx-asr`.

## Map

| Path | Content |
|------|---------|
| `ovos_stt_plugin_citrinet/__init__.py` | `CitrinetSTT`, the plugin class |
| `ovos_stt_plugin_citrinet/engine.py` | `Model`: preprocessor, encoder, tokenizer, default models, greedy CTC decode |
| `ovos_stt_plugin_citrinet/version.py` | Version block that the release workflows write |
| `pyproject.toml` | Dependencies and the `opm.stt` entry point `ovos-stt-plugin-citrinet` |
| `test/end2end/` | Listener tests with a real English model |
| `README.md`, `docs/` | User documentation, and `docs/check_examples.py` |

## Set up, test and lint

```bash
uv venv .venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test                 # build_tests.yml and coverage.yml
.venv/bin/pytest test/end2end/        # ovoscope.yml
ruff check .                          # lint.yml
python3 docs/check_examples.py        # compares the docs with the source
```

The tests download the English model from Hugging Face.

## Workflows

Each workflow calls a reusable workflow of `OpenVoiceOS/gh-automations` at `@dev`,
except `conventional-label.yaml`.

| File | Job |
|------|-----|
| `build_tests.yml` | Build, install with the `test` extra, run `test` |
| `ovoscope.yml` | Run `test/end2end/` |
| `coverage.yml` | Coverage of `ovos_stt_plugin_citrinet`, with no minimum |
| `lint.yml` | `ruff` report, and `actionlint` on the workflow files |
| `license_check.yml` | Licences of the dependencies |
| `pip_audit.yml` | Known vulnerabilities of the dependencies |
| `release-preview.yml` | Preview of the next version |
| `release_workflow.yml` | Alpha release when a pull request merges into `dev`, except a pull request that changes only documentation |
| `publish_stable.yml` | Stable release on a push to `master` |
| `conventional-label.yaml` | Labels from the conventional title of a pull request |

## Rules

- Open pull requests against `dev`, with a conventional commit title.
- Do not edit `version.py`: the release workflows write it.
- Keep `torch<2.16`: PyTorch 2.16 has no `torch.jit.load`, and `engine.py` calls it.
- A model has `preprocessor.ts`, `model.onnx` and `tokenizer.spm`, in `onnx/` on Hugging Face.
- After a change to the default models, the config keys or a signature, run `docs/check_examples.py`.
- `engine.py` keeps its BSD-3-Clause header.
