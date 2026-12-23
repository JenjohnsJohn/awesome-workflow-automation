# awesome-workflow-automation

**Developer preview · MIT**

## Purpose

Schedule an acyclic workflow in deterministic dependency order. This original, compact exercise turns the curated reading path into a reproducible invariant.

## Official reading path

- [BPMN specification](https://www.omg.org/spec/BPMN/2.0.2/)
- [n8n workflow documentation](https://docs.n8n.io/workflows/)

## Reproduce

Prerequisite: Python 3.12 or later.

```sh
python -m unittest -v
```

The tests use synthetic inputs, require no credentials and make no network calls.

## Example

Run the test command, change one synthetic input in `test_app.py`, and rerun it to observe the documented invariant and rejection behavior.

## Limitations

This scheduler does not execute jobs, persist state, manage credentials, call external systems, retry failures or model a specific automation platform.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

