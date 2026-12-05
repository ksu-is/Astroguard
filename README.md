# Space Invader (Project AstroGuard)

A classic arcade-style space shooter built with Python and Pygame. Defend your sector by piloting your starfighter, dodging descending enemy waves, and blasting UFOs before they breach your defense line.

## Features

* **Smooth Arcade Controls:** Responsive horizontal movement constrained to the 800x600 playfield.
* **Dynamic Enemy Waves:** Six simultaneous enemies that patrol horizontally and advance downward upon hitting screen boundaries, respawning dynamically when destroyed.
* **Collision & Scoring System:** Euclidean distance-based hit detection with real-time score tracking and a `GAME OVER` condition when enemies reach the defense threshold ($y > 440$).
* **Immersive Audio:** Looping background soundtrack paired with sound effects for laser fire and enemy explosions.

## Controls

| Key | Action |
| :--- | :--- |
| **Left Arrow (`←`)** | Move spaceship left |
| **Right Arrow (`→`)** | Move spaceship right |
| **Spacebar (`Space`)** | Fire laser bullet |

## Prerequisites & Installation

1. **Ensure Python 3 is installed** on your system.
2. **Install Pygame:**
   ```bash
   pip install pygame
   ```
3. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd <your-repository-folder>
   ```

## Required Project Assets

Make sure the following image and audio files are placed in the same root directory as your Python script so the game loads properly:

* **Images:**
  * `background.png` (800x600 background)
  * `ufo.png` (Window icon)
  * `player.png` (Player spaceship sprite)
  * `enemy.png` (Enemy alien sprite)
  * `bullet.png` (Laser projectile sprite)
* **Audio:**
  * `background.wav` (Looping background music)
  * `laser.wav` (Firing sound effect)
  * `explosion.wav` (Enemy hit sound effect)

## How to Run

Execute the main Python script from your terminal:

```bash
python main.py
```
*(Note: Replace `main.py` with the actual filename of your Python script if named differently.)*

## Project Team

* **[Your Name]**
* **[Teammate Name]**
* **[Teammate Name]**

---
*Developed as part of the IS Department Interactive Systems initiative.*
