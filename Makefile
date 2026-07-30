# Governance targets required by contrato_fundacional.md §6 before the first
# committed script. Empty-set targets exit 0 (acta 001, E10 / A3 precedent).

PY := ./venv/bin/python
COMITE_CHECK := scripts/check_comite_brief.py
SCRATCH := $(shell mktemp -d)

.PHONY: verify-freeze verify-comite verify-figures verify-provenance verify-herencia audit test env-manifest

verify-freeze:
	@sha256sum -c docs/freeze_manifest.sha256

verify-comite:
	@found=0; for f in docs/comite/comite_decision_*.md; do \
		[ -e "$$f" ] || continue; found=1; \
		python3 $(COMITE_CHECK) "$$f" || exit 1; \
	done; \
	[ $$found -eq 1 ] || echo "verify-comite: no actas yet — nothing to verify"

verify-figures:
	@if [ ! -s figures/MANIFEST.json ]; then \
		echo "verify-figures: empty MANIFEST — nothing to verify"; exit 0; fi
	@mkdir -p $(SCRATCH)/mplconfig
	@for s in m0_two_family_test m0_kruskal_uv_disambiguation; do \
		MPLCONFIGDIR=$(SCRATCH)/mplconfig M0_OUT_DIR=$(SCRATCH) M0_VERIFY=1 \
			$(PY) scripts/$$s.py >/dev/null; \
		for f in $$s.png $${s}_series.csv; do \
			a=$$(sha256sum figures/$$f | cut -d' ' -f1); \
			b=$$(sha256sum $(SCRATCH)/$$f | cut -d' ' -f1); \
			if [ "$$a" = "$$b" ]; then echo "OK  $$f  $$a"; \
			else echo "FAIL $$f committed=$$a regenerated=$$b"; exit 1; fi; \
		done; \
	done

verify-provenance:
	@$(PY) scripts/verify_provenance.py

verify-herencia:
	@$(PY) scripts/verify_herencia.py

audit:
	@bad=$$(git ls-files | git check-ignore --no-index --stdin 2>/dev/null); \
	if [ -n "$$bad" ]; then echo "ERROR: tracked file(s) are also gitignored:"; echo "$$bad"; exit 1; fi
	@$(MAKE) --no-print-directory verify-freeze
	@$(MAKE) --no-print-directory verify-comite
	@$(MAKE) --no-print-directory verify-figures
	@$(MAKE) --no-print-directory verify-provenance
	@$(MAKE) --no-print-directory verify-herencia
	@$(MAKE) --no-print-directory test
	@echo "audit: OK"

env-manifest:
	@./venv/bin/pip freeze > env/pip-freeze.lock && echo "env/pip-freeze.lock updated"

test:
	@mkdir -p $(SCRATCH)/mplconfig
	@MPLCONFIGDIR=$(SCRATCH)/mplconfig $(PY) scripts/test_m0_semantics.py
