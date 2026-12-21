# tabula-java

Python package that bundles `tabula-java` with a minimized JRE and exposes a `tabula-java` CLI.

Wheels are built as ABI-independent platform wheels (`py3-none-<platform>`) supporting Python 3.12+ (including Python 3.15).

## Local wheel build

From repository root:

```bash
mvn --batch-mode compile assembly:single -Dmaven.test.skip=true
python -m pip install -U build
python python/scripts/prepare_bundle.py
python -m build --wheel python
```

## Release wheels with cibuildwheel

Use `.github/workflows/release.yml`.
