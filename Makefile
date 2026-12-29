.PHONY: all
all:
	@echo "Nothing to build."


.PHONY: test
test:
	python3 -m unittest


include release.mk
