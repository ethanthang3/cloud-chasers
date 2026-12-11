
# Cloud Chasers

An educational board game developed for ENGR-E101 at Indiana University Bloomington, combining physical game design, digital fabrication, and Raspberry Pi electronics to explore Earth's ice clouds and satellite technology.

![Completed Cloud Chasers board game](images/cloud-chasers-game.png)

## Overview

Cloud Chasers is a collaborative engineering project in which 2–5 players become CubeSat mission teams competing to build, launch, and operate satellites studying Earth's ice clouds.

Players navigate different routes, draw educational cards, and encounter challenges involving satellite design, launches, and space hazards. The game combines physical gameplay with an electronic die and timer powered by a Raspberry Pi and Sense HAT.

## Technologies & Tools

- **Programming:** Python
- **Electronics:** Raspberry Pi, Sense HAT
- **Design:** Adobe Illustrator, SVG vector graphics
- **Fabrication:** Laser cutting, 3D printing

## Key Features

- Laser-cut wooden board with color-coded spaces and Safe and Bold routes
- Custom Action, Mission, and Special cards
- Raspberry Pi-powered electronic die and 15-minute game timer
- Support for 2–5 players
- 3D-printed enclosure for the electronics
- Joystick control to end the game by holding the center button for three seconds

## Hardware & Software

The Raspberry Pi and Sense HAT handle player setup, electronic dice rolls, turn interactions, and game timing.

The Python program uses the Sense HAT's LED matrix, accelerometer, and joystick to provide physical interactions during gameplay.

[View the Python source code](src/cloud_chasers.py)

![Raspberry Pi and Sense HAT](images/raspberry-pi-sense-hat.png)

## Design & Fabrication

The game board was designed in Adobe Illustrator and prepared as vector artwork for laser cutting. After fabrication, the wooden board was finished and colored by hand.

### Original Board Design

![Original board design](images/cloud-chasers-board-design.png)

[View the SVG board design](design/cloud-chasers-board.svg)

### Laser-Cutting Process

[Watch the laser-cutting demonstration](media/cloud-chasers-laser-cutting.mp4)

## Engineering Design & Testing

Our engineering process included developing design alternatives, evaluating concepts, constructing prototypes, gathering feedback, and refining the game.

The final engineering poster documents the design process, including the objective and constraints tree, function-means tree, morphological chart, numerical evaluation matrix, mechanical design drawings, and prototype-testing feedback.

Based on testing, the team improved the game by clarifying instructions, limiting card draws to one per turn, and adding color to the board.

[View the engineering project poster](docs/cloud-chasers-poster.pdf)

## My Contributions

- Designed the game board and prepared vector artwork for laser cutting
- Helped finish and color the wooden board
- Assembled printed and laminated game cards
- Implemented the three-second joystick hold-to-end feature in Python
- Contributed to the final engineering project poster

## Team Collaboration

Cloud Chasers was developed by Ethan Thang, Vikunth, and Dylan for ENGR-E101 at Indiana University Bloomington.

Dylan developed the original Raspberry Pi electronic die and timer implementation. Other team contributions included the electronics enclosure, educational game content, and supporting materials.

### Final Presentation

![Cloud Chasers team presentation](images/team-presentation.png)
