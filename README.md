# bazel-data-pipeline-demo

Tiny Python data pipeline with Bazel build/test targets. Demonstrates reproducible builds and fast, cached tests.

## What’s inside
- `extract.py` creates a small dataset
- `transform.py` transforms data
- `tests/test_transform.py` tests the transform
- `BUILD.bazel` defines Bazel targets

## Prereqs
- Bazel installed

## Run with Bazel
```bash
bazel test //:transform_tests
bazel run //:transform
```

## Run without Bazel (for comparison)
```bash
python extract.py
python transform.py
pytest
```

## Change Log
- Initial pipeline + Bazel targets.
