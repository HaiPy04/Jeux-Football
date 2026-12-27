# Football OOP: Free-Kick & Penalty Challenge

A 2D Python & Pygame football free-kick and penalty game built from the ground up to teach **Object-Oriented Programming (OOP)** concepts in a fun, visual, and approachable way.

---

## 1. Game Overview

Each round follows a simple, arcade-style flow:

1. **Place the Shooter (Top-Down View):** Pick where on the pitch you want to take your free kick or penalty.
2. **Switch to 3rd-Person View:** The camera moves behind your shooter, facing the goal and the goalkeeper.
3. **Lock In Aim & Power:** Line up your shot direction with the aiming arrow, then stop the oscillating power bar—hit the **green sweet-spot zone** for an unstoppable strike!
4. **Beat the CPU Goalkeeper:** Watch the ball fly toward the goal in pseudo-3D while the CPU goalkeeper dives to make a save, and track your score across attempts.

---

## 2. Project Folder Structure

```text
football_oop/
├── README.md                    # Project overview, OOP guide, setup, and roadmap
├── requirements.txt             # Python dependencies (pygame)
├── .gitignore                   # Files and folders Git should ignore
├── main.py                      # Entry point that creates and runs the Game object
├── settings.py                  # Shared constants (window size, FPS, basic colors)
├── game.py                      # Game class: main loop, scene manager, and score tracking
├── scenes/
│   ├── __init__.py              # Marks scenes/ as a Python package and exports scene classes
│   ├── base_scene.py            # BaseScene parent class defining handle_events, update, and draw
│   ├── placement_scene.py       # PlacementScene(BaseScene): top-down pitch to place the shooter
│   └── shot_scene.py            # ShotScene(BaseScene): 3rd-person shot flow (AIMING -> POWERING -> SHOOTING -> RESULT)
├── entities/
│   ├── __init__.py              # Marks entities/ as a Python package and exports entity classes
│   ├── ball.py                  # Ball class: stores pseudo-3D (x, y, z) coordinates and flight state
│   ├── shooter.py               # Shooter class: holds shooter position, state, and shot parameters
│   └── goalkeeper.py            # Goalkeeper base class + CPUGoalkeeper(Goalkeeper) AI subclass
└── ui/
    ├── __init__.py              # Marks ui/ as a Python package and exports UI widgets
    ├── power_bar.py             # PowerBar class: oscillating power meter with a green sweet-spot zone
    └── aim_indicator.py         # AimIndicator class: directional arrow for aiming shots
```

---

## 3. OOP Concepts Map

Every class in this project was chosen to highlight a core Object-Oriented Programming idea:

| Class | OOP Concept | How It Teaches the Concept |
| :--- | :--- | :--- |
| `Game` | **Composition** | Holds the active scene (`current_scene`) and delegates work to it instead of cramming all code into one file. |
| `ShotScene` | **Composition** | Combines smaller objects (`Ball`, `Shooter`, `Goalkeeper`, `AimIndicator`, `PowerBar`) to build a complete gameplay screen. |
| `BaseScene` | **Inheritance & Polymorphism** | Defines a shared contract (`handle_events`, `update`, `draw`) so `Game` can run any scene the exact same way. |
| `PlacementScene`, `ShotScene` | **Inheritance & Method Overriding** | Both inherit from `BaseScene` and override its methods to behave differently while fitting into the same game loop. |
| `Ball`, `Shooter` | **Encapsulation** | Each object keeps its own data (coordinates, velocity, shot parameters) and exposes clear methods (`kick`, `take_shot`, `reset`). |
| `PowerBar`, `AimIndicator` | **Encapsulation** | Hide internal UI math (oscillation bounds, sweet-spot checks, angle clamping) behind simple methods like `start()`, `stop()`, and `lock()`. |
| `Goalkeeper` & `CPUGoalkeeper` | **Inheritance & Polymorphism / Method Overriding** | `CPUGoalkeeper` inherits shared movement from `Goalkeeper` and overrides `decide_dive()` with AI logic—making it easy to add a `HumanGoalkeeper` later without changing `ShotScene`. |

---

## 4. Setup Instructions

Make sure you have **Python 3.10+** installed, then open a terminal inside the `football_oop/` folder:

```bash
# 1. (Optional) Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the game
python main.py
```

> **Note:** This initial commit is a **code scaffold only** (class skeletons and method stubs). Running `python main.py` will exit cleanly until we start implementing Milestone 1!

---

## 5. Development Roadmap

- **Milestone 1 — Barebone Ball & Goal:**
  Implement the Pygame window loop in `Game`, draw a simple 3rd-person goal in `ShotScene`, and launch the `Ball` with basic pseudo-3D movement and goal detection.
- **Milestone 2 — Aim & Power UI:**
  Build the interactive `AimIndicator` arrow and oscillating `PowerBar` with its green sweet-spot zone, wiring up the `AIMING -> POWERING -> SHOOTING -> RESULT` state flow.
- **Milestone 3 — CPU Goalkeeper & Guaranteed-Goal Sweet Spot:**
  Implement `Goalkeeper` diving and `CPUGoalkeeper.decide_dive()` AI, including guaranteed-goal logic when the player nails the sweet spot, plus score tracking in `Game`.
- **Milestone 4 — Placement Map, Assets & 2-Player Mode:**
  Complete `PlacementScene` so shots can be taken from anywhere on the pitch, add sprites/sound effects, and introduce a `HumanGoalkeeper(Goalkeeper)` subclass for 2-player keyboard battles!
