.PHONY: all
all:
	@echo "Nothing to build."


.PHONY: test
test:
	$(PYTHON) -m unittest discover -s tests


include release.mk
