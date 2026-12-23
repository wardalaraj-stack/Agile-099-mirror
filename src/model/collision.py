import random

def position_is_occupied(position, occupied_positions):
    #is the position opcubied by snake/obstical/enemy/otherplayer 
    return position in occupied_positions


def snake_hits_body(head, body):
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

def hits_obstacle(snakeHead, obstacle):
    return (snakeHead) == obstacle

def head_to_head_collision(players):
    for i in range(len(players)):
        for j in range(len(players)):
            if not i == j:
                if (players[i].get_snake().get_head() == players[j].get_snake().get_head() 
                    or (players[i].get_snake().get_head()[0] + players[i].get_snake().get_direction()[0] 
                    and players[i].get_snake().get_head()[1] + players[i].get_snake().get_direction()[0]) == players[j].get_snake().get_head()):
                    return True
                else:
                    return False

def softwall_warp(snakehead_possition, direction, cell_width, cell_hight):
    new_x = snakehead_possition[0] + (-1 * direction[0] * cell_width)
    new_y = snakehead_possition[1] + (-1 * direction[1] * cell_hight)
    return (new_x, new_y)


def random_position(board):
    return (random.randrange(0, board.width), random.randrange(0, board.height))


def find_free_spot(board, snake_head, snake_body, food, powerUp, obstacle):
    occupied = [snake_head] + snake_body
    occupied += food
    occupied += powerUp
    occupied = obstacle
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
