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
FPS = 60
WHITE = (255, 255, 255)
BLACK = (0,0,0)

BALL_RADIUS = 12 # Keep even (Maybe doesn't matter because the diameter will be even)
BALL_VEL = 5 # The width has to be divisible by the ball velocity so that the ball doesn't go over the sticks

STICK_WIDTH = 10 # keep even (to set odd, set STICK_X to odd as well)
STICK_HEIGHT = 100
STICK_X = 30 # keep even (to set odd, set STICK_WIDTH to odd as well)
STICK_Y = (HEIGHT - STICK_HEIGHT)//2
STICK_VEL = 6

BORDER_LEFT = pg.Rect(-1, 0, 1, HEIGHT)
BORDER_RIGHT = pg.Rect(WIDTH, 0, 1, HEIGHT)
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
    
def handle_ball(ball_coords, ball_vels, right_stick, left_stick, y_target):
    diameter = BALL_RADIUS*2
    circle_rect = pg.Rect(ball_coords['x'] - BALL_RADIUS, ball_coords['y'] - BALL_RADIUS , diameter, diameter)
    
    if  circle_rect.colliderect(right_stick):
        ball_vels['x'] = -ball_vels['x']
        y_target[0] = y_target_for_left(ball_coords, ball_vels['y'])
    if  circle_rect.colliderect(left_stick):
        ball_vels['x'] = -ball_vels['x']
        y_target[0] = y_target_for_right(ball_coords, ball_vels['y'])
        
    if  circle_rect.colliderect(BORDER_TOP) or circle_rect.colliderect(BORDER_BOTTOM):
        ball_vels['y'] = -ball_vels['y']
        
    if  circle_rect.colliderect(BORDER_LEFT) or circle_rect.colliderect(BORDER_RIGHT):
        ball_vels['x'] = -ball_vels['x'] # TODO: GAME OVER
        
        
    ball_coords['x'] += ball_vels['x']
    ball_coords['y'] += ball_vels['y']

def y_target_for_left(ball_coords, vel_y):
    vel_y_hyp = vel_y
    y = ball_coords['y']
    distance = ball_coords['x'] - BALL_RADIUS - STICK_X - STICK_WIDTH
    steps = math.ceil(distance / BALL_VEL)
    while True:
        if vel_y_hyp > 0:
            steps_to_bottom = math.ceil((HEIGHT-y-BALL_RADIUS) / BALL_VEL)
            if steps > steps_to_bottom:
                steps -= steps_to_bottom
                y += vel_y_hyp * steps_to_bottom
                vel_y_hyp = -vel_y_hyp
            else:
                return vel_y_hyp * steps
                
        if vel_y_hyp < 0:
            steps_to_top = math.ceil((y-BALL_RADIUS) / BALL_VEL)
            if steps > steps_to_top:
                steps -= steps_to_top
                y += vel_y_hyp * steps_to_top
                vel_y_hyp = -vel_y_hyp
            else:
                return HEIGHT + (vel_y_hyp * steps)

def y_target_for_right(ball_coords, vel_y):
    vel_y_hyp = vel_y
    y = ball_coords['y']
    distance = WIDTH - STICK_WIDTH - STICK_X - ball_coords['x'] - BALL_RADIUS
    steps = math.ceil(distance / BALL_VEL)
    while True:
        if vel_y_hyp > 0:
            steps_to_bottom = math.ceil((HEIGHT-y-BALL_RADIUS) / BALL_VEL)
            if steps > steps_to_bottom:
                steps -= steps_to_bottom
                y += vel_y_hyp * steps_to_bottom
                vel_y_hyp = -vel_y_hyp
            else:
                return vel_y_hyp * steps
                
        if vel_y_hyp < 0:
            steps_to_top = math.ceil((y-BALL_RADIUS) / BALL_VEL)
            if steps > steps_to_top:
                steps -= steps_to_top
                y += vel_y_hyp * steps_to_top
                vel_y_hyp = -vel_y_hyp
            else:
                return HEIGHT + (vel_y_hyp * steps)     


def handle_stick(y_target, stick):
    

    if y_target > stick.y + (STICK_HEIGHT/2):
        if y_target - stick.y - (STICK_HEIGHT/2) > STICK_VEL:
            stick.y += STICK_VEL
        else:
            stick.y = y_target - (STICK_HEIGHT/2)
    elif y_target < stick.y + (STICK_HEIGHT/2):
        if stick.y + (STICK_HEIGHT/2) - y_target > STICK_VEL:
            stick.y -= STICK_VEL
        else:
            stick.y = y_target - (STICK_HEIGHT/2)
        


def main():
    clock = pg.time.Clock()
    run = True
    
    # Randomize ball start
    BALL_VELS = {
        'x': BALL_VEL * (-1, 1)[random.randint(0,1)],
        'y': BALL_VEL * (-1, 1)[random.randint(0,1)]
    }
    
    # Initiate the ball's y position:
    y_target = [0] # So we have a mutable value
    
    right_stick = pg.Rect(WIDTH - STICK_X - STICK_WIDTH, STICK_Y, STICK_WIDTH, STICK_HEIGHT)
    left_stick = pg.Rect(STICK_X, STICK_Y, STICK_WIDTH, STICK_HEIGHT)
    ball_coords = {
        'x': WIDTH/2,
        'y': random.randint(BALL_RADIUS, HEIGHT - BALL_RADIUS)
        }
    
    # Getting the target "Y" the first time:
    if BALL_VELS['x'] < 0:
        y_target[0] = y_target_for_left(ball_coords, BALL_VELS['y'])
    else:
        y_target[0] = y_target_for_right(ball_coords, BALL_VELS['y'])
    
    
    
    while run:
        clock.tick(FPS)  # This will control the speed of our while loop (60fps)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                # The QUIT event is when we press "x" in the window
                run = False
        
        
        handle_ball(ball_coords, BALL_VELS, right_stick, left_stick, y_target)
        
        if (BALL_VELS['x'] > 0):
            handle_stick(y_target[0], right_stick)
        else:
            handle_stick(y_target[0], left_stick)
        
        draw_window(ball_coords, right_stick, left_stick)
    
    pg.quit()
    # main()
    
if __name__ == "__main__":
    main()