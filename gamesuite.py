import pygame
import random
import time
import sys

# Initialize pygame
pygame.init()

# ==================== COLORS ==================== These are for colors only, does not show effect other than color
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
GRAY = (50, 50, 50)
CYAN = (0, 255, 255)

# ==================== WINDOW SETTINGS ==================== Only for the window setting running in the game 
WINDOW_X = 800
WINDOW_Y = 600

game_window = pygame.display.set_mode((WINDOW_X, WINDOW_Y))
pygame.display.set_caption('🎮 Python Game Suite - 4 Games!')
fps_clock = pygame.time.Clock()

# ==================== FONTS ==================== These are only for the fonts of the game, any font running in this game is in this code
title_font = pygame.font.SysFont('arial', 48, bold=True)
score_font = pygame.font.SysFont('arial', 28, bold=True)
menu_font = pygame.font.SysFont('arial', 32, bold=True)
small_font = pygame.font.SysFont('arial', 20)

# ==================== UTILITY FUNCTIONS ==================== These are the basic function to run the program
def draw_title(text="PYTHON GAME SUITE"):
    title_text = title_font.render(text, True, GREEN)
    game_window.blit(title_text, (WINDOW_X//2 - title_text.get_width()//2, 10))

def show_score(score, x_pos=WINDOW_X - 120):
    score_text = score_font.render(f'Score: {score}', True, WHITE)
    game_window.blit(score_text, (x_pos, 10))

def draw_button(text, x, y, width, height, color, hover_color):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    
    if x < mouse[0] < x + width and y < mouse[1] < y + height:
        pygame.draw.rect(game_window, hover_color, (x, y, width, height))
        if click[0] == 1:
            return True
    else:
        pygame.draw.rect(game_window, color, (x, y, width, height))
    
    pygame.draw.rect(game_window, WHITE, (x, y, width, height), 2)
    
    text_surf = small_font.render(text, True, WHITE)
    game_window.blit(text_surf, (x + width//2 - text_surf.get_width()//2, 
                                   y + height//2 - text_surf.get_height()//2))
    return False

def game_over_screen(final_score, game_name):
    while True:
        game_window.fill(GRAY)
        
        over_text = title_font.render('GAME OVER!', True, RED)
        game_window.blit(over_text, (WINDOW_X//2 - over_text.get_width()//2, 150))
        
        game_text = menu_font.render(game_name, True, YELLOW)
        game_window.blit(game_text, (WINDOW_X//2 - game_text.get_width()//2, 220))
        
        score_text = score_font.render(f'Final Score: {final_score}', True, WHITE)
        game_window.blit(score_text, (WINDOW_X//2 - score_text.get_width()//2, 280))
        
        restart_btn = draw_button('RESTART', WINDOW_X//2 - 220, 360, 200, 50, GREEN, DARK_GREEN)
        menu_btn = draw_button('MAIN MENU', WINDOW_X//2 + 20, 360, 200, 50, BLUE, (0, 80, 200))
        
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        if restart_btn:
            return 'restart'
        if menu_btn:
            return 'menu'
        
        time.sleep(0.05)

# ==================== GAME 1: SNAKE ====================
def snake_game():
    BLOCK_SIZE = 20
    snake_speed = 12
    
    snake_position = [100, 100]
    snake_body = [[100, 100], [80, 100], [60, 100]]
    
    fruit_position = [random.randrange(2, WINDOW_X//BLOCK_SIZE-2) * BLOCK_SIZE,
                      random.randrange(2, WINDOW_Y//BLOCK_SIZE-2) * BLOCK_SIZE]
    fruit_spawn = True
    
    direction = 'RIGHT'
    change_to = direction
    score = 0
    game_fps = pygame.time.Clock()
    
    while True:
        game_window.fill(BLACK)
        draw_title('🐍 SNAKE')
        show_score(score)
        
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP: change_to = 'UP'
                if event.key == pygame.K_DOWN: change_to = 'DOWN'
                if event.key == pygame.K_LEFT: change_to = 'LEFT'
                if event.key == pygame.K_RIGHT: change_to = 'RIGHT'
                if event.key == pygame.K_ESCAPE: return 0
        
        if change_to == 'UP' and direction != 'DOWN': direction = 'UP'
        if change_to == 'DOWN' and direction != 'UP': direction = 'DOWN'
        if change_to == 'LEFT' and direction != 'RIGHT': direction = 'LEFT'
        if change_to == 'RIGHT' and direction != 'LEFT': direction = 'RIGHT'
        
        if direction == 'UP': snake_position[1] -= BLOCK_SIZE
        if direction == 'DOWN': snake_position[1] += BLOCK_SIZE
        if direction == 'LEFT': snake_position[0] -= BLOCK_SIZE
        if direction == 'RIGHT': snake_position[0] += BLOCK_SIZE
        
        snake_body.insert(0, list(snake_position))
        
        if snake_position[0] == fruit_position[0] and snake_position[1] == fruit_position[1]:
            score += 10
            fruit_spawn = False
        else:
            snake_body.pop()
        
        if not fruit_spawn:
            fruit_position = [random.randrange(2, WINDOW_X//BLOCK_SIZE-2) * BLOCK_SIZE,
                              random.randrange(2, WINDOW_Y//BLOCK_SIZE-2) * BLOCK_SIZE]
            fruit_spawn = True
        
        pygame.draw.rect(game_window, RED, (fruit_position[0], fruit_position[1], BLOCK_SIZE, BLOCK_SIZE))
        
        for i, pos in enumerate(snake_body):
            color = DARK_GREEN if i == 0 else GREEN
            pygame.draw.rect(game_window, color, (pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE))
        
        if snake_position[0] < 0 or snake_position[0] > WINDOW_X - BLOCK_SIZE:
            return game_over_screen(score, 'Snake')
        if snake_position[1] < 0 or snake_position[1] > WINDOW_Y - BLOCK_SIZE:
            return game_over_screen(score, 'Snake')
        
        for block in snake_body[1:]:
            if snake_position[0] == block[0] and snake_position[1] == block[1]:
                return game_over_screen(score, 'Snake')
        
        pygame.display.update()
        game_fps.tick(snake_speed)

# ==================== GAME 2: PONG ====================
def pong_game():
    WIDTH, HEIGHT = WINDOW_X, WINDOW_Y
    paddle_width, paddle_height = 15, 100
    paddle_speed = 8
    ball_radius = 10
    ball_speed = 6
    
    paddle1_y = HEIGHT//2 - paddle_height//2
    paddle2_y = HEIGHT//2 - paddle_height//2
    ball_x, ball_y = WIDTH//2, HEIGHT//2
    ball_x_dir, ball_y_dir = 1, -1
    score1, score2 = 0, 0
    
    while True:
        game_window.fill(BLACK)
        draw_title('🏓 PONG')
        
        score_text = score_font.render(f'{score1}   |   {score2}', True, WHITE)
        game_window.blit(score_text, (WINDOW_X//2 - score_text.get_width()//2, 10))
        
        pygame.draw.line(game_window, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT), 2)
        pygame.draw.rect(game_window, GREEN, (10, paddle1_y, paddle_width, paddle_height))
        pygame.draw.rect(game_window, GREEN, (WIDTH - 10 - paddle_width, paddle2_y, paddle_width, paddle_height))
        pygame.draw.circle(game_window, YELLOW, (ball_x, ball_y), ball_radius)
        
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w: paddle1_y -= paddle_speed
                if event.key == pygame.K_s: paddle1_y += paddle_speed
                if event.key == pygame.K_UP: paddle2_y -= paddle_speed
                if event.key == pygame.K_DOWN: paddle2_y += paddle_speed
                if event.key == pygame.K_ESCAPE: return 0
        
        paddle1_y = max(0, min(HEIGHT - paddle_height, paddle1_y))
        paddle2_y = max(0, min(HEIGHT - paddle_height, paddle2_y))
        
        ball_x += ball_speed * ball_x_dir
        ball_y += ball_speed * ball_y_dir
        
        if ball_y <= 0 or ball_y >= HEIGHT: ball_y_dir *= -1
        
        if ball_x <= paddle_width + 10 and ball_y >= paddle1_y and ball_y <= paddle1_y + paddle_height:
            ball_x_dir *= -1
            ball_speed += 0.5
        if ball_x >= WIDTH - paddle_width - 10 and ball_y >= paddle2_y and ball_y <= paddle2_y + paddle_height:
            ball_x_dir *= -1
            ball_speed += 0.5
        
        if ball_x <= 0:
            score2 += 1
            ball_x, ball_y = WIDTH//2, HEIGHT//2
            ball_x_dir, ball_y_dir = 1, -1
            ball_speed = 6
        if ball_x >= WIDTH:
            score1 += 1
            ball_x, ball_y = WIDTH//2, HEIGHT//2
            ball_x_dir, ball_y_dir = 1, -1
            ball_speed = 6
        
        if score1 >= 5 or score2 >= 5:
            winner = "Player 1" if score1 >= 5 else "Player 2"
            return game_over_screen(max(score1, score2), f'Pong - {winner} Wins!')
        
        pygame.display.update()
        fps_clock.tick(60)

# ==================== GAME 3: TIC TAC TOE ==================== 
def tictactoe_game():
    board_size = 400
    cell_size = board_size // 3
    board = [[None]*3, [None]*3, [None]*3]
    XO = 'X'
    winner = None
    draw = False
    
    while True:
        game_window.fill(WHITE)
        draw_title('ⓧ⃝ TIC TAC TOE ⃝ⓞ')
        
        pygame.draw.line(game_window, BLACK, (board_size/3, 0), (board_size/3, board_size), 7)
        pygame.draw.line(game_window, BLACK, (board_size/3*2, 0), (board_size/3*2, board_size), 7)
        pygame.draw.line(game_window, BLACK, (0, board_size/3), (board_size, board_size/3), 7)
        pygame.draw.line(game_window, BLACK, (0, board_size/3*2), (board_size, board_size/3*2), 7)
        
        for r in range(3):
            for c in range(3):
                if board[r][c]:
                    color = GREEN if board[r][c] == 'X' else BLUE
                    center_x = c*cell_size + cell_size//2 + 30
                    center_y = r*cell_size + cell_size//2 + 30
                    if board[r][c] == 'X':
                        pygame.draw.circle(game_window, color, (center_x, center_y), 25, 5)
                    else:
                        pygame.draw.circle(game_window, color, (center_x, center_y), 25, 2)
        
        if winner:
            status_text = score_font.render(f"{winner} WON!", True, RED)
        elif draw:
            status_text = score_font.render("GAME DRAW!", True, YELLOW)
        else:
            status_text = small_font.render(f"{XO}'s Turn", True, BLACK)
        
        game_window.blit(status_text, (WINDOW_X//2 - status_text.get_width()//2, 450))
        pygame.display.update()
        
        if winner or draw:
            time.sleep(0.5)
            return game_over_screen(1, f'Tic Tac Toe - {winner if winner else "Draw"}')
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return 0
            if event.type == pygame.MOUSEBUTTONDOWN and not winner and not draw:
                x, y = event.pos
                
                if x < board_size/3: col = 1
                elif x < board_size/3*2: col = 2
                else: col = 3
                
                if y < board_size/3: row = 1
                elif y < board_size/3*2: row = 2
                else: row = 3
                
                if row and col and board[row-1][col-1] is None:
                    board[row-1][col-1] = XO
                    
                    if XO == 'X': XO = 'O'
                    else: XO = 'X'
                    
                    for row_check in range(3):
                        if board[row_check][0] == board[row_check][1] == board[row_check][2] and board[row_check][0]:
                            winner = board[row_check][0]
                    for col_check in range(3):
                        if board[0][col_check] == board[1][col_check] == board[2][col_check] and board[0][col_check]:
                            winner = board[0][col_check]
                    if board[0][0] == board[1][1] == board[2][2] and board[0][0]:
                        winner = board[0][0]
                    if board[0][2] == board[1][1] == board[2][0] and board[0][2]:
                        winner = board[0][2]
                    
                    if all([all(row) for row in board]) and not winner:
                        draw = True
        
        fps_clock.tick(30)

# ==================== GAME 4: SPACE SHOOTER (FIXED) ====================
def space_shooter_game():
    """Space Shooter - FIXED version with correct variable order"""
    # ALL variables defined FIRST 
    player_width, player_height = 50, 40
    alien_width, alien_height = 40, 30
    bullet_width, bullet_height = 10, 20
    player_x = WINDOW_X//2 - player_width//2
    player_y = WINDOW_Y - 60
    player_speed = 7
    bullet_speed = 10
    alien_speed = 3
    score = 0
    bullets = []
    aliens = []
    
    # Create initial aliens
    for i in range(3):
        aliens.append([random.randrange(0, WINDOW_X - alien_width), 
                      random.randrange(50, 150) + i*80])
    
    while True:
        game_window.fill((0, 0, 30))
        draw_title('🚀 SPACE SHOOTER')
        show_score(score)
        
        # Input handling FIRST (FIXED #2)
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    player_x -= player_speed
                if event.key == pygame.K_RIGHT:
                    player_x += player_speed
                if event.key == pygame.K_SPACE:
                    bullets.append([player_x + player_width//2, player_y])
                if event.key == pygame.K_ESCAPE:
                    return 0
        
        # Update player position
        player_x = max(0, min(WINDOW_X - player_width, player_x))
        
        # Draw player
        pygame.draw.rect(game_window, GREEN, (player_x, player_y, player_width, player_height))
        
        # Update and draw bullets
        for bullet in bullets:
            bullet[1] -= bullet_speed
            pygame.draw.rect(game_window, YELLOW, (bullet[0], bullet[1], bullet_width, bullet_height))
        
        # Remove bullets off screen
        bullets = [b for b in bullets if b[1] >= 0]
        
        # Update and draw aliens
        for alien in aliens:
            alien[0] += alien_speed
            if alien[0] > WINDOW_X - alien_width or alien[0] < 0:
                alien_speed *= -1
            
            pygame.draw.rect(game_window, RED, (alien[0], alien[1], alien_width, alien_height))
            
            # Bullet-alien collision 
            for bullet in bullets:
                if bullet[0] < alien[0] + alien_width and \
                   bullet[0] + bullet_width > alien[0] and \
                   bullet[1] < alien[1] + alien_height and \
                   bullet[1] + bullet_height > alien[1]:
                    bullets.remove(bullet)
                    alien[0] = -100
                    score += 10
                    
                    alive_aliens = [a for a in aliens if a[0] >= 0]
                    if len(alive_aliens) == 0:
                        aliens = []
                        for i in range(3):
                            aliens.append([random.randrange(0, WINDOW_X - alien_width), 
                                          random.randrange(50, 150) + i*80])
        
        # Player-alien collision 
        game_over = False
        for alien in aliens:
            if player_x < alien[0] + alien_width and \
               player_x + player_width > alien[0] and \
               player_y < alien[1] + alien_height and \
               player_y + player_height > alien[1]:
                game_over = True
                break
        
        if game_over:
            return game_over_screen(score, 'Space Shooter')
        
        pygame.display.update()
        fps_clock.tick(60)

# ==================== MAIN MENU ====================
def main_menu():
    while True:
        game_window.fill(GRAY)
        draw_title('PYTHON GAME SUITE')
        
        menu_text = menu_font.render('SELECT A GAME:', True, WHITE)
        game_window.blit(menu_text, (WINDOW_X//2 - menu_text.get_width()//2, 120))
        
        snake_btn = draw_button('🐍 SNAKE', WINDOW_X//2 - 180, 180, 360, 55, GREEN, DARK_GREEN)
        pong_btn = draw_button('🏓 PONG (2 Player)', WINDOW_X//2 - 180, 250, 360, 55, BLUE, (0, 80, 200))
        ttt_btn = draw_button('ⓧ TIC TAC TOE', WINDOW_X//2 - 180, 320, 360, 55, CYAN, (0, 200, 200))
        space_btn = draw_button('🚀 SPACE SHOOTER', WINDOW_X//2 - 180, 390, 360, 55, PURPLE, (100, 0, 100))
        
        quit_btn = draw_button('QUIT', WINDOW_X//2 - 180, 480, 360, 50, RED, (200, 0, 0))
        
        instructions = small_font.render('Arrow Keys + ESC | SPACE to shoot', True, WHITE)
        game_window.blit(instructions, (WINDOW_X//2 - instructions.get_width()//2, 550))
        
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        if snake_btn:
            result = snake_game()
            if result == 'menu': continue
            elif result == 'restart': continue
            else: break
        if pong_btn:
            result = pong_game()
            if result == 'menu': continue
            elif result == 'restart': continue
            else: break
        if ttt_btn:
            result = tictactoe_game()
            if result == 'menu': continue
            elif result == 'restart': continue
            else: break
        if space_btn:
            result = space_shooter_game()
            if result == 'menu': continue
            elif result == 'restart': continue
            else: break
        if quit_btn:
            break

if __name__ == "__main__":
    main_menu()
    pygame.quit()  