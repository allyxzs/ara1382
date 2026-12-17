.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1382 demo
grafico:
	./bin/ara1382 grafico assets/grafico.svg
serve:
	./bin/ara1382 serve
assets:
	python3 tools/make_assets.py
check: test
	@tmp=$$(mktemp); ./bin/ara1382 grafico $$tmp && diff assets/grafico.svg $$tmp; rm -f $$tmp
	./bin/ara1382 demo > /dev/null
	./bin/ara1382 archive exemplo/registros.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
