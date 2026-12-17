# Folder and notebook contract

```text
MyDrive/Research_Projects/
└── <project>/
    ├── notebooks/
    │   └── <project>_All_Experiments.ipynb
    ├── source/                  # optional immutable source snapshot
    ├── docs/                    # optional protocol and manuscript
    └── results/
        └── <version>/<run-id>/
            ├── configs/
            ├── environment_manifest.json
            ├── protocol_identity.json
            ├── primary/
            ├── sensitivity/
            ├── exploratory/
            ├── smoke_not_manuscript_evidence/
            ├── progress.csv
            └── scientific_outputs.zip
```

Inside each experiment, save raw records, block-level checkpoints/markers, model files (if needed), summaries, diagnostics, logs, and PDF/PNG figures using the software's native layout. Avoid moving files out of a package's expected resume paths merely for aesthetics. Additional `tables/`, `figures/`, `models/`, or `logs/` folders can be used if supported.

## Acceptance checks
- Exactly one intended project folder (unless intentional versioned alternatives).
- Notebook exists in the project folder and opens with the observed Colab file ID.
- All outputs resolve under the same project-specific Drive directory, never just `/content`.
- Training uses the real code and preserves the prespecified scientific protocol.
- Run identity is stable across restarts; a changed protocol is not mixed with old outputs.
- Completed block records are verified before resume; interrupted blocks are rerun when needed.
- Large-run opt-in and smoke-test labeling are explicit.
- No credential or private data leakage; no sharing changes.
- Report only verified uploads and actual computed results.
