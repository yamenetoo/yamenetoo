---
name: drive-colab-research-projects
description: Organize each research software project in its own Google Drive folder, create or update a project-specific Google Colab notebook, and persist experiments, checkpoints, tables, plots, and reproducibility records to Drive. Use for requests involving Colab, research simulations, GitHub experiment runners, or saving experimental results to Google Drive.
---

# Drive and Colab research projects

## Required outcome
For every requested project, create or reuse a distinct folder in My Drive, put its runnable `.ipynb` notebook in that folder (under `notebooks/`), and configure the notebook to persist experimental outputs in that same project's `results/` tree. Use `Research_Projects` as the default parent unless the user specifies another location. Keep different projects and protocol versions separate. Do not scatter notebooks across the Drive root.

## Procedure
1. Identify the exact project, repository, version/commit, and experiment protocol from the user's sources. Inspect the package API, CLI, configuration and existing notebook. Do not invent supported commands, GPU support, or scientific results. Ask only if an essential identifier cannot be recovered.
2. Confirm writable Google Drive access. List My Drive and the intended parent before creating folders. Reuse an unambiguous exact existing folder, never silently merge ambiguous same-name folders, and preserve access permissions. Create missing directories according to `references/layout.md`. If Drive is disconnected, prepare local files and explain the remaining connection step; do not claim a Drive upload.
3. Create a valid nbformat v4 notebook with an explanatory first cell, installation and environment checks, a small smoke test clearly separated from scientific outputs, a plan showing the full run size, explicit opt-in for large jobs, the actual experiments, analysis, publication-ready figures, and a progress/export section. Use real project commands and tested configuration. Prefer an immutable commit or verified source snapshot; for a private repository use an embedded or Drive-stored authorized snapshot or user-managed Colab secrets, never embed credentials. Do not publish private code or change permissions.
4. Mount Drive in the notebook (`drive.mount('/content/drive')`) and define the absolute project directory and run directory before training. Use `scripts/drive_paths.py` or equivalent verified code; set the actual project slug, version and stable run ID. Keep outputs below the same project folder. Use a new run ID for changed protocol or incompatible environment. Do not overwrite or migrate prior results without explicit authorization. Never put secrets into notebooks, logs, manifests, archives or results.
5. Save results during the experiment, at least at each completed independent run/block, not only in the final cell. Write an atomic completion marker only after validating required files; on resume verify protocol identity and completed artifacts before skipping blocks. If the project does not support resumable training, disclose the restart granularity and use independent units where scientifically valid. Do not simulate progress or silently skip failed fits. Keep test outcomes out of architecture selection. Avoid running two workers against the same output directory without a supported locking scheme.
6. Record configuration, random seeds, dependency versions, hardware/device, source commit or archive hash, failure status, and completion counts. Use CPU or GPU only when supported by the actual software. Separate smoke checks, primary experiments, exploratory comparisons and sensitivity runs. Report planned vs completed experiments independently. Do not claim that Colab jobs run continuously after a session disconnect.
7. Validate notebook JSON/schema, compile ordinary Python cells, check file references and CLI arguments against the source, and run a minimal local smoke test if feasible. Explicitly label checks that could not be performed, particularly Colab runtime execution. For large experiments, leave the explicit run gate disabled until the researcher opts in.
8. Upload the notebook into the verified Drive project `notebooks/` directory, with optional source snapshot under `source/`. Read back the directory and use the exact returned file ID to link to Colab: `https://colab.research.google.com/drive/<verified-file-id>`. Return the verified project folder link if available. If no connector supports creation, use a local notebook and clear upload instructions instead. For changes to an existing notebook, preserve its original unless an authorized in-place operation is supported; otherwise create a clearly versioned copy.
9. In the final response give the notebook link, Drive folder, persistent output path, experiment count and run instructions, actual verification status, and any remaining blockers. A notebook being saved is not evidence that experiments have run. If asked to collect outputs after execution, inspect the actual Drive results before writing findings.

## Defaults
- Parent: `MyDrive/Research_Projects/`
- Project slug: stable name from repository/package; preserve existing agreed slug.
- Notebook: `<project>_All_Experiments.ipynb` (versioned if another already exists).
- Outputs: `results/<version>/<run-id>/` with separate experiment directories.
- No new public sharing, no deletion, no overwrite of earlier scientific results.

See `references/layout.md` for the expected folder structure and acceptance checks. The companion Python helper is a template for stable paths and protocol identity, not a substitute for project-specific checkpoints or experiment implementations.
