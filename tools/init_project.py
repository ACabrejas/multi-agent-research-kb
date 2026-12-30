"""Initialize MCP configs and register the local Basic Memory project for a cloned workspace."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{1,62}$")


def default_bm_bin(name: str) -> Path:
    exe = f"{name}.exe" if os.name == "nt" else name
    return Path.home() / ".local" / "bin" / exe


def write_codex_toml(path: Path, bm_path: str, project: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    toml = (
        "[mcp_servers.basic-memory]\n"
        f"command = '{bm_path}'\n"
        f'args = ["mcp","--project","{project}"]\n'
        "startup_timeout_sec = 120\n"
        "tool_timeout_sec = 120\n\n"
        "[mcp_servers.basic-memory.env]\n"
        'BASIC_MEMORY_DATABASE_BACKEND = "sqlite"\n'
        'BASIC_MEMORY_SEMANTIC_EMBEDDING_PROVIDER = "fastembed"\n'
        'BASIC_MEMORY_SEMANTIC_EMBEDDING_MODEL = "bge-small-en-v1.5"\n'
        'BASIC_MEMORY_CLOUD_MODE = "false"\n'
        'HF_HUB_DISABLE_TELEMETRY = "1"\n'
        'PYTHONUTF8 = "1"\n'
    )
    path.write_text(toml, encoding="utf-8")


def write_mcp_json(path: Path, bm_path: str, project: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "mcpServers": {
            "basic-memory": {
                "command": bm_path,
                "args": ["mcp", "--project", project],
                "env": {
                    "BASIC_MEMORY_DATABASE_BACKEND": "sqlite",
                    "BASIC_MEMORY_SEMANTIC_EMBEDDING_PROVIDER": "fastembed",
                    "BASIC_MEMORY_SEMANTIC_EMBEDDING_MODEL": "bge-small-en-v1.5",
                    "BASIC_MEMORY_CLOUD_MODE": "false",
                    "HF_HUB_DISABLE_TELEMETRY": "1",
                    "PYTHONUTF8": "1",
                },
            }
        }
    }
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project", required=True, help="Lowercase Basic Memory project slug (e.g. my-research-kb)")
    p.add_argument("--bm-bin", help="Override path to basic-memory executable")
    p.add_argument("--skip-bm-register", action="store_true", help="Write config files without calling bm project add")
    args = p.parse_args()

    slug = args.project.strip()
    if not SLUG_RE.match(slug):
        sys.exit("Invalid --project slug: use 2-63 lowercase letters, digits, hyphens, or underscores.")

    bm_mcp = Path(args.bm_bin) if args.bm_bin else default_bm_bin("basic-memory")
    bm_cli = default_bm_bin("bm")
    bm_str = str(bm_mcp)

    write_codex_toml(ROOT / ".codex/config.toml", bm_str, slug)
    write_mcp_json(ROOT / ".agents/mcp_config.json", bm_str, slug)
    write_mcp_json(ROOT / ".agents/plugins/research-kb/mcp_config.json", bm_str, slug)

    plugin_path = ROOT / ".agents/plugins/research-kb/plugin.json"
    plugin_path.parent.mkdir(parents=True, exist_ok=True)
    plugin_path.write_text(
        json.dumps(
            {
                "$schema": "https://antigravity.google/schemas/v1/plugin.json",
                "name": "research-kb",
                "description": f"Local Basic Memory search and notes for the {slug} project.",
                "version": "1.0.0",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    skill_path = ROOT / ".agents/skills/research-kb/SKILL.md"
    if skill_path.exists():
        text = skill_path.read_text(encoding="utf-8")
        skill_path.write_text(text.replace("research-kb-template", slug), encoding="utf-8")

    if not args.skip_bm_register and bm_cli.exists():
        kb_dir = str((ROOT / "kb").resolve())
        subprocess.run([str(bm_cli), "project", "add", slug, kb_dir], check=False)
        subprocess.run([str(bm_cli), "reindex", "-p", slug], check=False)

    print(json.dumps({"ok": True, "project": slug, "basic_memory_bin": bm_str, "kb_dir": str(ROOT / "kb")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
