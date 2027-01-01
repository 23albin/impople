# IMPOPLE

### A puzzle that will make you think. And think hard.

IMPOPLE is a logic-based puzzle game designed to challenge your problem-solving skills, creativity and ability to think outside the box.

Prepare yourself for a collection of unusual questions, unexpected responses and confusing situations.

## Features

- 21 challenging philosophical questions.
- Automated answer analysis.
- Suspicion scoring system.
- Randomised AI-style responses.
- Interactive terminal interface.
- Supports Windows, macOS and Linux when run from source.

## Usage

### Windows

1. Download `IMPOPLE.exe` from the `dist` folder or the project's GitHub Releases.
2. Run `IMPOPLE.exe`.

### macOS and Linux

You can run IMPOPLE from source using Python.

### Running from source

Make sure you have Python 3.11 or higher installed.

Clone the repository:

```bash
git clone https://github.com/23albin/impople.git
cd impople
```

Create a virtual environment:

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required dependency:

```bash
python -m pip install colorama
```

Start the game:

```bash
python main.py
```

## Source requirements

| Dependency | Purpose |
|---|---|
| `random` | Randomised responses |
| `time` | Timing and loading animations |
| `os` | Operating-system operations |
| `colorama` | Terminal colours |

**Note:** `random`, `time` and `os` are included with Python. You only need to install `colorama`.

## Project structure

```text
impople/
│
├── engine.py
├── main.py
├── README.md
└── .venv/
```

## Compatibility

| Operating system | Support |
|---|---|
| Windows | Source and `.exe` |
| macOS | Source |
| Linux | Source |

Standalone executables for macOS and Linux must be built separately on those operating systems.

## Project status

**Version:** 1.0

**Status:** In development

---

*Think carefully. Question everything. Trust nothing blindly.*