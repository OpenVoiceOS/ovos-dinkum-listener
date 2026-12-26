# ruff: noqa: E501
"""Compare the tables of the documentation with the source.

Standard library only: the sources are read as text and as an AST, and nothing
of the package is imported. Exits 1 on a difference.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "ovos_dinkum_listener"

# member values of ovos_spec_tools.messages.SpecMessage
SPEC = {
    "MIC_LISTEN": "ovos.mic.listen",
    "AUDIO_OUTPUT_STARTED": "ovos.audio.output.started",
    "AUDIO_OUTPUT_ENDED": "ovos.audio.output.ended",
    "LISTENER_SLEEP": "ovos.listener.sleep",
    "LISTENER_AWOKEN": "ovos.listener.awoken",
    "LISTENER_RECORD_STARTED": "ovos.listener.record.started",
    "LISTENER_RECORD_ENDED": "ovos.listener.record.ended",
    "UTTERANCE": "ovos.utterance.handle",
}

# literals of service.py that have a spec name in the same module
RENAMED = {
    "mycroft.stop": "ovos.stop",
    "mycroft.audio.play_sound": "ovos.audio.play_sound",
}

errors = []


def compare(what, documented, source):
    if documented != source:
        errors.append(f"{what}\n  docs only:   {sorted(map(repr, documented - source))}"
                      f"\n  source only: {sorted(map(repr, source - documented))}")
    print(f"compared {what}: {len(source)} in the source, {len(documented)} in the docs")


def parse(name):
    return ast.parse((PKG / name).read_text())


def func(tree, name):
    return next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name)


def rows(page, first_header):
    """Rows of each table of `page` whose first header cell is `first_header`."""
    out, inside = [], False
    for line in (ROOT / page).read_text().splitlines():
        if not line.startswith("|"):
            inside = False
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells[0] == first_header:
            inside = True
        elif inside and not cells[0].startswith(":--"):
            out.append(cells)
    if not out:
        errors.append(f"{page}: no table '{first_header}'")
    return out


def code(cell):
    return cell.strip("`")


def literal(node):
    try:
        return ast.literal_eval(node)
    except ValueError:
        return ...


def listener_keys():
    """(key, default) of each read of the `listener` section."""
    found = {}
    for name in ("service.py", "voice_loop/voice_loop.py", "voice_loop/hotwords.py", "plugins.py"):
        tree = parse(name)
        constants = {n.targets[0].id: n.value for n in ast.walk(tree) if isinstance(n, ast.Assign)
                     and isinstance(n.targets[0], ast.Name) and isinstance(n.value, ast.Constant)}
        for node in ast.walk(tree):
            if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                    and node.func.attr == "get" and node.args
                    and isinstance(node.args[0], ast.Constant)):
                section, key = ast.unparse(node.func.value), node.args[0].value
                default = None
                if len(node.args) > 1:
                    arg = node.args[1]
                    if isinstance(arg, ast.Name):
                        arg = constants.get(arg.id, arg)
                    default = literal(arg)
            elif isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Constant):
                section, key, default = ast.unparse(node.value), node.slice.value, None
            else:
                continue
            if not (section in ("listener", "listener_config") or section.endswith(
                    ("get('listener', {})", "['listener']", "get('listener')"))):
                continue
            defaults = found.setdefault(key, [])
            if default is not None and default is not ...:
                defaults.append(default)
    return found


def check_configuration():
    source = listener_keys()
    documented = {}
    for cells in rows("docs/configuration.md", "Key"):
        if not cells[0].startswith("`listener."):
            continue
        key = code(cells[0]).split(".", 1)[1]
        documented[key] = code(cells[1])
    # ovos-plugin-manager reads listener.VAD
    compare("keys of the listener section", set(documented) - {"VAD"}, set(source))
    for key, defaults in source.items():
        shown = documented.get(key)
        if shown is None or key == "save_path":  # built from the XDG data path
            continue
        expected = defaults[0] if defaults else None
        if any(d != expected for d in defaults):
            errors.append(f"listener.{key}: the source has several defaults {defaults}")
        value = None if shown == "none" else json.loads(shown)
        if value != expected or isinstance(value, bool) != isinstance(expected, bool):
            errors.append(f"listener.{key}: docs {shown}, source {expected!r}")

    method = func(parse("service.py"), "__normtranscripts")
    default_list = next(literal(n.value) for n in ast.walk(method) if isinstance(n, ast.Assign)
                        and ast.unparse(n.targets[0]) == "default_hallucinations")
    compare("default hallucination list",
            {code(c[0]) for c in rows("docs/configuration.md", "Default entry")}, set(default_list))

    top = set()
    for name in ("service.py", "voice_loop/voice_loop.py", "voice_loop/hotwords.py"):
        for node in ast.walk(parse(name)):
            if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                    and node.func.attr == "get" and node.args
                    and isinstance(node.args[0], ast.Constant)
                    and ast.unparse(node.func.value) in ("self.config", "Configuration()", "config_core")):
                top.add(node.args[0].value)
    top.add("open_data")  # read in opendata.py
    # documented in their own sections of the page
    top -= {"listener", "VAD", "microphone", "Audio"}
    shown = {code(c[0]).split(".")[0] for c in rows("docs/configuration.md", "Key")
             if not c[0].startswith("`listener.")}
    compare("top-level keys", shown, top)


def check_hotwords():
    method = func(parse("voice_loop/hotwords.py"), "load_hotword_engines")
    source = {n.args[0].value for n in ast.walk(method)
              if isinstance(n, ast.Call) and ast.unparse(n.func) == "data.get"}
    documented = {code(c[0]) for c in rows("docs/hotwords.md", "Key")}
    # the plugin manager reads `module` and `fallback_ww`; `engine` is not a configuration key
    compare("hotword entry keys", documented - {"module", "fallback_ww"}, source - {"engine"})


def enum_values(name):
    tree = parse("voice_loop/voice_loop.py")
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == name)
    return {n.value.value for n in cls.body if isinstance(n, ast.Assign)}


def check_voice_loop():
    compare("listening modes", {code(c[0]) for c in rows("docs/voice-loop.md", "Mode")},
            enum_values("ListeningMode"))
    compare("listening states", {code(c[0]) for c in rows("docs/voice-loop.md", "State")},
            enum_values("ListeningState"))


def topic(node):
    if isinstance(node, ast.Constant):
        return RENAMED.get(node.value, node.value)
    if isinstance(node, ast.Attribute) and ast.unparse(node.value) == "SpecMessage":
        return SPEC[node.attr]
    return None


def check_bus():
    tree = parse("service.py")
    handled = {topic(n.args[0]) for n in ast.walk(func(tree, "register_event_handlers"))
               if isinstance(n, ast.Call) and ast.unparse(n.func) == "self.bus.on"}
    compare("handled bus messages", section_rows("Messages that the listener handles"), handled)

    sent = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            name = ast.unparse(n.func)
            if name in ("Message", "message.forward", "message.reply") and n.args:
                sent.add(topic(n.args[0]))
        if isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) == "msg_type":
            if isinstance(n.value, ast.Constant):
                sent.add(n.value.value)
            elif isinstance(n.value, ast.JoinedStr):
                sent |= {f"recognizer_loop:{w}" for w in ("wakeupword", "stopword", "hotword")}
    sent.discard(None)
    compare("sent bus messages", section_rows("Messages that the listener sends"), sent)

    init = func(next(n for n in tree.body if isinstance(n, ast.ClassDef)
                     and n.name == "OVOSDinkumVoiceService"), "__init__")
    compare("constructor arguments", {code(c[0]) for c in rows("docs/service.md", "Argument")},
            {a.arg for a in init.args.args if a.arg != "self"})


def section_rows(title):
    text = (ROOT / "docs/service.md").read_text()
    body = text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0]
    return {code(line.strip("|").split("|")[0].strip()) for line in body.splitlines()
            if line.startswith("| `")}


def check_uploads():
    source = set()
    for n in ast.walk(parse("opendata.py")):
        if (isinstance(n, ast.Call) and n.args and isinstance(n.args[0], ast.Constant)
                and ast.unparse(n.func) in ("config.get", "_get_urls")):
            source.add(n.args[0].value)
    compare("open_data keys", {code(c[0]).split(".")[1] for c in rows("docs/recordings.md", "Key")},
            source)


def check_files():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    extras = project["optional-dependencies"]
    documented = {(code(c[0]), p) for c in rows("README.md", "Extra")
                  for p in re.findall(r"`([^`]+)`", c[1])}
    compare("extras", documented, {(e, re.split(r"[<>=~;\[ ]", d)[0])
                                   for e in ("extras", "linux") for d in extras[e]})
    if "`ovos-dinkum-listener`" not in (ROOT / "AGENTS.md").read_text() \
            or "ovos-dinkum-listener" not in project["scripts"]:
        errors.append("console script name differs")

    util = parse("_util.py")
    keys = {k.value for n in ast.walk(util) if isinstance(n, ast.Dict) for k in n.keys}
    keys |= {n.args[0].value for n in ast.walk(parse("service.py")) if isinstance(n, ast.Call)
             and ast.unparse(n.func) == "formatter.register"}
    compare("file name fields", {code(c[0]).strip("{}") for c in rows("docs/recordings.md", "Field")}, keys)


def check_script():
    tree = ast.parse((ROOT / "examples/measure_false_activations.py").read_text())
    source = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and ast.unparse(n.func) == "ap.add_argument":
            kw = {k.arg: k.value for k in n.keywords}
            if "required" in kw:
                default = "required"
            elif "default" in kw:
                value = literal(kw["default"])
                default = {"{}": "{}", "[]": "none"}.get(repr(value), str(value))
            else:
                default = "all"
            source.add((n.args[0].value, default))
    compare("options of the measurement script",
            {(code(c[0]), code(c[1])) for c in rows("docs/false-activations.md", "Option")}, source)
    setups = {e.elts[0].value for n in ast.walk(tree) if isinstance(n, ast.List) for e in n.elts
              if isinstance(e, ast.Tuple) and len(e.elts) == 3}
    compare("measurement setups",
            {code(c[0]) for c in rows("docs/false-activations.md", "Setup")}, setups)


for check in (check_configuration, check_hotwords, check_voice_loop, check_bus,
              check_uploads, check_files, check_script):
    check()

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("OK")
