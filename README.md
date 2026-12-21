# pokemon_ripoff

See [Player Controls](CONTROLS.md) for the currently implemented keyboard controls.

## Getting started

Run the following commands from the repository root.

### Windows PowerShell

Create and activate the virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt -r requirements_dev.txt
python -m pre_commit install
```

Start the game:

```powershell
python -m src.main
```

Run the tests:

```powershell
python -m pytest
```

Check lint and formatting:

```powershell
python -m ruff check .
python -m black --check .
```

### Windows Git Bash

Create and activate the virtual environment, then install the dependencies:

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt -r requirements_dev.txt
python -m pre_commit install
```

Start the game:

```bash
python -m src.main
```

Run the tests:

```bash
python -m pytest
```

Check lint and formatting:

```bash
python -m ruff check .
python -m black --check .
```

Add `--debug` to the game command to enable debug logging and the FPS display.

The test configuration uses a dummy Pygame video and audio driver, so the suite can run in headless environments.
The installed pre-commit hook checks staged Python files with Ruff and Black.
If Black reports formatting errors, run `python -m black .` and stage the changes.
