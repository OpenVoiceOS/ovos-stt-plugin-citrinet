#!/usr/bin/env python3
"""Compare the tables and examples of README.md and docs/ with the source.

Reads the source as text and AST. It does not import the package.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def check(name, expected, found):
    if expected != found:
        errors.append(f"{name}: source has {expected!r}, docs have {found!r}")
    else:
        print(f"ok: {name}")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def rows(text, header):
    """Cells of the first table whose header row starts with `header`."""
    lines = iter(text.splitlines())
    for line in lines:
        if line.startswith(header):
            next(lines)
            out = []
            for row in lines:
                if not row.startswith("|"):
                    break
                out.append([cell.strip().strip("`") for cell in row.strip("|").split("|")])
            return out
    errors.append(f"no table with header {header!r}")
    return []


def classes(path):
    return {n.name: n for n in ast.parse(read(path)).body if isinstance(n, ast.ClassDef)}


def functions(node):
    return {n.name: n for n in node.body if isinstance(n, ast.FunctionDef)}


def signature(func):
    args = [a.arg for a in func.args.args][1:]
    defaults = [ast.unparse(d) for d in func.args.defaults]
    plain = args[:len(args) - len(defaults)]
    named = [f"{a}={d.replace(chr(39), chr(34))}" for a, d in zip(args[len(plain):], defaults)]
    return ", ".join(plain + named)


init_src = read("ovos_stt_plugin_citrinet/__init__.py")
engine_src = read("ovos_stt_plugin_citrinet/engine.py")
readme = read("README.md")
models = read("docs/models.md")
python = read("docs/python.md")

model = classes("ovos_stt_plugin_citrinet/engine.py")["Model"]
plugin = classes("ovos_stt_plugin_citrinet/__init__.py")["CitrinetSTT"]
default_models = next(ast.literal_eval(n.value) for n in model.body
                      if isinstance(n, ast.Assign) and n.targets[0].id == "default_models")

# entry point name in each config block
project = tomllib.loads(read("pyproject.toml"))["project"]
(entry_point,) = project["entry-points"]["opm.stt"]
for page, text in (("README.md", readme), ("docs/models.md", models)):
    for block in re.findall(r"```json\n(.*?)```", text, re.S):
        stt = json.loads(block)["stt"]
        check(f"{page} module name", entry_point, stt["module"])
        check(f"{page} config section", [], sorted(set(stt) - {"module", entry_point}))

# config keys and language list
keys = set(re.findall(r"self\.config\.get\(['\"](\w+)['\"]", init_src))
check("README config keys", sorted(keys), sorted(r[0] for r in rows(readme, "| Key |")))
listed = re.search(r"Nine languages have a default model: (.*?)\.\n", readme, re.S)
check("README language list", sorted(default_models),
      sorted(re.findall(r"`(\w+)`", listed.group(1))) if listed else None)
check("README language count", 9, len(default_models))
check("default models outside neongeckocom", ["es"],
      sorted(k for k, v in default_models.items() if not v.startswith("neongeckocom/")))

# default model table
table = rows(models, "| Language | Code |")
for language, code, name in table:
    check(f"model of {language}", default_models.get(code, "not supported"), name)
    check(f"code of {language}", language.split("-")[0], code)
check("codes in the model table", sorted(default_models),
      sorted({code for _, code, name in table if name != "not supported"}))
leaders = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL",
           "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]
check("leader languages come first", leaders, [r[0] for r in table[:len(leaders)]])

# model files
files = set(re.findall(r'hf_hub_download\(model_name, "([^"]+)"', engine_src))
local = set(re.findall(r'f"\{path\}/([^"]+)"', engine_src))
documented = sorted(r[0] for r in rows(models, "| File |"))
check("model files from a repository", sorted(files), documented)
check("model files from a folder", sorted(local), documented)

# signatures
check("Model signature", True,
      f"`Model({signature(functions(model)['__init__'])})`" in python)
check("Model.stt signature", True, f"`stt({signature(functions(model)['stt'])})`" in python)
members = functions(plugin)
for name, _ in rows(python, "| Member |"):
    member = name.split("(")[0]
    func = "__init__" if member == "CitrinetSTT" else member
    if func not in members:
        errors.append(f"docs/python.md names a missing member: {member}")
    elif "(" in name:
        check(f"{member} signature", f"{member}({signature(members[func])})", name)
    else:
        print(f"ok: {member}")

# example file and the words the end-to-end test expects
test_src = read("test/end2end/test_e2e_listener.py")
for page, text in (("README.md", readme), ("docs/python.md", python)):
    for path in re.findall(r'AudioFile\("([^"]+)"\)', text):
        check(f"{page} example file {path}", True, (ROOT / path).is_file())
check("words of the end-to-end test", True,
      '"time" in lower or "london" in lower' in test_src and "`time` or `london`" in readme)

for error in errors:
    print(f"FAIL: {error}")
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
