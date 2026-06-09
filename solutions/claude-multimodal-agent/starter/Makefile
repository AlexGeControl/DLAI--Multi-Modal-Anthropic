# Dev harness for the claude-multimodal-agent capstone.

PKG  ?= claude_agent
VENV ?= .venv
PY   := $(VENV)/bin/python

.PHONY: help setup test integration smoke lint typecheck ask chat cache clean
.DEFAULT_GOAL := help

help:  ## List targets
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	  awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

setup:  ## Create the venv (uv) and install the package editable + dev deps
	uv venv $(VENV) --python 3.12
	uv pip install -e ".[dev]" --python $(PY)

test:  ## Run the OFFLINE autograder (no network, no API key)
	$(PY) -m pytest -q -m "not integration"

integration:  ## Run the live API tests (needs ANTHROPIC_API_KEY)
	$(PY) -m pytest -q -m integration

smoke:  ## Verify the offline core wires up (no SDK call)
	$(PY) scripts/smoke.py

lint:  ## ruff
	$(PY) -m ruff check src tests

typecheck:  ## mypy
	$(PY) -m mypy

ask:  ## Single-shot prompt: make ask Q="Write a haiku"
	$(PY) -m $(PKG) ask "$(Q)"

chat:  ## Support-agent REPL (tool use)
	$(PY) -m $(PKG) chat

cache:  ## Prompt-caching demo over a file: make cache FILE=big.txt
	$(PY) -m $(PKG) cache "$(FILE)"

clean:  ## Remove the venv and caches
	rm -rf $(VENV) .pytest_cache .mypy_cache .ruff_cache
	find . -type d -name __pycache__ -exec rm -rf {} +
