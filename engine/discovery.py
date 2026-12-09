"""Project discovery: detect languages, frameworks, databases, auth, payments,
AI components, and infrastructure from the target tree. Read-only and offline.
"""

from __future__ import annotations

import json
import os
import re

SKIP_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "vendor", "dist", "build", "out",
    ".next", ".nuxt", ".venv", "venv", "env", "__pycache__", ".pytest_cache",
    ".tox", "coverage", ".terraform", "target", "bin", "obj",
}
MAX_FILE_BYTES = 512 * 1024
MAX_SCANNED_FILES = 20000

# Canonical technology tags -> detection rules.
# rule kinds: manifest (filename exists), manifest_dep (dependency name in a
# manifest), file_glob (relative filename match), keyword (regex in source).
MANIFEST_FILES = {
    "package.json", "requirements.txt", "pyproject.toml", "Pipfile",
    "setup.py", "setup.cfg", "go.mod", "Gemfile", "composer.json",
    "Cargo.toml", "pom.xml", "build.gradle",
}

KEYWORD_RULES = [
    ("flask", r"\bfrom flask\b|\bimport flask\b|\bFlask\(__name__\)"),
    ("django", r"\bfrom django\b|\bimport django\b|DJANGO_SETTINGS_MODULE"),
    ("fastapi", r"\bfrom fastapi\b|\bimport fastapi\b"),
    ("express", r"require\(['\"]express['\"]\)|from ['\"]express['\"]"),
    ("react", r"from ['\"]react['\"]|require\(['\"]react['\"]\)"),
    ("vue", r"from ['\"]vue['\"]|new Vue\("),
    ("stripe", r"\bstripe\b.*(api_key|apiKey|Secret)|require\(['\"]stripe['\"]\)|import stripe"),
    ("openai", r"\bfrom openai\b|\bimport openai\b|require\(['\"]openai['\"]\)"),
    ("anthropic", r"\bfrom anthropic\b|\bimport anthropic\b|@anthropic-ai/sdk"),
    ("langchain", r"\blangchain\b"),
    ("jwt", r"\bjsonwebtoken\b|\bimport jwt\b|\bPyJWT\b|\bjwt\.encode\b|\bjwt\.decode\b"),
    ("graphql", r"\bgraphql\b|\bGraphQLSchema\b|\bgql`"),
    ("websockets", r"\bsocket\.io\b|\bwebsockets\b|\bWebSocketServer\b|\bws://|\bwss://"),
    ("file-upload", r"\bmulter\b|\bwerkzeug\.datastructures\b|request\.files|FormData\(|multipart/form-data"),
    ("custom-api-providers", r"(base[_-]?url|api[_-]?endpoint|custom[_-]?provider)\s*[:=].*(os\.environ|process\.env|request\.|user[_-]?input)", ),
    ("multi-tenant", r"\btenant[_-]?id\b|\borganization[_-]?id\b|\borg[_-]?id\b.*filter|current_tenant"),
]

MANIFEST_DEP_RULES = {
    "python": ["flask", "django", "fastapi"],
    "nextjs": ["next"],
    "react": ["react", "react-dom"],
    "vue": ["vue", "nuxt"],
    "supabase": ["@supabase/supabase-js", "supabase"],
    "firebase": ["firebase", "firebase-admin", "firebase-functions"],
    "postgresql": ["psycopg2", "psycopg2-binary", "pg", "postgres"],
    "mysql": ["mysql", "mysql2", "PyMySQL", "mysql-connector-python"],
    "mongodb": ["pymongo", "mongoose", "mongodb"],
    "redis": ["redis", "ioredis"],
    "stripe": ["stripe"],
    "openai": ["openai"],
    "anthropic": ["anthropic", "@anthropic-ai/sdk"],
    "langchain": ["langchain", "langchain-core"],
    "jwt": ["PyJWT", "jsonwebtoken", "python-jose"],
    "graphql": ["graphql", "graphql-core", "@graphql-tools/schema", "apollo-server"],
    "websockets": ["socket.io", "ws", "websockets"],
}

FILE_GLOB_RULES = {
    "nextjs": ["next.config.js", "next.config.mjs", "next.config.ts"],
    "docker": ["Dockerfile", "dockerfile", "docker-compose.yml", "docker-compose.yaml", "compose.yml", "compose.yaml"],
    "kubernetes": ["kubernetes.yaml", "k8s.yaml", "deployment.yaml"],
    "github-actions": [".github/workflows"],
    "terraform": ["main.tf", "variables.tf", "terraform.tf"],
    "vercel": ["vercel.json"],
    "firebase": ["firebase.json", ".firebaserc"],
    "supabase": ["supabase/config.toml"],
}

EXTENSION_LANGUAGES = {
    ".py": "python", ".js": "javascript", ".jsx": "javascript",
    ".ts": "typescript", ".tsx": "typescript", ".mjs": "javascript",
    ".go": "go", ".rb": "ruby", ".php": "php", ".java": "java",
}


def _iter_files(target):
    count = 0
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            count += 1
            if count > MAX_SCANNED_FILES:
                return
            yield os.path.join(root, name)


def _read_text(path):
    try:
        if os.path.getsize(path) > MAX_FILE_BYTES:
            return ""
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return ""


def _manifest_deps(text, filename):
    """Extract dependency names from a manifest, best-effort."""
    deps = set()
    if filename == "package.json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return deps
        for section in ("dependencies", "devDependencies", "peerDependencies"):
            deps.update((data.get(section) or {}).keys())
    else:
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            name = re.split(r"[=<>~!\[;\s]", line, 1)[0].strip()
            if name and not name.startswith("-"):
                deps.add(name)
    return deps


def discover(target, live_url=None):
    """Build a discovery profile for the project at `target` (read-only)."""
    target = os.path.abspath(target)
    signals = {}
    manifests = []
    deps_seen = set()
    files_scanned = 0
    languages = set()

    def add(tech, evidence):
        signals.setdefault(tech, [])
        if evidence and evidence not in signals[tech] and len(signals[tech]) < 5:
            signals[tech].append(evidence)

    for path in _iter_files(target):
        files_scanned += 1
        rel = os.path.relpath(path, target).replace(os.sep, "/")
        base = os.path.basename(path)
        ext = os.path.splitext(base)[1].lower()
        if ext in EXTENSION_LANGUAGES:
            add(EXTENSION_LANGUAGES[ext], rel)
            languages.add(EXTENSION_LANGUAGES[ext])

        for tech, pats in FILE_GLOB_RULES.items():
            for pat in pats:
                if rel == pat or base == pat or rel.startswith(pat.rstrip("/") + "/"):
                    add(tech, rel)

        text = ""
        if base in MANIFEST_FILES:
            text = _read_text(path)
            manifests.append(rel)
            deps_seen |= _manifest_deps(text, base)
        elif ext in EXTENSION_LANGUAGES or base.endswith((".yml", ".yaml", ".toml", ".cfg", ".ini")):
            text = _read_text(path)

        if text:
            for tech, pattern in KEYWORD_RULES:
                if re.search(pattern, text, re.IGNORECASE):
                    add(tech, rel)

    for tech, names in MANIFEST_DEP_RULES.items():
        for dep in names:
            if dep in deps_seen:
                add(tech, "manifest dependency: %s" % dep)
    if "nextjs" in signals:
        add("react", "next.config present")
    if signals.get("supabase"):
        add("supabase-auth", "supabase detected")
    if signals.get("firebase"):
        add("firebase-auth", "firebase detected")
    if signals.get("stripe"):
        add("payments", "stripe detected")
    for ai in ("openai", "anthropic", "langchain"):
        if ai in signals:
            add("llm", "%s detected" % ai)
            break
    if signals.get("graphql"):
        add("api", "graphql detected")
    if files_scanned:
        add("web", "source tree scanned")

    technologies = sorted(signals)
    return {
        "target": target,
        "live_url": live_url,
        "files_scanned": files_scanned,
        "manifests": sorted(manifests),
        "technologies": technologies,
        "signals": {t: signals[t] for t in technologies},
    }
