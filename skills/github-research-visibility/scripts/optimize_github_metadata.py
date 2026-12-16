#!/usr/bin/env python3
"""Preview or apply repository descriptions and topics for yamenetoo.
Requires GitHub CLI (gh), Python 3, and an authenticated GitHub account.
Dry-run by default; --apply changes public repository metadata only.
Existing topics are preserved. No files, stars, or visibility are changed.
"""
import argparse
import json
import shutil
import subprocess
import sys

OWNER = 'yamenetoo'
# Repository: (description, relevant new topics)
PROJECTS = {
    'Statistical-Repository': ('R and Python research software for probability distributions, reliability, bootstrap inference, fuzzy statistics and statistical quality control.', 'statistics probability-distributions statistical-inference rstats python bootstrap reliability quality-control'),
    'Fast-Face-tracking': ('Python research toolkit for video face detection, classification and synthetic-video evaluation, with reproducible simulation experiments.', 'computer-vision face-detection opencv video-processing python simulation research-software'),
    'RremoteSensing': ('Python remote sensing tools for Google Earth Engine, Sentinel-2, Dynamic World, land-cover change and spectral library processing.', 'remote-sensing google-earth-engine sentinel-2 gis land-cover geospatial python spectral-library'),
    'Artificial-Neural-Network-Analysis-Using-Statistical-Approaches': ('annstat: statistical inference, bootstrap neuron significance testing, pruning and compression of trained neural networks in Python and PyTorch.', 'annstat python pytorch deep-learning neural-networks statistics bootstrap hypothesis-testing model-pruning model-compression statistical-inference research-software'),
    'Model-Pruning-': ('Placeholder for neural network pruning research; links to available statistical pruning implementations.', 'neural-networks model-pruning research'),
    'AEMT-OSCP': ('Research prototype materials for evolutionary C++ modularization, dependency analysis and execution-time estimation.', 'cpp llvm software-modularization static-analysis evolutionary-algorithms parallel-computing research'),
    'currency-calculator': ('Arabic web calculator for Syrian pound currency conversion and arithmetic, with progressive web app resources.', 'arabic currency-converter syrian-pound javascript progressive-web-app calculator'),
    'medsent': ('Research prototype components for sentiment analysis of medication reviews using machine learning, neural networks and language models.', 'sentiment-analysis natural-language-processing medical-nlp python machine-learning text-classification research'),
    'Sismic-V1': ('Python scripts for USGS earthquake catalogues, magnitude completeness and Gutenberg–Richter b-value estimation.', 'seismology earthquake usgs python statistical-analysis geophysics'),
    'SRF_S2': ('Python research tools for Sentinel-2 multispectral spectral response functions, interpolation and effective wavelengths.', 'sentinel-2 remote-sensing spectral-response multispectral python earth-observation'),
    'Attention-Based-Multi-Asset-Forecasting-with-News-Driven-Criteria': ('Research prototype components for news-driven multi-asset forecasting with FinBERT, temporal fusion transformers and attention.', 'time-series forecasting finbert temporal-fusion-transformer financial-news machine-learning python research'),
    'CodeAnalyzer': ('Python research utilities for scanning C++ class definitions and experimenting with execution-time measurement.', 'cpp static-analysis source-code-analysis python benchmarking research'),
    'LaTeX2Word': ('Placeholder for a LaTeX-to-Word conversion project; links to existing manuscript templates.', 'latex microsoft-word document-conversion'),
    'seqgrow': ('Sequential hypothesis testing for constructive neural network growth using sample-split tests and online false discovery rate control.', 'neural-networks online-fdr false-discovery-rate hypothesis-testing deep-learning statistics pytorch research-software'),
    'yamenetoo.github.io': ('Academic research portfolio of Mohamad Yamen Al-Mohamad: statistics, machine learning and scientific software in Python and R.', 'academic-website github-pages research-portfolio statistics machine-learning research-software'),
    'fractional-delayed-fault-model': ('Stochastic fractional delayed impulsive model of interacting earthquake faults, particle-filter inference and simulation validation.', 'fractional-calculus stochastic-processes seismology particle-filter earthquake statistical-inference python research-software'),
    'yamenetoo': ('Academic profile of Mohamad Yamen Al-Mohamad: mathematical statistics, statistical machine learning and research software.', 'github-profile statistics machine-learning research-software scientific-computing'),
    'nuclear-mass-peel-cqr': ('Peel-CQR research code for calibrated nuclear mass prediction intervals under extrapolation, with temporal validation notebooks.', 'conformal-prediction quantile-regression uncertainty-quantification nuclear-physics extrapolation machine-learning research-software'),
    'fst-architecture-selection': ('Simulation code for growing and pruning neural networks by fixed-sequence testing with family-wise error control.', 'neural-architecture-search hypothesis-testing family-wise-error-rate model-pruning neural-networks statistics pytorch'),
    'sup-score-growth': ('supgrow: multiplier-bootstrap sup-score tests for deciding when and where to add neural network hidden units.', 'neural-architecture-search score-test bootstrap hypothesis-testing neural-networks pytorch statistics deep-learning'),
    'neural-distribution-transformation': ('Monotone neural approximation of quantile couplings, distribution-free confidence bands and reproducible statistical experiments.', 'quantile-coupling monotone-neural-networks optimal-transport statistics confidence-bands python research-software'),
    'sbmmod': ('Statistical discovery of C++ code modules using directed degree-corrected stochastic block models, dependency DAGs and modular CMake experiments.', 'stochastic-block-model cpp graph-theory software-modularization static-analysis cmake parallel-computing python'),
    'cppdep': ('C++ dependency graph analysis, Markov runtime modeling, execution-time estimates and genetic-algorithm modularization experiments.', 'cpp dependency-graph markov-chain genetic-algorithm static-analysis parallel-computing python'),
    'fuzzysample': ('Simulate random fuzzy numbers from probability distributions, with fuzzy arithmetic, regression, ranking, statistical inference and quality control in Python.', 'python fuzzy-logic statistics statistical-inference scientific-computing quality-control research-software'),
    'xgamma': ('Xgamma probability distributions and generalizations in Python and R, with scipy.stats-style simulation, estimation and goodness-of-fit tools.', 'python rstats scipy probability-distributions statistics maximum-likelihood simulation goodness-of-fit research-software'),
    'jamsml-templates': ('English, Arabic and Persian Word and LaTeX manuscript templates for the Journal of Applied Mathematics, Statistics and Machine Learning.', 'latex word manuscript-template academic-writing arabic persian mathematics statistics'),
}

def gh(*args):
    return subprocess.run(['gh', *args], check=True, capture_output=True, text=True, encoding='utf-8').stdout

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true', help='Apply metadata after verifying each repository is public.')
    opts = parser.parse_args()
    if not opts.apply:
        print('PREVIEW ONLY — no changes made. Run with --apply to update. Existing topics will be preserved.\n')
        for name, (description, topics) in PROJECTS.items():
            print(f'{OWNER}/{name}\n  Description: {description}\n  Proposed topics: {topics}\n')
        print(f'{len(PROJECTS)} public repositories in plan.')
        return 0
    if not shutil.which('gh'):
        print('Install GitHub CLI from https://cli.github.com/ and run gh auth login first.', file=sys.stderr)
        return 1
    try:
        gh('auth', 'status')
    except subprocess.CalledProcessError:
        print('Run gh auth login first.', file=sys.stderr)
        return 1
    succeeded, skipped, failed = [], [], []
    for name, (description, topics) in PROJECTS.items():
        repo = f'{OWNER}/{name}'
        try:
            info = json.loads(gh('repo', 'view', repo, '--json', 'visibility,description,repositoryTopics'))
            if info['visibility'] != 'PUBLIC':
                print(f'SKIP {repo}: not public'); skipped.append(repo); continue
            existing = {t['name'] for t in (info.get('repositoryTopics') or [])}
            new = [t for t in topics.split() if t not in existing][:max(0, 20-len(existing))]
            args = ['repo', 'edit', repo]
            if info.get('description') != description:
                args += ['--description', description]
            if new:
                args += ['--add-topic', ','.join(new)]
            if len(args) > 3:
                gh(*args)
            after = json.loads(gh('repo', 'view', repo, '--json', 'description,repositoryTopics'))
            actual = {t['name'] for t in (after.get('repositoryTopics') or [])}
            if after.get('description') != description or not (existing | set(new)) <= actual:
                raise RuntimeError('Metadata verification did not match the requested changes.')
            print(f'OK {repo}: {len(actual)} topics'); succeeded.append(repo)
        except (subprocess.CalledProcessError, ValueError, KeyError, TypeError, RuntimeError) as exc:
            print(f'FAILED {repo}: {getattr(exc, "stderr", None) or exc}', file=sys.stderr); failed.append(repo)
    print(f'\nVerified: {len(succeeded)}; skipped: {len(skipped)}; failed: {len(failed)}')
    return int(bool(failed))

if __name__ == '__main__':
    sys.exit(main())
