# ---------------------------------------------------------------------------
# Synagogue Construction in Latvia — translation build
#
# Builds every Synagogue_Construction_in_Latvia_<LANG>.md into its PDF with
# spec2pdf.sh. Run from this directory (translation/):
#
#   make            build all six languages (default goal)
#   make EN HE      build only the listed languages, e.g. make HE YI
#   make -B         force rebuild even if the PDFs look up to date
#   make status     show which PDFs are missing or older than their .md
#   make help       show this help
#
# The script is invoked as:  spec2pdf.sh "<source.md>"
# (it is assumed to write <basename>.pdf next to the source, matching the
# existing Synagogue_Construction_in_Latvia_<LANG>.pdf files).
#
# If spec2pdf.sh actually needs different arguments, override the template
# on the command line — $< is the source .md, $@ is the target .pdf:
#
#   make SPEC2PDF_CMD='/Users/rioffe/.local/bin/spec2pdf.sh "$<" -o "$@"'
#
# or edit SPEC2PDF_CMD below.
# ---------------------------------------------------------------------------

SPEC2PDF     ?= /Users/rioffe/.local/bin/spec2pdf.sh
SPEC2PDF_CMD ?= $(SPEC2PDF) "$<"

PREFIX := Synagogue_Construction_in_Latvia_
LANGS  := DE EN HE LV RU YI
PDFS   := $(addprefix $(PREFIX),$(addsuffix .pdf,$(LANGS)))
MDS    := $(addprefix $(PREFIX),$(addsuffix .md,$(LANGS)))

.PHONY: all help status preflight $(LANGS)
.DEFAULT_GOAL := all
.DELETE_ON_ERROR:

all: preflight $(PDFS)
	@echo
	@echo "Built $(words $(PDFS)) PDFs:"
	@for f in $(PDFS); do echo "  $$f"; done

# One language at a time:  make EN   /   make HE YI
$(LANGS):
	@$(MAKE) --no-print-directory $(PREFIX)$@.pdf

# Each .md builds to the .pdf with the same basename.
$(PREFIX)%.pdf: $(PREFIX)%.md
	@echo ">> spec2pdf: $< -> $@"
	$(SPEC2PDF_CMD)
	@test -s "$@" || { echo "ERROR: $$? — $@ was not produced" >&2; exit 1; }

preflight:
	@test -x "$(SPEC2PDF)" || { echo "ERROR: $(SPEC2PDF) not found or not executable" >&2; exit 1; }
	@missing=0; for f in $(MDS); do \
	    test -f "$$f" || { echo "ERROR: missing $$f" >&2; missing=1; }; \
	done; exit $$missing

status:
	@for l in $(LANGS); do \
	    md=$(PREFIX)$$l.md; pdf=$(PREFIX)$$l.pdf; \
	    if [ ! -f "$$pdf" ]; then \
	        echo "$$l: no PDF yet"; \
	    elif [ "$$md" -nt "$$pdf" ]; then \
	        echo "$$l: STALE ($$md newer than $$pdf)"; \
	    else \
	        echo "$$l: up to date"; \
	    fi; \
	done

help:
	@sed -n '2,24p' Makefile
