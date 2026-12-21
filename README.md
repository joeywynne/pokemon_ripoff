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
```

Start the game:

```powershell
.\.venv\Scripts\python.exe -m src.main
```

Run the tests:

```powershell
.\.venv\Scripts\python.exe -m pytest
```

### Windows Git Bash

Create and activate the virtual environment, then install the dependencies:

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt -r requirements_dev.txt
```

Start the game:

```bash
.venv/Scripts/python.exe -m src.main
```

Run the tests:

```bash
.venv/Scripts/python.exe -m pytest
```

Add `--debug` to the game command to enable debug logging and the FPS display.

The test configuration uses a dummy Pygame video and audio driver, so the suite can run in headless environments.
