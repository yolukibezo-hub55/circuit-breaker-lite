# circuit-breaker-lite

Minimal three-state (CLOSED / OPEN / HALF_OPEN) circuit breaker for external API dependencies.

## Overview

`circuit-breaker-lite` is a small, zero-dependency Python 3.10+ module designed to drop cleanly into backend services, CLI pipelines, and LLM/API integrations without pulling heavy framework dependencies.

## Quickstart

Copy `circuit_breaker.py` into your project or install directly from source:

```bash
git clone https://github.com/yolukibezo-hub55/circuit-breaker-lite.git
cd circuit-breaker-lite
python -m py_compile circuit_breaker.py
```

Import `circuit_breaker` in Python:

```python
import circuit_breaker
```

## Requirements

- Python 3.10 or newer (standard library only)

## License

Released under the [MIT License](./LICENSE).
