.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1370 demo
grafico:
	./bin/ara1370 grafico assets/grafico.svg
serve:
	./bin/ara1370 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1370 grafico /tmp/ara1370-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1370-grafico-check.svg
	./bin/ara1370 demo > /dev/null
	./bin/ara1370 curate exemplo/acervo.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
