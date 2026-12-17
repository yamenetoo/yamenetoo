"""Reusable path and protocol identity helpers. Copy into a project notebook or import.
Mount Google Drive before calling project_paths. No network or authentication here.
"""
from pathlib import Path
import hashlib
import json
import os
import re
import tempfile


def _segment(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', value):
        raise ValueError(f'Unsafe directory segment: {value!r}')
    return value


def project_paths(project, version, run_id='main', drive_root='/content/drive/MyDrive'):
    root = Path(drive_root)
    if not root.is_dir():
        raise RuntimeError('Mount Google Drive first; do not fall back to ephemeral storage.')
    project_dir = root / 'Research_Projects' / _segment(project)
    paths = {k: project_dir / k for k in ('notebooks', 'source', 'docs', 'results')}
    paths['project'] = project_dir
    paths['run'] = paths['results'] / _segment(version) / _segment(run_id)
    for path in paths.values():
        path.mkdir(parents=True, exist_ok=True)
    return paths


def ensure_protocol_identity(run_dir, protocol):
    """Single-writer helper; never use concurrent sessions on the same run directory."""
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    canonical = json.dumps(protocol, sort_keys=True, separators=(',', ':'), allow_nan=False)
    identity = {'sha256': hashlib.sha256(canonical.encode()).hexdigest(), 'protocol': json.loads(canonical)}
    target = run_dir / 'protocol_identity.json'
    if target.exists():
        if json.loads(target.read_text(encoding='utf-8')) != identity:
            raise RuntimeError('Protocol mismatch: choose a different run ID.')
        return identity
    fd, temp = tempfile.mkstemp(prefix='.protocol-', dir=run_dir)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(identity, f, indent=2, sort_keys=True)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp, target)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)
    return identity
