<div align="center">

# GitHub Research Visibility

### Make good research easier to discover, evaluate, reproduce, and cite.

**An AI agent skill and GitHub CLI companion for academic researchers, scientific software developers, and open-source maintainers.**

![Agent skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6750A4?style=flat-square)
![Python 3](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![GitHub CLI](https://img.shields.io/badge/GitHub-CLI-181717?style=flat-square&logo=github)
![Preview first](https://img.shields.io/badge/Mode-Preview%20first-238636?style=flat-square)
![Research focus](https://img.shields.io/badge/Focus-Research%20software-0969DA?style=flat-square)

[**Get started**](#quick-start) · [**Agent skill**](SKILL.md) · [**Python script**](scripts/optimize_github_metadata.py) · [**العربية**](#دليل-الاستخدام-بالعربية)

</div>

---

## Why this skill?

A valuable scientific method can remain unnoticed when its repository has an empty description, obscure keywords, no clear entry point, or difficult-to-find experiments.

**GitHub Research Visibility** combines an evidence-based repository audit with practical documentation and metadata improvements. It helps people find your software for the right reasons: useful methods, transparent limitations, reproducible examples, and clear research context.

> The goal is genuine adoption and organic stars — not artificial popularity, paid stars, automated starring, or unsolicited promotion.

## What you can do

| Capability | What it improves |
| :--- | :--- |
| **Portfolio audit** | Public repositories, current stars and forks, descriptions, topics, README coverage, tests and citation infrastructure |
| **Discovery metadata** | Accurate, concise descriptions and relevant GitHub topics |
| **README navigation** | Quickstarts, demos, research limitations and connections between related packages |
| **Academic profile** | Clear presentation of research areas and flagship software |
| **Website discoverability** | Page titles, search descriptions and social preview metadata when in scope |
| **Research reproducibility** | Visibility of existing experiments, datasets, tests, citations and documentation |
| **Organic outreach** | Relevant communities and promotion ideas that respect their rules |
| **Safe verification** | Preview changes, preserve existing content, verify commits and metadata, report blockers |

The agent skill describes the complete workflow; the bundled Python script performs **repository descriptions and topics only**. It is not a README generator or a star-creation bot.

## How it works

```mermaid
flowchart TD
    A["Inventory public repositories"] --> B["Audit evidence and existing documentation"]
    B --> C["Prioritize useful research packages"]
    C --> D["Plan accurate descriptions and topics"]
    C --> E["Improve README navigation"]
    D --> F{"Metadata editing available?"}
    F -->|Yes| G["Apply authorized changes"]
    F -->|No| H["Preview GitHub CLI fallback"]
    H --> I["Review and explicitly apply"]
    E --> J["Verify changes and report results"]
    G --> J
    I --> J
    J --> K["Recommend relevant organic outreach"]
```

## Quick start

### Option A — Use as an agent skill

Open [**SKILL.md**](SKILL.md) to review the instructions. Import the skill folder into a compatible agent environment that supports custom skills, if available, or attach the instructions and script to a ChatGPT project and ask the assistant to follow them.

Example prompts:

> Audit my public GitHub repositories and propose improvements to their search visibility. Do not edit anything until I approve the plan.

> Improve the READMEs of my public research packages. Preserve all scientific content and existing links, and verify every commit.

> Prepare accurate repository descriptions and topics for my portfolio. Report unavailable metadata-editing capabilities rather than claiming success.

Saving the files on GitHub does not automatically install the skill in ChatGPT. Availability and import methods depend on the agent environment and account.

### Option B — Run the GitHub CLI metadata updater

**Requirements:** Python 3, Git, GitHub CLI (`gh`) and an authenticated GitHub account authorized to edit the target repositories.

Install GitHub CLI from the [official download page](https://cli.github.com/) or [official releases](https://github.com/cli/cli/releases/latest).

```bash
git clone https://github.com/yamenetoo/yamenetoo.git
cd yamenetoo/skills/github-research-visibility
gh auth login --hostname github.com --web --git-protocol https
gh auth status
gh api user --jq .login
```

Confirm the intended account before proceeding.

**1. Preview — no writes**

```bash
python scripts/optimize_github_metadata.py
```

The preview displays the bundled descriptions and proposed topic keywords. It does not retrieve live metadata, so review the plan against the current repositories before applying it.

**2. Apply — only after reviewing the plan**

```bash
python scripts/optimize_github_metadata.py --apply
```

On Windows, replace `python` with `py` if necessary.

The script checks each repository's visibility, skips non-public repositories, retains existing topic tags, adds relevant tags within the 20-topic limit, updates the description if required, then reads the metadata again to verify the changes.

The final output reports verified, skipped and failed repositories. A second run with unchanged metadata should not require additional edits.

> [!IMPORTANT]
> This script contains a curated, account-specific plan for **26 repositories belonging to `yamenetoo`**. It does not automatically discover new repositories. Before using it for another account, adapt the owner and project mapping and review every proposed change. The agent workflow itself calls for a fresh inventory on every audit.

## Example metadata

Representative entries from the bundled plan:

| Project | Discoverability focus | Example topics |
| :--- | :--- | :--- |
| [annstat](https://github.com/yamenetoo/Artificial-Neural-Network-Analysis-Using-Statistical-Approaches) | Statistical neural network inference and compression | `pytorch` · `bootstrap` · `model-pruning` |
| [fuzzysample](https://github.com/yamenetoo/fuzzysample) | Fuzzy numbers and statistical inference | `fuzzy-logic` · `statistics` · `scientific-computing` |
| [xgamma](https://github.com/yamenetoo/xgamma) | Probability distributions, fitting and simulation | `scipy` · `rstats` · `probability-distributions` |
| [supgrow](https://github.com/yamenetoo/sup-score-growth) | Sup-score tests for neural network growth | `score-test` · `hypothesis-testing` · `neural-architecture-search` |
| [seqgrow](https://github.com/yamenetoo/seqgrow) | Sequential testing and online FDR control | `online-fdr` · `false-discovery-rate` |
| [sbmmod](https://github.com/yamenetoo/sbmmod) | Statistical discovery of C++ code modules | `stochastic-block-model` · `cpp` · `graph-theory` |

These are proposed metadata examples, not evidence of current search ranking, popularity, or publication status.

## Safety and scientific integrity

| Preserved | Changed only within authorized scope |
| :--- | :--- |
| Scientific source code, equations and experimental results | README navigation and explanatory documentation |
| Existing stars, forks and followers | Repository descriptions |
| Private repository content and repository visibility | Relevant public repository topics |
| Existing licenses and research claims | Academic profile and website metadata |

- Never expose access tokens, passwords or device activation codes.
- Never fabricate publications, test results, citations or benchmarks.
- Clearly identify prototypes and placeholders.
- Respect branch protections and community promotion rules.
- Do not silently remove existing topics or duplicate README sections.
- Verify changes and distinguish successful operations from failures.

## Measure what matters

Organic adoption is a long-term outcome. Track meaningful indicators rather than targeting an arbitrary star count.

| Metric | Why it matters |
| :--- | :--- |
| Stars and forks | Interest and potential reuse |
| Unique visitors and clones | Discovery and evaluation, where GitHub traffic data is available |
| Issues and pull requests | Community engagement and contributions |
| Reproducible examples and test outcomes | Practical research usability |
| Citations and software mentions | Academic impact |

The skill does not include scheduled monitoring or a live analytics dashboard, and it cannot guarantee star growth.

## Troubleshooting

| Issue | What to do |
| :--- | :--- |
| `winget` is not recognized | Install GitHub CLI using the official Windows MSI, or extract its ZIP and add the folder containing `gh.exe` to PATH. |
| `gh` is not recognized | Reopen the terminal after installation and run `gh --version`. |
| GitHub asks for a device code | Copy the code shown by GitHub CLI in the terminal to [github.com/login/device](https://github.com/login/device). It is not delivered by SMS. |
| Authentication failed | Run `gh auth status` and authenticate the correct account. |
| Repository skipped | Check visibility. The updater intentionally excludes non-public repositories. |
| Metadata verification failed | Inspect the reported error, check repository permissions and current settings, then review before retrying. |
| Python not recognized | On Windows, try `py --version` and use `py` instead of `python`. |

For full Windows ZIP installation instructions, see [SKILL.md](SKILL.md).

## Repository layout

```text
github-research-visibility/
├── README.md
├── SKILL.md
└── scripts/
    └── optimize_github_metadata.py
```

## دليل الاستخدام بالعربية

<div dir="rtl">

مهارة لتحسين ظهور المشاريع البحثية على GitHub، وإعداد أوصاف دقيقة وكلمات مفتاحية مناسبة، وتحسين التوثيق وقابلية إعادة إنتاج الأبحاث، بهدف جذب مستخدمين ومساهمين حقيقيين دون شراء النجوم أو استخدام حسابات آلية.

ابدأ بتثبيت GitHub CLI من الموقع الرسمي. سجّل الدخول من خلال الطرفية، ثم تأكد من الحساب النشط. شغّل السكربت أولاً للمعاينة دون تعديل أي شيء، وبعد مراجعة الأوصاف والكلمات المفتاحية نفّذ الأمر مع خيار التطبيق.

</div>

```powershell
gh auth login --hostname github.com --web --git-protocol https
gh auth status
gh api user --jq .login

python .\scripts\optimize_github_metadata.py
python .\scripts\optimize_github_metadata.py --apply
```

<div dir="rtl">

رمز تفعيل الجهاز يظهر في PowerShell وليس في رسالة هاتفية. أدخله بنفسك في صفحة GitHub الرسمية ولا تشاركه مع الآخرين. السكربت مخصص للمستودعات العامة المحددة في حساب `yamenetoo`، ويحافظ على الأكواد العلمية والنتائج والنجوم الموجودة.

</div>

---

## Feedback and contributions

Suggestions for more accurate metadata, clearer documentation, reproducible examples and safer automation are welcome. Use [GitHub Issues](https://github.com/yamenetoo/yamenetoo/issues) if enabled, and include the relevant repository and a reproducible description of the issue. Never include credentials.

<div align="center">

**Research first. Visibility through usefulness.**

Maintained in the research portfolio of **Mohamad Yamen Al-Mohamad**.

[GitHub profile](https://github.com/yamenetoo) · [Academic website](https://yamenetoo.github.io/)

If this skill helps your research software become easier to discover, consider sharing it with another researcher.

</div>
