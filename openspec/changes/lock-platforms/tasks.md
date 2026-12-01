# Tasks

## 1. The lock's platforms

- [x] 1.1 `pyproject.toml` declares macOS and Linux under `[tool.uv]`; done when `uv lock --check` passes with the
      declaration in place.
- [x] 1.2 `uv.lock` follows the declaration; done when it names no Windows wheel or Windows-only package and every
      package it keeps has the version it had before.
- [x] 1.3 The changelog records the change; done when the light checks pass.

The full proof runs once, on the archive head, as the landing procedure orders.
