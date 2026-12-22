# One pass/fail command (repo contract R2): CI, the post-edit hook and
# agents all run exactly this. Stdlib Python only; recipes need a TAB.

.PHONY: verify

verify:
	python3 -m unittest discover -s scripts -p 'test_*.py'
	python3 scripts/check_site.py
