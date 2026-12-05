import pygame, math, asyncio

pygame.init()
pygame.font.init()

#global
screen_x = 500
screen_y = 500 
level = 1
tile_size = 50
gravity = 600
clock = pygame.time.Clock()
dialouge_x = 0
dialouge_y = 0
timer_seconds = 0

#player
player_x = 250
player_y = 250
player_speed = 1
player_radius = 16
player_weight = 1
top_speed = 1200
player_y_velocity = 0

spawn_player_x = 0
spawn_player_y = 0

mouseX = 0
mouseY = 0

#end circle
end_x = 0
end_y = 0
end_radius = 20

#colors
black = (0,0,0)
white = (255,255,255)
green = (0,255,0)
 
#start
font = pygame.font.Font(None, 24)
screen = pygame.display.set_mode((screen_x, screen_y))
history = []
running = True

#little level desginer because its quicker this way
# 0 = open space
# 1 = closed space
# 2 = start (player beginning)
# 3 = end
# 9 = text
# 4 = timer


grid_layout = {
    #1,2,3,4,5,6,7,8,9,10
    1:[ 
    [4,1,1,1,1,1,1,1,1,1], #1
    [1,1,1,1,1,1,1,1,1,1], #2
    [1,9,1,1,1,1,1,1,1,1], #3
    [1,1,1,1,1,1,1,1,1,1], #4
    [1,2,0,0,5,0,0,0,3,1], #5
    [1,1,1,1,1,1,1,1,1,1], #6
    [1,1,1,1,1,1,1,1,1,1], #7
    [1,1,1,1,1,1,1,1,1,1], #8
    [1,1,1,1,1,1,1,1,1,1], #9
    [1,1,1,1,1,1,1,1,1,1], #10
    ],
    2:[ 
    [4,1,1,1,1,1,1,1,1,1], #1
    [1,0,0,0,5,0,0,0,0,1], #2
    [1,0,0,0,0,0,0,0,0,1], #3
    [1,0,1,1,1,1,1,0,0,1], #4
    [1,0,1,1,1,1,1,0,2,1], #5
    [1,0,1,1,1,1,1,1,1,1], #6
    [1,0,1,1,1,1,1,1,1,1], #7
    [1,0,1,9,1,1,1,1,1,1], #8
    [1,3,1,1,1,1,1,1,1,1], #9
    [1,1,1,1,1,1,1,1,1,1], #10
    ],
    3:[ 
    [4,1,1,1,1,1,1,1,1,1], #1
    [1,1,1,9,1,1,1,1,1,1], #2
    [1,1,0,0,5,1,1,1,1,1], #3
    [1,1,0,0,0,0,1,1,1,1], #4
    [1,1,0,1,1,0,0,1,1,1], #5
    [1,1,0,1,1,1,0,0,1,1], #6
    [1,1,0,1,1,1,1,0,0,1], #7
    [1,1,0,1,1,1,1,1,0,1], #8
    [1,2,0,1,3,0,0,0,0,1], #9
    [1,1,1,1,1,1,1,1,1,1], #10
    ],
    4:[ 
    [4,1,1,1,1,1,1,1,1,1], #1
    [1,1,1,1,0,0,0,1,3,1], #2
    [1,1,1,0,0,1,0,1,0,1], #3
    [1,1,0,0,1,1,0,1,0,1], #4
    [1,0,0,1,0,5,0,1,0,1], #5
    [1,0,1,1,0,1,1,1,0,1], #6
    [1,0,0,1,0,0,0,0,0,1], #7
    [1,1,0,0,9,1,1,1,1,1], #8
    [1,1,1,0,2,1,1,1,1,1], #9
    [1,1,1,1,1,1,1,1,1,1], #10
    ],
    5:[ 
    [4,1,1,1,1,3,1,1,1,1], #1
    [1,1,1,1,1,0,1,1,2,1], #2
    [1,1,1,1,1,0,1,1,0,1], #3
    [1,1,1,5,0,0,1,1,0,1], #4
    [1,1,0,0,1,1,1,1,0,1], #5
    [1,1,1,0,0,1,1,1,0,1], #6
    [1,1,1,1,0,0,1,1,0,1], #7
    [1,1,1,1,1,0,0,1,0,1], #8
    [1,9,1,1,1,1,0,0,0,1], #9
    [1,1,1,1,1,1,1,1,1,1], #10
    ],
    6:[ 
    [1,1,1,1,1,1,1,1,1,1], #1
    [1,1,1,1,1,1,1,1,1,1], #2
    [1,1,1,1,1,1,1,1,1,1], #3
    [9,1,1,1,1,1,1,1,1,1], #4
    [1,1,1,1,1,1,1,1,1,1], #5
    [1,2,1,1,4,1,1,1,3,1], #6
    [1,1,1,1,1,1,1,1,1,1], #7
    [1,1,1,1,1,1,1,1,1,1], #8
    [1,1,1,1,1,1,1,1,1,1], #9
    [1,1,1,1,1,1,1,1,1,1], #10
    ],
}


dialouge = [
    "Pull back and let go to fling! R = restart", #level 1
    "I guess that works too..", #level 2
    "Woah that was sick!", #and so on
    "Theres a ton of curves..", 
    "Last one!",
    "Not bad! Lets see if you can do better...",
]

#functions 
def draw_level():
    global level, player_x, player_y, end_x, end_y, spawn_player_x, spawn_player_y, dialouge_x, dialouge_y, story_index, story_start

    grid = grid_layout.get(level)

    
    open_tile = pygame.Surface((tile_size,tile_size))
    open_tile.fill((245, 222, 179))
    
    closed_tile = pygame.Surface((tile_size,tile_size))
    closed_tile.fill(black)

    for row_stuff, row in enumerate(grid):
            for collumn_stuff, tile in enumerate(row):
                x = collumn_stuff * tile_size
                y = row_stuff * tile_size
                if tile == 1 or tile == 9 or tile == 4:
                    screen.blit(wall, (x,y), (x, y, tile_size, tile_size))
                    if tile == 9:
                        dialouge_x = x
                        dialouge_y = y
                    if tile == 4:
                        timer_x = x
                        timer_y = y
                else:
                    screen.blit(open_tile, (x,y))
                    if tile == 2:
                        spawn_player_x = x + tile_size/2
                        spawn_player_y = y + tile_size/2
                    elif tile == 3:
                        end_x = x + tile_size/2
                        end_y = y + tile_size/2
                        goal_color = green if apples_left() == 0 else (150, 150, 150)
                        pygame.draw.circle(screen, goal_color, (x + tile_size/2, y + tile_size/2), end_radius)
                    elif tile == 5:
                        pygame.draw.circle(screen, (210, 30, 30), (x + tile_size/2, y + tile_size/2 + 3), 11)
                        pygame.draw.line(screen, (90, 55, 20), (x + tile_size/2, y + tile_size/2 - 8), (x + tile_size/2 + 3, y + tile_size/2 - 14), 3)
    text_rendered = font.render(dialouge[level-1], True, white)
    screen.blit(text_rendered, (dialouge_x + tile_size/3,dialouge_y + tile_size/3))
    timer_rendered = font.render(str(round(timer_seconds, 2)), True, white)
    screen.blit(timer_rendered, (timer_x + tile_size/3,timer_y + tile_size/3))
def apples_left():
    return sum(row.count(5) for row in grid_layout[level])

def level_start():
    global player_x, player_y
    player_x = spawn_player_x
    player_y = spawn_player_y

def is_walls(x,y):
    player_to_grid_x = math.floor(x / tile_size)
    player_to_grid_y = math.floor(y / tile_size)

    if player_to_grid_x < 0 or player_to_grid_x > 9 or player_to_grid_y < 0 or player_to_grid_y > 9:
        return True
    else:
        num = grid_layout[level][player_to_grid_y][player_to_grid_x]
        if num == 0 or num == 2 or num == 3 or num == 5:#these are all open spaces
            return False          
    return True

dragging = False 
drag_start = pygame.Vector2 (0, 0)
roll = 0
ball_vel = pygame.Vector2(0, 0)

sheet = pygame.image.load("Assets/hamstersheet.png") .convert_alpha()
wall = pygame.transform.scale(pygame.image.load("Assets/brick.png").convert_alpha(), (screen_x, screen_y)) 
frames = [
 sheet.subsurface((0, 0, 32, 32)),
    sheet.subsurface((32, 0, 32, 32)),  
    sheet.subsurface((32, 32, 32, 32)),  
    sheet.subsurface((0, 32, 32, 32)),
]
intro_frames = [
pygame.image.load("Assets/hedgehoghandup.png") .convert_alpha(),
pygame.image.load("Assets/hedgehoghanddown.png") .convert_alpha(),




]
w, h = intro_frames[0].get_size ()
s = min(350 / w, 300 / h)
intro_frames = [pygame.transform.smoothscale(f, (int(w * s), int(h * s))) for f in intro_frames]

title_font = pygame.font.Font(None, 52)
small_font = pygame.font.Font(None, 28)
state = "intro"


snd_pop = pygame.mixer.Sound("Assets/pop.ogg")
snd_launch = pygame.mixer.Sound("Assets/launch.ogg")
snd_bounce = pygame.mixer.Sound("Assets/bounce.ogg")
snd_win = pygame.mixer.Sound("Assets/win.ogg")
snd_pop.set_volume(0.5)
snd_launch.set_volume(0.6)
snd_bounce.set_volume(0.5)
snd_win.set_volume(0.5)
pygame.mixer.music.load("Assets/music.ogg")
pygame.mixer.music.set_volume(0.4)

story_lines = [
    "Long ago, people told a strange tale about hedgehogs...",
    "Every autumn, when the apples fell, a hedgehog would roll through the orchard.",
    "The apples stuck to its spines, and it carried the harvest home.",
    "Even the ancient Romans wrote about it.",
    "This is the story of one very determined hedgehog.",
]
story_index = 0
story_start = 0

def wrap_text(text, font, width):
    words = text.split(" ")
    lines, current = [], ""
    for word in words:
        test = word if current == "" else current + " " + word
        if font.size(test)[0] <= width:
            current = test
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return lines


draw_level()
level_start()
async def main():
    global running, dragging, drag_start, ball_vel, history, player_x, player_y, roll, level, timer_seconds, state, story_index, story_start
    while running == True:
        await asyncio.sleep(0)
        dt = clock.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif state == "intro":
                if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                    state = "story"
                    story_start = pygame.time.get_ticks()
                    pygame.mixer.music.play(-1)
            elif state == "story":
                if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                    chars = (pygame.time.get_ticks() - story_start) // 35
                    if chars < len(story_lines[story_index]):
                        story_start = -100000
                    else:
                        story_index += 1
                        story_start = pygame.time.get_ticks()
                        if story_index >= len(story_lines):
                            state = "play"
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                level_start()
                ball_vel.update(0, 0)
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                dragging = True
                drag_start = pygame.Vector2(event.pos)
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1 and dragging:
                dragging = False
                ball_vel = (drag_start - pygame.Vector2(event.pos)) * 5
                if ball_vel.length() > top_speed:
                    ball_vel.scale_to_length(top_speed)
                snd_launch.play()

        if state == "intro":
            screen.fill(black)
            frame = intro_frames[(pygame.time.get_ticks() // 250) % len(intro_frames)]
            screen.blit(frame, frame.get_rect(center=(screen_x / 2, screen_y / 2)))
            title = title_font.render("Hurlin Hedgehogs", True, white)
            screen.blit(title, title.get_rect(center=(screen_x / 2, 50)))
            hint = small_font.render("press to start", True, white)
            screen.blit(hint, hint.get_rect(center=(screen_x / 2, screen_y - 40)))
            pygame.display.flip()
            continue

        if state == "story":
            screen.fill(black)
            spin = frames[(pygame.time.get_ticks() // 120) % 4]
            spin = pygame.transform.scale(spin, (64, 64))
            screen.blit(spin, spin.get_rect(center=(screen_x / 2, 140)))
            chars = (pygame.time.get_ticks() - story_start) // 35
            full_lines = wrap_text(story_lines[story_index], small_font, 440)
            for i, l in enumerate(full_lines):
                shown = l[:max(0, chars)]
                chars -= len(l) + 1
                text = small_font.render(shown, True, white)
                screen.blit(text, text.get_rect(center=(screen_x / 2, 240 + i * 32)))
            hint = small_font.render("click to continue", True, (150, 150, 150))
            screen.blit(hint, hint.get_rect(center=(screen_x / 2, screen_y - 40)))
            pygame.display.flip()
            continue

        ball_vel.y += gravity * dt
        new_x = player_x + ball_vel.x * dt
        if ball_vel.x > 0:
            edge_x = new_x + player_radius
        else:
            edge_x = new_x - player_radius
        if is_walls(edge_x, player_y):
            if abs(ball_vel.x) > 80:
                snd_bounce.play()
            ball_vel.x *= -0.8
        else:
            player_x = new_x
        new_y = player_y + ball_vel.y * dt
        if ball_vel.y > 0:
            edge_y = new_y + player_radius
        else:
            edge_y = new_y - player_radius
        if is_walls(player_x, edge_y):
            if ball_vel.y > 0:
                ball_vel.x *= 0.98
            if abs(ball_vel.y) > 120:
                snd_bounce.play()
            ball_vel.y *= -0.8
            if abs(ball_vel.y) < 30:
                ball_vel.y = 0
        else:
            player_y = new_y
        roll += ball_vel.x * dt
        frame_num = int(roll // 16) % 4
        col = int(player_x // tile_size)
        row = int(player_y // tile_size)
        if grid_layout[level][row][col] == 5:
            grid_layout[level][row][col] = 0
            snd_pop.play()

        if level != 6:
            timer_seconds += clock.get_time() / 1000
        draw_level()
        if apples_left() == 0 and math.hypot(player_x - end_x, player_y - end_y) <= end_radius + player_radius:
            level += 1
            snd_win.play()
            draw_level()
            level_start()
        screen.blit(frames[frame_num], (player_x - player_radius, player_y - player_radius))
        if dragging:
            mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
            aim_end = pygame.Vector2(player_x, player_y) + (drag_start - mouse_pos)
            pygame.draw.line(screen, (255, 230, 0), (player_x, player_y), aim_end, 3)
        pygame.display.flip()

    

asyncio.run(main())



