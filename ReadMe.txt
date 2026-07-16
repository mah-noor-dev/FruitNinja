# Fruit Ninja CV

## Overview

Fruit Ninja CV is a computer vision based recreation of the classic Fruit Ninja game. Instead of using a mouse or touchscreen, the game is controlled through real time hand gestures captured by a webcam. Finger tracking and swipe detection are used to simulate fruit slicing, providing a natural and interactive gameplay experience.

The project combines computer vision with game development to demonstrate real time gesture recognition and collision detection in a practical application.

## Features

* Real time hand tracking using a webcam
* Finger based swipe detection for slicing fruits
* Computer vision powered gameplay
* Multiple fruit types
* Bomb detection and collision logic
* Life and score management
* Classic Fruit Ninja game mechanics
* Modular project structure

## Technologies Used

* Python
* OpenCV
* MediaPipe
* Pygame
* NumPy

## How It Works

The webcam continuously captures video frames which are processed using MediaPipe to detect hand landmarks. The movement of the index finger is tracked across consecutive frames to identify swipe gestures. When a swipe intersects with a fruit, the fruit is sliced and the score is updated. The same collision logic is used for bombs, resulting in game penalties according to the original gameplay mechanics.

## Project Structure

```text
FruitNinja
│
├── assets
├── core
├── entities
├── input
├── ui
├── utils
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository

```bash
git clone https://github.com/mah-noor-dev/FruitNinja.git
cd FruitNinja
```

Install the required dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python main.py
```

## Gameplay

The player controls the game using hand gestures detected through the webcam. A swipe with the index finger slices fruits while avoiding bombs. The game follows the core mechanics of the original Fruit Ninja including score tracking, lives, and bomb interactions.

## Future Improvements

* Improved gesture recognition accuracy
* Additional game modes
* Combo based scoring
* Sound effects and background music
* Difficulty levels
* Performance optimization

## Acknowledgement

This project is inspired by the original Fruit Ninja game developed by Halfbrick Studios. It was created for educational purposes to explore the integration of computer vision and interactive game development.

## Author

Mah Noor

BS Computer Science

COMSATS University Islamabad Sahiwal Campus
