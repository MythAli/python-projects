# Import Modules:
import os
import pygame as pg
import random
import math


# Initiate font and mixer(sound):
if pg.font:
    pg.font.init()
else:
    print("Warning, fonts disabled")
    
if pg.mixer:
    pg.mixer.init()
else:
    print("Warning, sound disabled")
    
    
# Get assets directory:
main_dir = os.path.split(os.path.abspath(__file__))[0]
asset_dir = os.path.join(main_dir, "assets")

# Create the screen
WIDTH, HEIGHT = 900, 500 # Keep scales even numbers
WIN = pg.display.set_mode((WIDTH, HEIGHT))

# Set caption name:
pg.display.set_caption("Bounce")


# Constants:
GAME_SPEED = 2
FPS = 120
WHITE = (255, 255, 255)
BLACK = (0,0,0)

BALL_RADIUS = 12 # Keep even (Maybe doesn't matter because the diameter will be even)
BALL_VEL = 5 * GAME_SPEED # The width has to be divisible by the ball velocity so that the ball doesn't go over the sticks

STICK_WIDTH = 10 # keep even (to set odd, set STICK_X to odd as well)
STICK_HEIGHT = 100
STICK_X = 30 # keep even (to set odd, set STICK_WIDTH to odd as well)
STICK_Y = (HEIGHT - STICK_HEIGHT)//2
STICK_VEL = 6 * GAME_SPEED

# BORDER_LEFT = pg.Rect(-1, 0, 1, HEIGHT)
# BORDER_RIGHT = pg.Rect(WIDTH, 0, 1, HEIGHT)
BORDER_TOP = pg.Rect(0, -1, WIDTH, 1)
BORDER_BOTTOM = pg.Rect(0, HEIGHT, WIDTH, 1)


# Load image function:
def load_image(name, colorkey=None, scale=1):
    fullname = os.path.join(asset_dir, name)
    image = pg.image.load(fullname)

    size = image.get_size()
    size = (size[0] * scale, size[1] * scale)
    image = pg.transform.scale(image, size)

    image = image.convert()
    if colorkey is not None:
        if colorkey == -1:
            colorkey = image.get_at((0, 0))
        image.set_colorkey(colorkey, pg.RLEACCEL)
    return image, image.get_rect()


# Load sound function:
def load_sound(name):
    class NoneSound:
        def play(self):
            pass

    if not pg.mixer or not pg.mixer.get_init():
        return NoneSound()

    fullname = os.path.join(asset_dir, name)
    sound = pg.mixer.Sound(fullname)

    return sound


def draw_window(ball_coords, right_stick, left_stick):
    WIN.fill(WHITE)
    
    
    pg.draw.circle(WIN, BLACK, (ball_coords['x'], ball_coords['y']), BALL_RADIUS)
    
    pg.draw.rect(WIN, BLACK, right_stick)
    pg.draw.rect(WIN, BLACK, left_stick)
    
    pg.display.update()
    
def handle_ball(ball_coords, ball_vels, right_stick, left_stick, target_y):
    diameter = BALL_RADIUS*2
    circle_rect = pg.Rect(ball_coords['x'] - BALL_RADIUS, ball_coords['y'] - BALL_RADIUS , diameter, diameter)
    
    if  circle_rect.colliderect(right_stick):
        ball_vels['x'] = -ball_vels['x']
        target_y[0] = get_target_y_left(ball_coords, ball_vels['y'])
    if  circle_rect.colliderect(left_stick):
        ball_vels['x'] = -ball_vels['x']
        target_y[0] = get_target_y_right(ball_coords, ball_vels['y'])
        
    if  circle_rect.colliderect(BORDER_TOP) or circle_rect.colliderect(BORDER_BOTTOM):
        ball_vels['y'] = -ball_vels['y']
        
    # if  circle_rect.colliderect(BORDER_LEFT) or circle_rect.colliderect(BORDER_RIGHT):
    #     ball_vels['x'] = -ball_vels['x'] # TODO: GAME OVER
        
        
    ball_coords['x'] += ball_vels['x']
    ball_coords['y'] += ball_vels['y']
    
def get_target_y(ball_coords, ball_vel_y, distance_between):
    ball_vel_y_hyp, y = ball_vel_y, ball_coords['y']
    steps = math.ceil(distance_between / BALL_VEL)
    target_y = 0
    while True:
        if ball_vel_y_hyp > 0:
            steps_to_bottom = math.ceil((HEIGHT-y-BALL_RADIUS) / BALL_VEL)
            if steps > steps_to_bottom:
                steps -= steps_to_bottom
                y += ball_vel_y_hyp * steps_to_bottom
                ball_vel_y_hyp = -ball_vel_y_hyp
            else:
                target_y = ball_vel_y_hyp * steps
                break
                
        if ball_vel_y_hyp < 0:
            steps_to_top = math.ceil((y-BALL_RADIUS) / BALL_VEL)
            if steps > steps_to_top:
                steps -= steps_to_top
                y += ball_vel_y_hyp * steps_to_top
                ball_vel_y_hyp = -ball_vel_y_hyp
            else:
                target_y = HEIGHT + (ball_vel_y_hyp * steps)
                break
    # To prevent sticks from exiting borders:
    if target_y + (STICK_HEIGHT/2) > HEIGHT:
        target_y = HEIGHT - (STICK_HEIGHT/2)
    if target_y < (STICK_HEIGHT/2):
        target_y = (STICK_HEIGHT/2)
    return target_y

def get_target_y_left(ball_coords, ball_vel_y):
    distance_between = ball_coords['x'] - BALL_RADIUS - STICK_X - STICK_WIDTH
    return get_target_y(ball_coords, ball_vel_y, distance_between)

def get_target_y_right(ball_coords, ball_vel_y):
    distance_between = WIDTH - STICK_WIDTH - STICK_X - ball_coords['x'] - BALL_RADIUS
    return get_target_y(ball_coords, ball_vel_y, distance_between)  


def handle_stick(target_y, stick):
    if target_y > stick.y + (STICK_HEIGHT/2):
        if target_y - stick.y - (STICK_HEIGHT/2) > STICK_VEL:
            stick.y += STICK_VEL
        else:
            stick.y = target_y - (STICK_HEIGHT/2)
    elif target_y < stick.y + (STICK_HEIGHT/2):
        if stick.y + (STICK_HEIGHT/2) - target_y > STICK_VEL:
            stick.y -= STICK_VEL
        else:
            stick.y = target_y - (STICK_HEIGHT/2)
        


def main():
    clock = pg.time.Clock()
    run = True
    
    # Randomize ball start
    BALL_VELS = {
        'x': BALL_VEL * (-1, 1)[random.randint(0,1)],
        'y': BALL_VEL * (-1, 1)[random.randint(0,1)]
    }
    
    # Initiate the ball's y position:
    target_y = [0] # So we have a mutable value
    
    right_stick = pg.Rect(WIDTH - STICK_X - STICK_WIDTH, STICK_Y, STICK_WIDTH, STICK_HEIGHT)
    left_stick = pg.Rect(STICK_X, STICK_Y, STICK_WIDTH, STICK_HEIGHT)
    ball_coords = {
        'x': WIDTH/2,
        'y': random.randint(BALL_RADIUS, HEIGHT - BALL_RADIUS)
        }
    
    # Getting the target "Y" the first time:
    if BALL_VELS['x'] < 0:
        target_y[0] = get_target_y_left(ball_coords, BALL_VELS['y'])
    else:
        target_y[0] = get_target_y_right(ball_coords, BALL_VELS['y'])
    
    
    
    while run:
        clock.tick(FPS)  # This will control the speed of our while loop (60fps)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                # The QUIT event is when we press "x" in the window
                run = False
        
        
        handle_ball(ball_coords, BALL_VELS, right_stick, left_stick, target_y)
        
        if (BALL_VELS['x'] > 0):
            handle_stick(target_y[0], right_stick)
        else:
            handle_stick(target_y[0], left_stick)
        
        draw_window(ball_coords, right_stick, left_stick)
    
    pg.quit()
    # main()
    
if __name__ == "__main__":
    main()