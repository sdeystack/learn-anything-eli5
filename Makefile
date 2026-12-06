.PHONY: test check

test:
	python3 -m unittest discover -s tests -v

check:
	python3 tools/check_lesson.py examples/*.md lessons/*.md
