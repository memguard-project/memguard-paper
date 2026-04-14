# Paper Draft

This directory contains the in-repo `arXiv` draft for `memory-guard`.

## Layout

- `paper/arxiv/main.tex` — main manuscript
- `paper/arxiv/references.bib` — bibliography
- `paper/arxiv/Makefile` — local build helper

## Build

```bash
cd paper/arxiv
make
```

If `latexmk` is not installed, use:

```bash
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## How to update the draft with real numbers

1. Run the benchmark artifact workflow in [`bench/README.md`](../bench/README.md).
2. Save raw JSON artifacts under `bench/results/`.
3. Aggregate them with:

```bash
python bench/aggregate_results.py bench/results/*.json
```

4. Paste the resulting summary into the evaluation table in `main.tex`.

## Positioning

The current draft is honest about the state of the artifact:

- the released benchmark package currently covers MLX / Apple Silicon training-memory estimation
- serving-side evaluation still needs a dedicated harness before submission

That is the right trade-off for a first public draft: ship a citable artifact
that is real, then broaden the evaluation rather than inventing a larger one.
