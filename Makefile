.PHONY: format
format:
		black .
		autoflake --in-place --remove-unused-variable .
		isort .
