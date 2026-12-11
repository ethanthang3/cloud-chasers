from sense_hat import SenseHat
import time
import random

sense = SenseHat()

# Rotate the LED display 270 degrees
sense.set_rotation(270)

# Player colors
player_colors = [
    (230, 40, 45),       # Red - Player 1
    (230, 235, 240),     # White - Player 2
    (255, 105, 160),     # Pink - Player 3
    (85, 75, 200),       # Purple - Player 4
    (50, 200, 210)      # Turquoise - Player 5
]

# Timer settings
game_time = 15 * 60
start_time = None

# Dice settings
last_shake = 0
shake_cooldown = 1.5
dice_display_time = 3
dice_end_time = 0

# Previous acceleration values
previous_acceleration = None

# Long-press settings
HOLD_SECONDS = 3.0
middle_press_start = None
game_ended = False

# 3x5 digit patterns
digits = [
    ["111", "101", "101", "101", "111"],  # 0
    ["010", "010", "010", "010", "010"],  # 1
    ["111", "001", "111", "100", "111"],  # 2
    ["111", "001", "111", "001", "111"],  # 3
    ["101", "101", "111", "001", "001"],  # 4
    ["111", "100", "111", "001", "111"],  # 5
    ["111", "100", "111", "101", "111"],  # 6
    ["111", "001", "010", "010", "010"],  # 7
    ["111", "101", "111", "101", "111"],  # 8
    ["111", "101", "111", "001", "111"]   # 9
]


# Display the timer
def display_timer(minutes, player):
    background = player_colors[player]
    screen = [background] * 64

    if player == 1:
        text_color = (0, 0, 0)
    else:
        text_color = (255, 255, 255)

    timer_digits = [
        minutes // 10,
        minutes % 10
    ]

    positions = [
        (0, 1),
        (4, 1)
    ]

    for i in range(2):
        digit = digits[timer_digits[i]]
        x_start = positions[i][0]
        y_start = positions[i][1]

        for y in range(5):
            for x in range(3):
                if digit[y][x] == "1":
                    screen[
                        (y_start + y) * 8 + x_start + x
                    ] = text_color

    sense.set_pixels(screen)


# Wait for the player to shake the Sense HAT
def wait_for_shake(player):
    if player == 1:
        text_color = (0, 0, 0)
    else:
        text_color = (255, 255, 255)

    sense.show_letter(
        str(player + 1),
        text_colour=text_color,
        back_colour=player_colors[player]
    )

    previous = sense.get_accelerometer_raw()

    while True:
        acceleration = sense.get_accelerometer_raw()

        shake_amount = (
            abs(acceleration["x"] - previous["x"]) +
            abs(acceleration["y"] - previous["y"]) +
            abs(acceleration["z"] - previous["z"])
        )

        if shake_amount > 0.8:
            return

        previous = acceleration
        time.sleep(0.05)


# Select the number of players
sense.show_message("PLAYERS")

player_count = 2
sense.show_letter(str(player_count))

while True:
    confirmed = False

    for event in sense.stick.get_events():
        if event.action == "pressed":

            # Up increases the number of players
            if event.direction == "up":
                player_count = min(5, player_count + 1)
                sense.show_letter(str(player_count))

            # Down decreases the number of players
            elif event.direction == "down":
                player_count = max(2, player_count - 1)
                sense.show_letter(str(player_count))

            # Center confirms player count
            elif event.direction == "middle":
                confirmed = True
                break

    if confirmed:
        break

    time.sleep(0.05)


# Initial dice rolls with no duplicate numbers
roll_scores = [0] * player_count

# Available dice numbers
available_numbers = [1, 2, 3, 4, 5, 6]

for player in range(player_count):
    sense.show_message("P" + str(player + 1) + " ROLL")

    # Wait for the player to shake the Sense HAT
    wait_for_shake(player)

    # Choose a number that has not been rolled
    dice = random.choice(available_numbers)

    # Remove the number so it cannot be used again
    available_numbers.remove(dice)

    # Save the player's score
    roll_scores[player] = dice

    # Display the assigned number
    sense.show_letter(
        str(dice),
        text_colour=(255, 255, 255),
        back_colour=(0, 0, 0)
    )

    time.sleep(3)


# Rank players by dice rolls
ranked_players = sorted(
    range(player_count),
    key=lambda player: roll_scores[player],
    reverse=True
)

# Prepare turn order
turn_order = [None] * player_count

# Joystick directions based on the rotated case
directions = {
    "left": 0,   # First
    "up": 1,     # Second
    "right": 2,  # Third
    "down": 3    # Fourth
}

# Fifth position is automatically assigned
if player_count == 5:
    players_choosing = 4
else:
    players_choosing = player_count


# Choose turn positions
for player in ranked_players[:players_choosing]:
    available_positions = []

    for position in range(players_choosing):
        if turn_order[position] is None:
            available_positions.append(position)

    selected_position = available_positions[0]

    sense.show_message(
        "P" + str(player + 1) + " PICK"
    )

    if player == 1:
        text_color = (0, 0, 0)
    else:
        text_color = (255, 255, 255)

    sense.show_letter(
        str(selected_position + 1),
        text_colour=text_color,
        back_colour=player_colors[player]
    )

    while True:
        confirmed = False

        for event in sense.stick.get_events():
            if event.action == "pressed":

                if event.direction in directions:
                    new_position = directions[event.direction]

                    if (
                        new_position < players_choosing
                        and turn_order[new_position] is None
                    ):
                        selected_position = new_position

                        sense.show_letter(
                            str(selected_position + 1),
                            text_colour=text_color,
                            back_colour=player_colors[player]
                        )

                elif event.direction == "middle":
                    turn_order[selected_position] = player
                    confirmed = True
                    break

        if confirmed:
            break

        time.sleep(0.05)


# Automatically assign any remaining positions
for player in ranked_players:
    if player not in turn_order:
        for position in range(player_count):
            if turn_order[position] is None:
                turn_order[position] = player
                break


# Start the game
current_turn = 0
active_player = turn_order[current_turn]

start_time = time.monotonic()

sense.clear()

# Clear any joystick events from setup
sense.stick.get_events()


# Main game loop
while True:
    current_time = time.monotonic()

    # Check joystick events
    for event in sense.stick.get_events():

        if event.direction == "middle":

            # Button pressed: start measuring hold time
            if event.action == "pressed":
                if middle_press_start is None:
                    middle_press_start = time.monotonic()

            # Button released: distinguish short and long press
            elif event.action == "released":
                if middle_press_start is not None:

                    held_time = (
                        time.monotonic() - middle_press_start
                    )

                    middle_press_start = None

                    if held_time >= HOLD_SECONDS:
                        game_ended = True

                    else:
                        # Short press: next player's turn
                        current_turn = (
                            current_turn + 1
                        ) % player_count

                        active_player = turn_order[current_turn]

    # Detect long press without waiting for release
    if middle_press_start is not None:
        held_time = (
            time.monotonic() - middle_press_start
        )

        if held_time >= HOLD_SECONDS:
            game_ended = True
            middle_press_start = None

    # End game manually
    if game_ended:
        sense.clear()

        sense.show_message(
            "GAME OVER",
            text_colour=(255, 255, 255),
            back_colour=(255, 0, 0),
            scroll_speed=0.08
        )

        sense.clear()
        break

    # Calculate remaining time
    elapsed_time = current_time - start_time

    remaining_time = max(
        0,
        game_time - int(elapsed_time)
    )

    minutes = remaining_time // 60
    seconds = remaining_time % 60

    # Stop when countdown reaches zero
    if remaining_time == 0:
        sense.clear()

        sense.show_message(
            "TIME!",
            text_colour=(255, 255, 255),
            back_colour=(255, 0, 0)
        )

        sense.clear()
        break

    # Check for shaking
    acceleration = sense.get_accelerometer_raw()

    if previous_acceleration is not None:

        shake_amount = (
            abs(
                acceleration["x"] -
                previous_acceleration["x"]
            ) +
            abs(
                acceleration["y"] -
                previous_acceleration["y"]
            ) +
            abs(
                acceleration["z"] -
                previous_acceleration["z"]
            )
        )

        if (
            shake_amount > 0.8
            and current_time - last_shake > shake_cooldown
            and current_time >= dice_end_time
        ):
            dice = random.randint(1, 6)

            sense.clear()

            sense.show_letter(
                str(dice),
                text_colour=(255, 255, 255),
                back_colour=(0, 0, 0)
            )

            dice_end_time = (
                current_time + dice_display_time
            )

            last_shake = current_time

    previous_acceleration = acceleration

    # Restore timer after dice display
    if current_time >= dice_end_time:
        display_timer(minutes, active_player)

    time.sleep(0.05)
