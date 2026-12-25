---
name: security-guidance
description: >-
  Security review and pattern-scanning skill from anthropics/claude-plugins-official.
  Use when editing code or auditing the repository for XSS, injection, unsafe DOM
  sinks, weak crypto, hardcoded secrets, or missing web security headers.
---

# Security Guidance (anthropics/claude-code)

Three-layer security discipline adapted for this workspace:

## Layer 1: Automated Pattern Scan
Run the bundled Anthropic `patterns.py` scanner against workspace source files:
```powershell
python .\.agents\skills\security-guidance\scripts\scan_security.py
```

## Layer 2: Web & Frontend Security Checklist
1. **DOM XSS Sinks**: Avoid `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write` with untrusted/dynamic input. Prefer `textContent` or safe DOM creation.
2. **Dynamic Code Execution**: Never use `eval()`, `new Function()`, or string arguments to `setTimeout`/`setInterval`.
3. **External Links**: Every `target="_blank"` anchor should include `rel="noopener noreferrer"`.
4. **Security Headers (`vercel.json`)**: Verify `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `X-Frame-Options` / `frame-ancestors`, `Referrer-Policy`, and `Permissions-Policy`.
5. **Secrets & Keys**: Never commit API keys, tokens, or private keys.

## Layer 3: Pre-Commit Diff Review
Review `git diff` before committing to ensure no new vulnerabilities or secrets were introduced.
