# Working on Laya Agent Kit

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) before changing this checkout. These instructions apply to the entire repository.

## Scope and workflow

- Start with `git status -sb` and check the current branch against the latest `main`. Preserve unrelated work. Use a focused branch per task and separate worktrees for concurrent edits.
- Submit changes through a PR to `main`. Describe the problem, behavior change, exact checks, remaining risks and rollback. Resolve review threads and wait for required checks on the latest commit. Never weaken protection, skip checks or force-push to get a green result.
- Squash merge only with maintainer authorization. A review or upgrade assessment grants no permission to deploy, publish, tag a release or change repository settings.

## Integration boundaries

- The bundled engine in `laya/` includes local changes. Preserve upstream attribution and licensing. Compare upgrades against the base revision recorded in [the kit README](agent-kit/README.md) and account for each local patch, especially device selection, precision, CPU fallback and reporting.
- Keep the root package version, engine version and Agent Kit dependency consistent. The root installer resolves both packages together. Keep the MCP pin in `requirements-codex.txt` aligned with `agent-kit/pyproject.toml`.
- Exercise model switching, input budgets, source identifiers and actual device reporting when changing inference. Keep model revisions explicit. Report fallback to CPU even when the request asked for a GPU.
- Use synthetic inputs and temporary client homes. Preserve existing configuration, backups, dry runs and uninstall recovery. Keep secrets, transcripts, model weights, caches and private settings out of commits, logs and PRs. Report security issues privately.

## Validation

Use a disposable environment with 64-bit Python 3.12 for the following checks. Inspect installation changes before running them.

```sh
python -m pip install -e . -e ./agent-kit
python -m pip check
python tests/check_agent_dependencies.py
python -m unittest discover -s tests -p test_agent_kit.py
python -m unittest discover -s tests -p test_chatgpt_setup.py
python tests/test_runtime_lifecycle.py
python tests/test_backends.py
python tests/test_provision.py
git diff --check
```

Run relevant engine scripts individually as listed in [.github/workflows/ci.yml](.github/workflows/ci.yml). Avoid blanket test discovery because some scripts load real checkpoints. For documentation-only edits, check paths, examples and whitespace.

Reproduce failures before fixing them. Preserve meaningful assertions and add regression coverage. Distinguish package resolution, MCP tool registration, live client connectivity, hardware inference and task accuracy in the handoff. Record the platform and anything untested. See [validation examples](agent-kit/VALIDATION.md).
