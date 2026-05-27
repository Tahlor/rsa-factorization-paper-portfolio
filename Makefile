PAPERS := certificate_multiplier_controls \
	fermat_carry_gap_barriers \
	lattice_coppersmith_barriers \
	source_interval_contracts \
	cross_family_controls

.PHONY: all clean distclean $(PAPERS)

all: $(PAPERS)

$(PAPERS):
	latexmk -pdf -interaction=nonstopmode -halt-on-error -cd papers/$@/paper.tex

clean:
	for paper in $(PAPERS); do latexmk -c -cd papers/$$paper/paper.tex; done

distclean:
	for paper in $(PAPERS); do latexmk -C -cd papers/$$paper/paper.tex; done
