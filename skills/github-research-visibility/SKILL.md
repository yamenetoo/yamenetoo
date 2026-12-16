---
name: github-research-visibility
description: Audit and improve public GitHub research repositories for organic discoverability, accurate descriptions and topics, README navigation, academic profile and reproducibility. Use when asked to improve GitHub visibility or attract genuine stars, or to troubleshoot the corresponding GitHub CLI metadata updater.
---

# GitHub research visibility

## Scope and safeguards
- For the original portfolio, the account is `yamenetoo`. Confirm the target owner for other accounts. Re-list repositories every run; do not assume there are still 26 public repositories.
- Work only on public repositories unless the user explicitly authorizes private ones. Never change visibility, stars, followers, scientific results, mathematical claims, code or licenses as part of this workflow. Preserve existing README content and links; do not invent experimental results or publication status. Do not buy stars, automate starring, spam communities, or promise growth.
- Prefer the connected GitHub tools. Read current metadata, README contents and file SHAs before writing. Make only useful, nonduplicative edits; honor current branch protections. Verify each mutation and report actual commits and failures. Do not claim that a file or setting was changed if it was not.

## Workflow
1. Inventory repositories, current star/fork counts, descriptions, topics, README coverage, links, license and citation files, test infrastructure and publication status when evidenced.
2. Prioritize flagship projects with usable packages and reproducible demos. For the original portfolio: annstat, fuzzysample, xgamma, supgrow, seqgrow and neural-distribution-transformation. Distinguish prototypes and placeholders from implemented software.
3. Prepare concise, accurate descriptions and relevant GitHub topics. Preserve existing topics, respecting the 20-topic limit. Do not silently drop existing tags. Make descriptions explicit about prototype status when applicable.
4. Improve READMEs with clear value propositions, verified quickstart and demo links, related research links, limitations and a modest invitation to star if useful. Keep original content. Avoid repeating a section already present. Improve profile and website metadata when in scope, without changing research claims.
5. If the connector cannot update repository-level metadata, explain that limitation. The bundled `scripts/optimize_github_metadata.py` is an account-specific fallback with a 26-repository plan; audit the plan against current repositories before reusing it. It previews by default and requires `--apply` for changes. Do not execute it against another account without adapting and reviewing the plan.
6. Recommend relevant outreach channels, respecting their rules; do not post externally without authorization. Report measured stars separately from suggested goals.
7. Summarize actual changes, verified counts, skipped repositories, errors, remaining work and limitations. No guarantee of stars.

## Windows GitHub CLI setup (Arabic support)
If `winget` is unavailable, download the official Windows MSI or ZIP from https://github.com/cli/cli/releases/latest. For the original ZIP path, PowerShell:

```powershell
Expand-Archive -Path "$HOME\Downloads\gh_2.107.0_windows_amd64.zip" -DestinationPath "$HOME\GitHubCLI" -Force
$ghExe = Get-ChildItem "$HOME\GitHubCLI" -Recurse -Filter gh.exe | Select-Object -First 1
if (-not $ghExe) { throw 'gh.exe not found' }
$ghPath = $ghExe.DirectoryName
$oldPath = [Environment]::GetEnvironmentVariable('Path', 'User')
if (($oldPath -split ';') -notcontains $ghPath) {
  [Environment]::SetEnvironmentVariable('Path', ($oldPath.TrimEnd(';') + ';' + $ghPath).TrimStart(';'), 'User')
}
$env:Path += ";$ghPath"
gh --version
gh auth login --hostname github.com --web --git-protocol https
```

Adjust the ZIP filename if needed. The device activation code is displayed by `gh` in PowerShell, not sent by SMS. Enter it yourself at https://github.com/login/device and authorize the CLI. Never request or store the user's device code, password, or token. Verify with `gh auth status` and `gh api user --jq .login`; make sure the intended account is active.

After extracting this skill archive, run from its folder:

```powershell
python .\scripts\optimize_github_metadata.py
python .\scripts\optimize_github_metadata.py --apply
```

Use `py` in place of `python` if needed. Review the preview first. Apply only with the user's authorization. The fallback script is specific to the original portfolio and does not discover newly created repositories. Do not store credentials in the skill. Explain setup in Arabic when requested; leave commands unchanged.
