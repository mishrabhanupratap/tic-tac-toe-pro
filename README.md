
# Tic-Tac-Toe Pro

A desktop-based Tic-Tac-Toe game built using Python and CustomTkinter, featuring an AI opponent powered by the Minimax algorithm with Alpha-Beta Pruning.

This project started as a basic Tic-Tac-Toe game and gradually evolved into a modular desktop application with configurable AI difficulty, persistent score tracking, an improved graphical interface, and automated testing.

## Screenshots

### Main Interface

![Main Interface](screenshots/home.png)

### Gameplay

![Gameplay](screenshots/gameplay.png)

### Winning State

![Winning State](screenshots/win.png)

## Features

- Player vs Computer mode
- Local two-player mode
- Three AI difficulty levels: Easy, Medium, and Hard
- Minimax algorithm with Alpha-Beta Pruning
- Modern dark-themed graphical interface
- Automatic winner and draw detection
- Highlighted winning combinations
- Persistent scoreboard using JSON
- New round and score reset functionality
- Resizable game interface
- Input validation and turn management

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core application development |
| CustomTkinter | Graphical user interface |
| Tkinter | GUI components and event handling |
| JSON | Persistent score storage |
| Minimax | AI decision-making |
| Alpha-Beta Pruning | Search optimization |
| Git | Version control |

## AI Implementation

The computer opponent uses the Minimax algorithm to evaluate possible game states and select suitable moves.

Alpha-Beta Pruning improves the search process by eliminating branches that cannot influence the final decision.

### Difficulty Levels

- **Easy:** Selects random available moves.
- **Medium:** Combines random moves with optimal moves.
- **Hard:** Uses optimized Minimax to select an optimal move.

## Performance Benchmark

A benchmark was implemented to compare standard Minimax with Minimax using Alpha-Beta Pruning.

The following results were recorded during a local benchmark using a board with X placed in the center.

| Algorithm | Execution Time |
|-----------|---------------:|
| Standard Minimax | 0.022251 seconds |
| Alpha-Beta Minimax | 0.001168 seconds |

**Observed execution time reduction: 94.75%**

Both algorithms returned the same evaluation score.

These results represent a single local benchmark. Actual performance may vary depending on the hardware, Python version, and board configuration.

To run the benchmark:

```bash
python benchmark.py
```

## Project Structure

```text
tic-tac-toe-pro/
├── main.py
├── game_logic.py
├── ai_v2.py
├── storage.py
├── benchmark.py
├── requirements.txt
├── .gitignore
├── README.md
├── screenshots/
│   ├── home.png
│   ├── gameplay.png
│   └── win.png
└── tests/
    ├── test_game.py
    ├── test_ai_v2.py
    ├── test_integration_v2.py
    ├── test_storage.py
    └── test_turns_v2.py
```

### Module Responsibilities

- `main.py` — Graphical interface and application control.
- `game_logic.py` — Game rules, board management, move validation, and winner detection.
- `ai_v2.py` — AI difficulty levels and optimized Minimax implementation.
- `storage.py` — Loading and saving scores using JSON.
- `benchmark.py` — Performance comparison between standard and optimized Minimax.
- `tests/` — Automated test scripts.

## Installation

Make sure Python and pip are installed on your system.

Clone the repository:

```bash
git clone https://github.com/bhanupratap0807/tic-tac-toe-pro.git
```

Navigate to the project directory:

```bash
cd tic-tac-toe-pro
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

The application was developed and tested on Windows using Python 3.15 and CustomTkinter 6.0.0.

## Testing

The project includes automated test scripts covering:

- Game initialization and reset
- Valid and invalid moves
- Occupied position handling
- Winner and draw detection
- AI move selection
- Difficulty levels
- Turn management
- Integration between game logic and AI
- JSON score storage

All five automated test scripts and fifteen manual application checks passed during local testing.

To run all test scripts using PowerShell from the project root:

```powershell
$env:PYTHONPATH = (Get-Location).Path

Get-ChildItem tests\test*.py | ForEach-Object {
    python $_.FullName
    if ($LASTEXITCODE -ne 0) {
        throw "Test failed: $($_.Name)"
    }
}
```

## Score Storage

Game scores are stored locally in a JSON file named `scores.json`.

The file is generated automatically when scores are saved and is excluded from version control.

## What I Learned

While developing this project, I gained practical experience with:

- Object-oriented programming in Python
- Modular application architecture
- Recursion and decision-making algorithms
- Algorithm optimization
- GUI development and event handling
- File handling and JSON serialization
- Debugging and automated testing
- Project organization and version control


## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.


## Author

**Bhanu Pratap Mishra**

BCA Student | Interested in Cybersecurity and Software Development

- [GitHub](https://github.com/mishrabhanupratap)
- [LinkedIn](https://www.linkedin.com/in/mishrabhanupratap/)
