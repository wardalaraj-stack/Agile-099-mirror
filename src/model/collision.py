import random

def position_is_occupied(position, occupied_positions):
    #is the position opcubied by snake/obstical/enemy/otherplayer 
    return position in occupied_positions


def snake_hits_itself(head, body):
    collided = False
    for i in range(len(body)-1):
        if i != 0:
            if(head == body[i]):
                collided = True
                break
    return collided
        
def food_collision(foodPos, snakeHead):
    if(foodPos == snakeHead):
        return True
    else:
        return False
    
def power_collision(powerPos, snakeHead):
    if(powerPos == snakeHead):
        return True
    else:
        return False

def hits_obstacle(next_head, obstacles):
    #futer collision with obstical 
    return position_is_occupied(next_head, obstacles)


def hits_snake(next_head, other_head, other_body):
    #future collision with another player
    return position_is_occupied(next_head, [other_head, *other_body])

def snake_hits_other_snake(list_of_players):
    if(len(list_of_players)>1):
        for i in range(len(list_of_players)):
            for j in range(len(list_of_players)):
                if(i != j):
                    if(list_of_players[i].get_snake().get_head() == list_of_players[j].get_snake().get_head()):
                        return i
                    return None

def softwall_warp(snakehead_possition, direction, cell_width, cell_hight):
    new_x = snakehead_possition[0] + (-1 * direction[0] * cell_width)
    new_y = snakehead_possition[1] + (-1 * direction[1] * cell_hight)
    return (new_x, new_y)


def random_position(board):
    return (random.randrange(0, board.width), random.randrange(0, board.height))


def find_free_spot(board, snake_head, snake_body, food, powerUp):
    occupied = [snake_head] + snake_body
    occupied += food
    occupied += powerUp
    position = random_position(board)
    while position_is_occupied(position, occupied):
        position = random_position(board)
    return position

def hits_border(next_head, board):
    # Check if the snake's head is outside the board
    if board.contains(next_head):
        return False
    else:
        return True
