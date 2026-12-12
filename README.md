# Rubik's Cube Tutor

A command-line program in Python that teaches people how to solve a 3x3 Rubik's Cube, from their first white cross to the full CFOP (Cross, First Two Layers, Orientation of the Last Layer, Permutation of the Last Layer) speedsolving method.

It runs in any terminal and needs no extra libraries.

## Features

- **15 guided lessons** across three levels
  - **Beginner (8):** cube anatomy and notation, white cross, white corners, middle-layer edges, yellow cross, positioning yellow edges, positioning yellow corners, orienting yellow corners
  - **Intermediate (4):** intuitive F2L, finger tricks and lookahead, two-look OLL, two-look PLL
  - **Advanced (3):** full CFOP roadmap, cross planning and inspection, advanced F2L and turning
- **Practice algorithm** for every lesson
- **Random 20-move scrambles** that avoid back-to-back turns on the same axis
- **Algorithm drills** chosen at random from the selected level
- **Quiz** with five random questions on notation and solving methods
- **Notation checker** that tells you whether an algorithm is written correctly
- **Saved progress**: completed lessons and your best quiz score are remembered between sessions

## How to run

1. Install Python 3.
2. Run:
   ```
   python3 rubiks_cube_tutor.py
   ```
3. Choose an option from the menu by typing its number.

Progress is saved in a small file in your home folder (`.rubiks_cube_tutor_progress.json`).

## Move notation

| Symbol | Meaning |
|---|---|
| R, L | Right, Left face |
| U, D | Up, Down face |
| F, B | Front, Back face |
| `'` | Turn counterclockwise (for example `R'`) |
| `2` | Turn 180 degrees (for example `U2`) |

All turns are described as if you are looking straight at that face.

## Why I built it

Solving the Rubik's Cube is one of my favourite hobbies. I wanted to help friends learn it, so I turned what I know into step-by-step lessons. Sharing the program with four friends taught me to think carefully about how instructions are presented, so that someone using it for the first time knows what to do.

## Related project

[3D Rubik's Cube Tutor](https://github.com/YOUR-USERNAME/rubiks-cube-3d): an interactive 3D cube that animates each move of an algorithm.
