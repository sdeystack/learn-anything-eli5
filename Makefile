.PHONY: test check pack

test:
	python3 -m unittest discover -s tests -v

check:
	python3 tools/check_lesson.py examples/*.md lessons/*.md
	python3 tools/build_phone_pack.py --check

pack:
	python3 tools/build_phone_pack.py
