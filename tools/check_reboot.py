import ast, os, re, glob, sys, textwrap

GAME = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "game")
rpy = sorted(glob.glob(os.path.join(GAME, "*.rpy")))
new = [f for f in rpy if os.path.basename(f).startswith("reboot_")]
print("=== 新脚本文件 ===")
for f in new:
    print(" ", os.path.basename(f), sum(1 for _ in open(f, encoding="utf-8")), "行")

labels = set()
jumps = []
images = set()
scene_refs = []
sound_refs = []
py_errors = []
label_indent_errors = []

for f in new:
    lines = open(f, encoding="utf-8").read().splitlines()
    in_py = False
    py_block = []
    py_indent = 0
    for i, line in enumerate(lines, 1):
        m = re.match(r'^(\s*)label\s+([A-Za-z_][\w]*)\s*:', line)
        if m:
            if m.group(1):
                label_indent_errors.append((os.path.basename(f), i, line.strip()))
            labels.add(m.group(2))
        for j in re.finditer(r'(?<![\w.])(?:jump|call)\s+(?!screen\b)([A-Za-z_][\w]*)', line):
            jumps.append((os.path.basename(f), i, j.group(1)))
        for j in re.finditer(r'Jump\("([^"]+)"\)', line):
            jumps.append((os.path.basename(f), i, j.group(1)))
        m = re.match(r'^image\s+([A-Za-z_][\w\s]*?)\s*=', line)
        if m:
            images.add(m.group(1).strip())
        m2 = re.match(r'^\s*(scene|show)\s+([A-Za-z_][\w]*(?:\s+[A-Za-z_][\w]*)?)', line)
        if m2:
            kind, ref = m2.group(1), m2.group(2).strip()
            parts = ref.split()
            if kind == "scene":
                ref = parts[0]
            elif len(parts) > 1 and parts[1] in ("with", "at"):
                ref = parts[0]
            scene_refs.append((os.path.basename(f), i, ref))
        for j in re.finditer(r'"([^"]+\.(?:mp3|ogg|wav))"', line):
            sound_refs.append((os.path.basename(f), i, j.group(1)))

        if re.match(r'^\s*(?:init\s+python|python)\s*:\s*$', line):
            in_py = True
            py_indent = len(m.group(1)) if (m := re.match(r'^(\s*)', line)) else 0
            py_block = []
            continue
        if in_py:
            if line.strip() and len(line) - len(line.lstrip()) > py_indent:
                py_block.append(line[py_indent:])
            else:
                code = textwrap.dedent("\n".join(py_block))
                try:
                    ast.parse(code)
                except SyntaxError as e:
                    py_errors.append((os.path.basename(f), i, str(e), code[:120]))
                in_py = False
                py_block = []
        if line.lstrip().startswith("$ "):
            stmt = line.lstrip()[2:]
            try:
                ast.parse(stmt)
            except SyntaxError as e:
                py_errors.append((os.path.basename(f), i, str(e), stmt[:120]))
    if in_py and py_block:
        try:
            ast.parse(textwrap.dedent("\n".join(py_block)))
        except SyntaxError as e:
            py_errors.append((os.path.basename(f), len(lines), str(e), ""))

print("\n=== 标签总数 ===", len(labels))
missing = [(f, i, t) for f, i, t in jumps if t not in labels]
print("=== 缺失跳转目标 ===", len(missing))
for x in missing: print(" ", x)

print("\n=== python 语法错误 ===", len(py_errors))
for x in py_errors: print(" ", x)

print("\n=== 缩进嵌套 label ===", len(label_indent_errors))
for x in label_indent_errors: print(" ", x)

unknown_scene = []
for f, i, ref in scene_refs:
    first = ref.split()[0]
    if first in ("screen", "black", " None"): continue
    if ref not in images and ref != 'black':
        unknown_scene.append((f, i, ref))
print("\n=== 未定义的 scene/show 主名 ===", len(unknown_scene))
for x in unknown_scene: print(" ", x)

absent_audio = [(f, i, s) for f, i, s in sound_refs if not os.path.exists(os.path.join(GAME, "audio", s))]
missing_audio = [x for x in absent_audio if not x[2].startswith("ui/")]
optional_audio = [x for x in absent_audio if x[2].startswith("ui/")]
print("\n=== 缺失音频（致命） ===", len(missing_audio))
for x in missing_audio: print(" ", x)
print("=== 缺失 UI 音效（可选，降级静音） ===", len(optional_audio))
for x in optional_audio: print(" ", x)

img_missing = []
for f in rpy:
    for line in open(f, encoding="utf-8"):
        for m in re.finditer(r'"([^"]+\.(?:webp|jpg|png))"', line):
            p = m.group(1)
            if "[prefix_]" in p:
                continue
            if not os.path.exists(os.path.join(GAME, "images", p)) and not os.path.exists(os.path.join(GAME, p)):
                img_missing.append((os.path.basename(f), p))
print("\n=== 缺失图片文件 ===", len(set(img_missing)))
for x in sorted(set(img_missing)): print(" ", x)

errors = len(missing) + len(py_errors) + len(label_indent_errors) + len(unknown_scene) + len(missing_audio) + len(set(img_missing))
sys.exit(1 if errors else 0)
