PYTHON ?= python

.PHONY: test demo

test:
	PYTHONPATH=src $(PYTHON) -m unittest discover -s tests -v

demo:
	mkdir -p build
	$(PYTHON) src/assembler.py programs/sgn_vector.asm build/vec.bin --test
	$(PYTHON) src/interpreter.py build/vec.bin build/dump.json 100 105
	cat build/dump.json
