def get_snake_length(snake):

    # Get all body parts of the snake.
    body = snake.get_body()

    # Count the body parts.
    body_length = len(body)

    # Add the head to the body length.
    total_length = body_length + 1

    return total_length

def get_winner(player1_alive, player2_alive,
               player1_length, player2_length):

    # Both players are alive.
    if player1_alive and player2_alive:
        return None

    # Both players are dead.
    if not player1_alive and not player2_alive:

        if player1_length > player2_length:
            return 1

        if player2_length > player1_length:
            return 2

        # Both snakes have the same length.
        return 0

    # Only player 1 is alive.
    if player1_alive:

        if player1_length > player2_length:
            return 1

        return None

    # Only player 2 is alive.
    if player2_alive:

        if player2_length > player1_length:
            return 2

        return None
