#!/usr/bin/env python3
"""Scan repository source files using Anthropic's security-guidance SECURITY_PATTERNS."""
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

from patterns import SECURITY_PATTERNS  # noqa: E402

SCAN_EXTS = (".html", ".js", ".mjs", ".cjs", ".ts", ".jsx", ".tsx", ".py", ".json", ".yml", ".yaml")
SKIP_DIRS = {".git", ".agents", "node_modules", "scratch", "originals"}


def scan_repo(root="."):
    findings = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in filenames:
            if not fname.endswith(SCAN_EXTS):
                continue
            fpath = os.path.join(dirpath, fname)
            try:
                with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
            except OSError:
                continue

            for pat in SECURITY_PATTERNS:
                if pat.get("extensions") and not fname.endswith(tuple(pat["extensions"])):
                    continue
                if pat.get("pathMatcher") and not pat["pathMatcher"](fpath.replace("\\", "/")):
                    continue
                matched = False
                if "substrings" in pat:
                    matched = any(s in content for s in pat["substrings"])
                if not matched and "regex" in pat:
                    if re.search(pat["regex"], content):
                        matched = True
                if matched:
                    findings.append((fpath, pat["ruleName"], pat["reminder"].splitlines()[0]))
    return findings


if __name__ == "__main__":
    results = scan_repo(".")
    if not results:
        print("SECURITY_SCAN: 0 pattern matches across repository.")
    else:
        print(f"SECURITY_SCAN: {len(results)} pattern match(es) found:")
        for fpath, rule, msg in results:
            print(f"  - {fpath} [{rule}]: {msg}")
