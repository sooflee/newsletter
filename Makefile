PYTHON ?= python3
export PYTHONPATH := src

.PHONY: help fetch deepdive momentum coverage validate build check test preview send state site clean

help:
	@echo "make fetch                 pull all sources"
	@echo "make deepdive N=25         pull the rotating deep-dive feeds"
	@echo "make momentum MON=... SUN=...  regime momentum for a week"
	@echo "make coverage              coverage-debt ledger"
	@echo "make validate              editorial lint"
	@echo "make build                 render docs/ (site + archive)"
	@echo "make check                 validate + build"
	@echo "make test                  unit tests"
	@echo "make preview               email preview to the owner only"
	@echo "make send                  send to subscribers (deliberate)"
	@echo "make state                 print the split-state summary"

fetch:
	$(PYTHON) -m current_regime.sources

deepdive:
	$(PYTHON) -m current_regime.sources deepdive $(N)

momentum:
	$(PYTHON) -m current_regime.momentum $(MON) $(SUN)

coverage:
	$(PYTHON) -m current_regime.coverage

validate:
	$(PYTHON) -m current_regime.validate_issue

build:
	$(PYTHON) -m current_regime.build_site

check: validate build

test:
	$(PYTHON) -m unittest discover -s tests -v

preview:
	$(PYTHON) -m current_regime.send_regime_email --test

send:
	$(PYTHON) -m current_regime.send_regime_email

state:
	$(PYTHON) -m current_regime.state

clean:
	rm -rf .build __pycache__ src/current_regime/__pycache__ tests/__pycache__
