# Oortfall Engine

[![Python Tests](https://github.com/Efowski/oortfall-engine/actions/workflows/tests.yml/badge.svg)](https://github.com/Efowski/oortfall-engine/actions/workflows/tests.yml)

**A modular Python simulation engine for a space 4X strategy game.**

Oortfall is an independently developed space strategy game focused on exploration, procedural world generation, and deep simulation mechanics.

The project combines a Python-based simulation engine with a Godot-based graphical interface, following a separation between game logic and presentation.

The long-term goal is to create a simulation-driven strategy game grounded in scientific principles while maintaining engaging gameplay.

## Current Features

### Procedural Universe Generation

- Deterministic galaxy generation using configurable seeds.
- Two-dimensional star system distribution.
- Stellar classification based on physical properties.
- Generation of stellar mass, radius, luminosity, and temperature.
- Procedural planetary system generation.
- Planet classification and orbital parameters.
- Starting system selection based on predefined criteria.

### Ship and Travel Simulation

- Ship models with configurable speed and travel range.
- Identification of reachable star systems.
- Travel order validation and execution.
- Distance-based travel duration.
- Time-dependent ship state updates.
- Automatic arrival and destination handling.

### Simulation Engine

- Tick-based simulation loop.
- Centralized game state management.
- JSON serialization of galaxy and game state data.
- File-based inter-process communication with Godot.
- Atomic game state file replacement.
- Environment-based runtime configuration.

## Architecture

The engine is organized into domain-specific Python packages:

```
src/oortfall/
├── core/
│   ├── game.py
│   ├── game_state.py
│   └── simulation.py
├── universe/
│   ├── galaxy.py
│   ├── star.py
│   ├── star_generator.py
│   ├── planet.py
│   └── planet_generator.py
├── units/
│   ├── ship.py
│   ├── orders.py
│   └── travel.py
├── communication/
│   └── files.py
└── config.py
```

| Package         | Responsibility                                            |
| --------------- | --------------------------------------------------------- |
| `core`          | Game creation, state management, and simulation lifecycle |
| `universe`      | Procedural generation and astronomical models             |
| `units`         | Ship models, orders, and travel mechanics                 |
| `communication` | File-based communication with external interfaces         |

The architecture is designed to accommodate additional simulation domains as the project evolves.

## Technical Stack

- Python
- Dataclasses and enumerations
- Type annotations
- Object-oriented programming
- pytest
- setuptools
- JSON-based data exchange
- Godot (separate graphical client)

The Python engine currently relies on the standard library, with no external runtime dependencies.

## Getting Started

### Requirements

- Python 3.15 or newer, as currently declared in the project configuration.
- Git

### Installation

Clone the repository and navigate to the project directory.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install the engine and its development dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Running the Simulation

Start the Python interpreter:

```bash
python
```

Create a new game and start the simulation:

```python
from oortfall.core.game import create_new_game
from oortfall.core.simulation import run_simulation

game_state = create_new_game(seed=42017)
run_simulation(game_state)
```

The engine initializes a procedurally generated galaxy and a starting scout ship.

The simulation continuously updates the game state and exports it to a JSON file.

Press `Ctrl+C` to stop the simulation.

## Configuration

By default, runtime data is stored in the local `data/` directory.

A custom data directory can be configured using the `OORTFALL_DATA_DIR` environment variable.

Windows PowerShell:

```powershell
$env:OORTFALL_DATA_DIR = "C:/path/to/data"
```

Linux or macOS:

```bash
export OORTFALL_DATA_DIR="/path/to/data"
```

## Testing

The project uses pytest for automated testing.

Run the complete test suite:

```bash
python -m pytest -v
```

Run tests for a specific domain:

```bash
python -m pytest tests/universe/ -v
python -m pytest tests/units/ -v
python -m pytest tests/core/ -v
```

The current test suite contains 44 passing tests covering procedural generation, astronomical models, game initialization, serialization, ship creation, and interstellar travel.

## Godot Integration

Oortfall follows a separation between simulation logic and graphical presentation.

Python is responsible for maintaining the authoritative game state, validating orders, and advancing the simulation.

Godot handles visualization, player interaction, and command submission.

The current prototype uses JSON files for communication between the two processes:

| File              | Direction      | Purpose                     |
| ----------------- | -------------- | --------------------------- |
| `galaxy.json`     | Python → Godot | Static galaxy data          |
| `game_state.json` | Python → Godot | Dynamic game state          |
| `orders.json`     | Godot → Python | Player-issued travel orders |

The graphical client is maintained separately and is not included in this repository.

## Development Roadmap

### Current development priorities

- Automated game initialization from the graphical client.
- Simulation process lifecycle management.
- Session-aware communication and validation.
- Improved inter-process communication reliability.
- Active pause and simulation speed controls.
- Expanded automated and integration testing.

### Long-term development areas

- Exploration and discovery.
- Colonization.
- Resource management and economic simulation.
- Logistics.
- Population simulation.
- Technology and research.
- Factions and diplomacy.

These areas represent planned development directions rather than currently implemented features.

## Project Status

**Early development / functional prototype**

Oortfall is an ongoing independent game development project. The simulation engine and graphical client are being developed incrementally, with an emphasis on modular architecture, automated testing, and maintainability.

The project is not yet a complete playable game.

## License

Copyright © 2026 Oortfall.

All rights reserved. No open-source license is currently granted.
