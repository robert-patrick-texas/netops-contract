.PHONY: help check test docs render

help:          ## show these targets
	@grep -hE '^[a-z-]+:.*##' $(MAKEFILE_LIST) | sed 's/:.*##/:/'

check:         ## every check: the contract, its generated files, tests, lint and types
	uv run tools/contract.py check
	uv run pytest -q
	uv run ruff check .
	uv run ruff format --check .
	uv run ty check tools tests

test:          ## the tests alone
	uv run pytest -q

docs:          ## rewrite docs/dictionary.md, docs/crosswalk.md and docs/diagram/er.mmd
	uv run tools/contract.py generate

render:        ## draw docs/diagram/er.svg with mermaid-cli
	uv run tools/contract.py render
