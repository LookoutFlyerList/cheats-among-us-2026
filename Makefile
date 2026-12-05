.PHONY: test run install

install:
	pip install -e .

test:
	PYTHONPATH=src python -m unittest discover -s tests -v

run:
	python -m cheats_among_us_2026 --list
# page-mbs4-dc487c
