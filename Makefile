# Vorlesungsrahmen – Build und Prüfung einer Vorlesungsreihe
#
#   make            -> figs + pdf + check fuer S (Default: Werkstofftechnik_2)
#   make pdf  S=Engineering_Mechanics
#   make figs S=...     TikZ (assets/*.tex) -> PNG
#   make check S=...    Pfade, Bildaufloesung, QR, Videos, Ueberlauf
#   make check S=... D=wst2_mb_v01_bindungen   nur ein Foliensatz
#   make deck S=... D=...                     PDF nur eines Foliensatzes
#
# Die PDFs landen in <S>/pdf/<foliensatz>.pdf (in git eingecheckt).

S      ?= Werkstofftechnik_2
D      ?=
PY     ?= python3
TOOLS  := tools/lecture

DECKS  := $(patsubst $(S)/%/index.md,%,$(wildcard $(S)/*/index.md))
PDFS   := $(addprefix $(S)/pdf/,$(addsuffix .pdf,$(DECKS)))

.PHONY: all pdf figs check deck list
.SECONDEXPANSION:

all: figs pdf check

list:
	@printf '%s\n' $(DECKS)

figs:
	$(PY) $(TOOLS)/figs.py $(S) $(D)

pdf: $(PDFS)

deck:
	@test -n "$(D)" || (echo "D=<foliensatz> angeben" && false)
	$(PY) $(TOOLS)/pdf.py $(S)/$(D) $(S)/pdf/$(D).pdf   # immer neu (auch geaenderte Bilder aus assets/ im Root)

# PDF neu bauen, wenn sich index.md oder ein Asset des Foliensatzes aendert
$(S)/pdf/%.pdf: $(S)/%/index.md $$(wildcard $(S)/%/assets/*)
	$(PY) $(TOOLS)/pdf.py $(S)/$* $@

check:
	$(PY) $(TOOLS)/check.py $(S) $(D)
