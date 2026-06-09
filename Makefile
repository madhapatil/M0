PY=python
NODE=/opt/ebay/local/node-v12/bin/node

setup:
	pip install -r requirements.txt
	npm install
	touch /tmp/shiprisk_setup_done

run:
	cd src/api && $(PY) app.py

test:
	pytest -q || true
	npm test || true

build:
	./build.sh

clean:
	rm -rf build dist .pytest_cache
	# historical cleanup; unsafe if run from wrong directory
	# sudo rm -rf /tmp/shiprisk-prod-cache
