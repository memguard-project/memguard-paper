# Benchmark Artifact

This directory is the reproducibility package for the `memory-guard` paper
draft. It defines:

- the benchmark entry point
- the expected artifact format
- the commands used to regenerate paper tables

## Scope

The current benchmark in this repo measures **training-memory estimation
accuracy on Apple Silicon / MLX** by comparing:

- the preflight estimate produced by `MemoryGuard.preflight()`
- the actual peak memory reported by `mx.metal.get_peak_memory()`

It is intentionally narrow and should be described honestly in the paper as an
initial artifact, not a complete cross-framework evaluation.

## Reproducibility contract

Each benchmark run should produce a JSON artifact with:

- hardware label
- memory size
- Python / OS / `memory-guard` version
- model id
- benchmark configuration
- estimated vs actual peak memory
- absolute percentage error

Those artifacts can then be aggregated into a paper table.

## Environment

The current benchmark requires:

```bash
pip install ml-memguard mlx-lm
```

## Run one benchmark

```bash
python bench/bench_accuracy.py \
  --model mlx-community/Qwen3-0.6B-4bit \
  --iters 10 \
  --output-json bench/results/qwen3-0.6b-m4-max.json
```

## Run a small matrix manually

```bash
python bench/bench_accuracy.py \
  --model mlx-community/Qwen3-0.6B-4bit \
  --output-json bench/results/qwen3-0.6b.json

python bench/bench_accuracy.py \
  --model mlx-community/Mistral-7B-Instruct-v0.3-4bit \
  --output-json bench/results/mistral-7b.json
```

## Aggregate into a paper table

```bash
python bench/aggregate_results.py bench/results/*.json
```

For machine-readable output:

```bash
python bench/aggregate_results.py bench/results/*.json --format json
```

## Suggested paper metrics

Use the aggregated artifacts to report:

- number of benchmark artifacts
- number of successful runs
- mean absolute percent error
- median absolute percent error
- max absolute percent error

## Current limitations

- Only the MLX training path is benchmarked in this artifact package.
- The benchmark is not yet a cross-device harness.
- Inference-serving evaluation still needs a separate harness for vLLM and SGLang.
- Results depend on access to real hardware and cannot be reproduced in pure CPU CI.

## Artifact checklist

Before claiming a number in the paper:

1. Save the raw JSON artifact in `bench/results/`.
2. Record the exact command used to generate it.
3. Aggregate with `bench/aggregate_results.py`.
4. Paste the generated markdown table into the paper draft.
5. Keep the raw artifacts in the repo or release bundle used for the submission.
