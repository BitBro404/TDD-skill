#!/usr/bin/env python3
"""Mapa del proyecto para agentes (estilo graphify, sin dependencias).

Genera <out>/PROJECT_MAP.md (árbol + símbolos + archivos más importados) y
<out>/project_map.json (caché incremental: solo re-analiza archivos cambiados).

Uso:
  python3 project_map.py [RAIZ] [--out DIR] [--install-hook]
"""
import argparse
import ast
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

VERSION = 2  # subir al cambiar el análisis: invalida la caché
MAX_BYTES = 512_000
MAX_SYMBOLS_MD = 15
MAX_DOC_HEADINGS = 4
SKIP_DIRS = {
    ".git", "node_modules", "target", "dist", "build", "out", ".venv", "venv",
    "__pycache__", ".mypy_cache", ".pytest_cache", ".ruff_cache", ".next",
    ".nuxt", ".cache", "coverage", "vendor", ".idea", ".vscode", "graphify-out",
}
OUTPUT_NAMES = {"PROJECT_MAP.md", "project_map.json"}

# (regex de símbolos, regex de imports) por extensión. Regex simples: shortcut,
# no ven símbolos en macros/strings; usar graphify si hace falta un grafo exacto.
_JS_SYM = re.compile(
    r"^\s*(?:export\s+(?:default\s+)?)?(?:async\s+)?"
    r"(?:function\*?\s+(\w+)|class\s+(\w+)|(?:const|let)\s+(\w+)\s*=\s*(?:async\s*)?(?:\([^)]*\)|\w+)\s*=>"
    r"|interface\s+(\w+)|type\s+(\w+)\s*=|enum\s+(\w+))", re.M)
_JS_IMP = re.compile(r"""(?:import\s[^'"]*?from\s*|import\s*\(\s*|require\s*\(\s*|import\s+)['"]([^'"]+)['"]""")
LANGS = {
    ".js": (_JS_SYM, _JS_IMP), ".jsx": (_JS_SYM, _JS_IMP), ".mjs": (_JS_SYM, _JS_IMP),
    ".cjs": (_JS_SYM, _JS_IMP), ".ts": (_JS_SYM, _JS_IMP), ".tsx": (_JS_SYM, _JS_IMP),
    ".vue": (_JS_SYM, _JS_IMP), ".svelte": (_JS_SYM, _JS_IMP),
    ".rs": (re.compile(r"^\s*(?:pub(?:\([^)]*\))?\s+)?(?:async\s+)?(?:unsafe\s+)?"
                       r"(?:fn|struct|enum|trait|type|mod)\s+(\w+)"
                       r"|^\s*impl(?:<[^>]*>)?\s+(?:[\w:]+\s+for\s+)?([\w:]+)", re.M),
            re.compile(r"^\s*(?:pub\s+)?(?:use\s+([\w:]+)|mod\s+(\w+)\s*;)", re.M)),
    ".go": (re.compile(r"^func\s+(?:\([^)]*\)\s*)?(\w+)|^type\s+(\w+)", re.M),
            re.compile(r'^\s*(?:import\s+)?(?:\w+\s+)?"([^"]+)"', re.M)),
    ".java": (re.compile(r"^\s*(?:public|private|protected|abstract|final|static|\s)*"
                         r"(?:class|interface|enum|record)\s+(\w+)", re.M),
              re.compile(r"^import\s+(?:static\s+)?([\w.]+)", re.M)),
    ".kt": (re.compile(r"^\s*(?:\w+\s+)*(?:class|interface|object|fun)\s+(\w+)", re.M),
            re.compile(r"^import\s+([\w.]+)", re.M)),
    ".cs": (re.compile(r"^\s*(?:\w+\s+)*(?:class|interface|enum|record|struct)\s+(\w+)", re.M),
            re.compile(r"^using\s+([\w.]+)\s*;", re.M)),
    ".php": (re.compile(r"^\s*(?:\w+\s+)*(?:class|interface|trait|function)\s+(\w+)", re.M),
             re.compile(r"^use\s+([\w\\]+)", re.M)),
    ".rb": (re.compile(r"^\s*(?:class|module|def)\s+([\w.:]+)", re.M),
            re.compile(r"^\s*require(?:_relative)?\s+['\"]([^'\"]+)['\"]", re.M)),
    ".sh": (re.compile(r"^\s*(?:function\s+)?(\w+)\s*\(\)\s*\{", re.M), None),
}
DOC_EXT = {".md", ".rst", ".txt"}


def nested_repos(root: Path):
    """Raíces de repos Git anidados (workspaces multi-repo)."""
    for dirpath, dirnames, _ in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        here = Path(dirpath)
        if here != root and (here / ".git").is_dir():
            dirnames[:] = []
            yield here


def list_files(root: Path):
    """Archivos del proyecto; dentro de cada repo Git respeta su .gitignore."""
    files = set()
    if (root / ".git").exists():
        try:
            res = subprocess.run(
                ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                capture_output=True, check=True)
            for rel in res.stdout.decode("utf-8", "replace").split("\0"):
                if rel and not set(Path(rel).parts) & SKIP_DIRS and (root / rel).is_file():
                    files.add(root / rel)
        except (OSError, subprocess.CalledProcessError):
            pass
    else:
        for dirpath, dirnames, filenames in os.walk(root):
            here = Path(dirpath)
            if here != root and (here / ".git").is_dir():
                dirnames[:] = []
                continue
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
            files.update(here / f for f in filenames if not f.startswith("."))
    for repo in nested_repos(root):
        files.update(list_files(repo))
    return sorted(files)


def parse_python(text):
    tree = ast.parse(text)
    syms, imps = [], []
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            methods = [n.name for n in node.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                       and not n.name.startswith("__")]
            syms.append(f"class {node.name}" + (f" ({', '.join(methods[:8])})" if methods else ""))
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            syms.append(f"def {node.name}")
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imps += [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            base = "." * node.level + (node.module or "")
            imps.append(base)
            if node.level and not node.module:  # from . import x
                imps += [base + a.name for a in node.names]
    return syms, imps


def analyse(path: Path):
    ext = path.suffix.lower()
    if ext not in LANGS and ext != ".py" and ext not in DOC_EXT:
        return [], []
    try:
        if path.stat().st_size > MAX_BYTES:
            return [], []
        text = path.read_text("utf-8")
    except (OSError, UnicodeDecodeError):
        return [], []
    if ext == ".py":
        try:
            return parse_python(text)
        except (SyntaxError, ValueError):
            return [], []
    if ext in DOC_EXT:
        text = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)  # sin bloques de código
        return [h.strip() for h in re.findall(r"^#{1,2}\s+(.+)$", text, re.M)[:MAX_DOC_HEADINGS]], []
    sym_re, imp_re = LANGS[ext]
    syms = list(dict.fromkeys(next(g for g in m if g) for m in sym_re.findall(text) if any(m))) \
        if sym_re.groups > 1 else list(dict.fromkeys(sym_re.findall(text)))
    imps = []
    if imp_re:
        for m in imp_re.findall(text):
            imps.append(next(g for g in m if g) if isinstance(m, tuple) else m)
    return syms, imps


def resolve(src: str, imp: str, known: set):
    """Resuelve un import a un archivo del proyecto (best effort)."""
    src_dir = Path(src).parent
    cands = []
    if imp.startswith("."):
        if src.endswith(".py"):
            level = len(imp) - len(imp.lstrip("."))
            base = src_dir
            for _ in range(level - 1):
                base = base.parent
            mod = imp.lstrip(".").replace(".", "/")
            cands = [base / mod]
        else:
            cands = [src_dir / imp]
    elif src.endswith(".py"):
        mod = imp.replace(".", "/")
        # desde la raíz, src/ y cada carpeta ancestro (repos anidados en workspaces)
        cands = [Path(mod), Path("src", mod)] + [a / mod for a in src_dir.parents if str(a) != "."]
    elif src.endswith(".rs"):
        parts = imp.split("::")
        if parts[0] in ("crate", "self", "super"):
            parts = parts[1:]
        for i in range(len(parts), 0, -1):
            cands.append(Path("src", *parts[:i]))
            cands.append(src_dir.joinpath(*parts[:i]))
    for c in cands:
        c = os.path.normpath(str(c))
        for suffix in ("", ".py", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".vue", ".rs",
                       "/__init__.py", "/index.ts", "/index.js", "/mod.rs"):
            if c + suffix in known:
                return c + suffix
    return None


def render_tree(entries, root_name):
    lines = [f"{root_name}/"]
    tree = {}
    for rel in sorted(entries):
        node = tree
        for part in Path(rel).parts[:-1]:
            node = node.setdefault(part + "/", {})
        node[Path(rel).name] = rel

    def walk(node, prefix):
        items = sorted(node.items(), key=lambda kv: (not isinstance(kv[1], dict), kv[0].lower()))
        for i, (name, child) in enumerate(items):
            last = i == len(items) - 1
            branch = "└── " if last else "├── "
            if isinstance(child, dict):
                lines.append(f"{prefix}{branch}{name}")
                walk(child, prefix + ("    " if last else "│   "))
            else:
                syms = entries[child]["symbols"]
                extra = ""
                if syms:
                    shown = ", ".join(syms[:MAX_SYMBOLS_MD])
                    extra = f"  — {shown}" + (f" (+{len(syms) - MAX_SYMBOLS_MD})" if len(syms) > MAX_SYMBOLS_MD else "")
                lines.append(f"{prefix}{branch}{name}{extra}")

    walk(tree, "")
    return "\n".join(lines)


def build(root: Path, out: Path):
    cache_file = out / "project_map.json"
    cache = {}
    if cache_file.exists():
        try:
            data = json.loads(cache_file.read_text("utf-8"))
            if data.get("version") == VERSION:
                cache = data.get("files", {})
        except (OSError, ValueError):
            pass

    entries, reused = {}, 0
    for path in list_files(root):
        rel = path.relative_to(root).as_posix()
        if path.name in OUTPUT_NAMES and path.parent == out:
            continue
        st = path.stat()
        old = cache.get(rel)
        if old and old["mtime"] == st.st_mtime_ns and old["size"] == st.st_size:
            entries[rel] = old
            reused += 1
            continue
        syms, imps = analyse(path)
        entries[rel] = {"mtime": st.st_mtime_ns, "size": st.st_size, "symbols": syms, "imports": imps}

    known = set(entries)
    edges = Counter()
    for rel, e in entries.items():
        for imp in e["imports"]:
            target = resolve(rel, imp, known)
            if target and target != rel:
                edges[target] += 1

    out.mkdir(parents=True, exist_ok=True)
    cache_file.write_text(json.dumps({"version": VERSION, "files": entries}, ensure_ascii=False), "utf-8")

    ext_count = Counter(Path(r).suffix.lower() or Path(r).name for r in entries)
    md = [
        "# Mapa del proyecto",
        "",
        "> Generado por `project_map.py`; no editar a mano. Regenerar tras cambios estructurales.",
        "> Consultar este mapa antes de buscar/leer archivos; leer solo los fragmentos necesarios.",
        "",
        f"- Archivos: {len(entries)} · Tipos: " + ", ".join(f"{k} {v}" for k, v in ext_count.most_common(8)),
        "",
    ]
    if edges:
        md += ["## Archivos más importados (núcleo)", ""]
        md += [f"- `{f}` ← {n}" for f, n in edges.most_common(10)]
        md.append("")
    md += ["## Árbol con símbolos", "", "```text", render_tree(entries, root.name), "```", ""]
    (out / "PROJECT_MAP.md").write_text("\n".join(md), "utf-8")
    return len(entries), reused


HOOK = """#!/bin/sh
# flujo-dev-tdd: regenera el mapa del proyecto (rápido, incremental)
python3 "{script}" "$(git rev-parse --show-toplevel)" >/dev/null 2>&1 || true
"""


def install_hooks(root: Path):
    hooks = root / ".git" / "hooks"
    if not hooks.is_dir():
        sys.exit("No es la raíz de un repositorio Git con .git/hooks.")
    for name in ("post-commit", "post-checkout", "post-merge"):
        hook = hooks / name
        if hook.exists() and "flujo-dev-tdd" not in hook.read_text("utf-8", "replace"):
            print(f"Omitido {name}: ya existe un hook propio; añade la línea manualmente.")
            continue
        hook.write_text(HOOK.format(script=Path(__file__).resolve()), "utf-8")
        hook.chmod(0o755)
        print(f"Instalado {hook}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--out", help="carpeta de salida (por defecto RAIZ/.ai)")
    ap.add_argument("--install-hook", action="store_true",
                    help="instala hooks git post-commit/checkout/merge que regeneran el mapa")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    if args.install_hook:
        install_hooks(root)
    out = Path(args.out).resolve() if args.out else root / ".ai"
    total, reused = build(root, out)
    print(f"Mapa: {out / 'PROJECT_MAP.md'} ({total} archivos, {total - reused} analizados, {reused} en caché)")


if __name__ == "__main__":
    main()
