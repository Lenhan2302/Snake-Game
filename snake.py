import pygame
import random

pygame.init()

# Cài đặt màn hình
WIDTH, HEIGHT = 800, 600
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Màu sắc
BLACK, WHITE, RED, GREEN, YELLOW = (0, 0, 0), (255, 255, 255), (255, 0, 0), (0, 255, 0), (255, 255, 0)

# Thiết lập kích thước rắn và tốc độ
SNAKE_BLOCK, SNAKE_SPEED = 20, 5
high_score, clock = 0, pygame.time.Clock()
font = pygame.font.SysFont(None, 50)

# Hàm tạo màu ngẫu nhiên
def random_color():
    return random.choices(range(256), k=3)

# Vẽ con rắn lên màn hình
def draw_snake(snake_list):
    for x in snake_list:
        pygame.draw.rect(WINDOW, GREEN, [x[0], x[1], SNAKE_BLOCK, SNAKE_BLOCK])

# Hiển thị thông báo lên màn hình
def display_message(msg, color, y_offset=0):
    text = font.render(msg, True, color)
    WINDOW.blit(text, text.get_rect(center=(WIDTH / 2, HEIGHT / 3 + y_offset)))

# Màn hình bắt đầu trước khi vào game
def start_screen():
    while True:
        WINDOW.fill(BLACK)
        display_message("Snake Game", WHITE, -50)
        display_message("Press S to Start", WHITE, 10)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_s:
                return  # Thoát vòng lặp để vào game

# Vòng lặp chính của trò chơi
def game_loop():
    global high_score
    x, y, dx, dy = WIDTH // 2, HEIGHT // 2, 0, 0  # Vị trí và hướng di chuyển ban đầu
    snake, length = [], 1  # Danh sách các phần tử thân rắn và độ dài
    food = (random.randrange(0, WIDTH, SNAKE_BLOCK), random.randrange(0, HEIGHT, SNAKE_BLOCK))  # Tạo thức ăn
    food_color, special_food, special_timer = random_color(), None, 0  # Thức ăn và thức ăn đặc biệt
    game_over, paused = False, False  # Trạng thái game

    while not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_LEFT, pygame.K_RIGHT] and dx == 0:
                    dx, dy = (-SNAKE_BLOCK, 0) if event.key == pygame.K_LEFT else (SNAKE_BLOCK, 0)
                elif event.key in [pygame.K_UP, pygame.K_DOWN] and dy == 0:
                    dx, dy = (0, -SNAKE_BLOCK) if event.key == pygame.K_UP else (0, SNAKE_BLOCK)
                elif event.key == pygame.K_p:
                    paused = True  # Tạm dừng game

        # Xử lý khi tạm dừng
        while paused:
            WINDOW.fill(BLACK)
            display_message("Game Paused - Press R to Resume", WHITE, -50)
            display_message("Q to Quit, C to Restart", WHITE, 10)
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r: paused = False
                    elif event.key == pygame.K_q: pygame.quit(); quit()
                    elif event.key == pygame.K_c: game_loop()  # Khởi động lại game

        # Di chuyển con rắn
        x += dx
        y += dy

        # Kiểm tra nếu rắn chạm biên màn hình
        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_over = True

        # Xóa màn hình và vẽ lại các phần tử
        WINDOW.fill(BLACK)
        pygame.draw.circle(WINDOW, food_color, (food[0] + SNAKE_BLOCK // 2, food[1] + SNAKE_BLOCK // 2), SNAKE_BLOCK // 2)  # Vẽ thức ăn
        if special_food:
            pygame.draw.rect(WINDOW, YELLOW, [special_food[0], special_food[1], SNAKE_BLOCK, SNAKE_BLOCK])  # Vẽ thức ăn đặc biệt
        
        # Cập nhật thân rắn
        snake.append([x, y])
        if len(snake) > length:
            del snake[0]
        if any(segment == [x, y] for segment in snake[:-1]):  # Kiểm tra nếu rắn tự cắn đuôi
            game_over = True

        draw_snake(snake)  # Vẽ rắn
        WINDOW.blit(font.render(f"Score: {length - 1}", True, WHITE), (10, 10))  # Hiển thị điểm số

        # Kiểm tra nếu rắn ăn thức ăn
        if (x, y) == food:
            food = (random.randrange(0, WIDTH, SNAKE_BLOCK), random.randrange(0, HEIGHT, SNAKE_BLOCK))
            food_color, length = random_color(), length + 1
            # 20% cơ hội xuất hiện thức ăn đặc biệt
            if random.randint(1, 5) == 3 and not special_food:
                special_food = (random.randrange(0, WIDTH, SNAKE_BLOCK), random.randrange(0, HEIGHT, SNAKE_BLOCK))
                special_timer = 50  # Thời gian tồn tại của thức ăn đặc biệt
        
        # Kiểm tra nếu rắn ăn thức ăn đặc biệt
        if special_food and (x, y) == special_food:
            length, special_food = length + 5, None  # Ăn thức ăn đặc biệt sẽ tăng điểm nhanh
        if special_food:
            special_timer -= 1
            if special_timer <= 0:
                special_food = None  # Thức ăn đặc biệt biến mất nếu hết thời gian

        pygame.display.update()
        clock.tick(5 + (length - 1) // 3)  # Tăng tốc độ rắn dựa vào điểm số

    # Cập nhật điểm cao nhất
    if length - 1 > high_score:
        high_score = length - 1

    # Màn hình kết thúc khi thua
    WINDOW.fill(BLACK)
    display_message(f"Game Over! Score: {length - 1}", RED, -30)
    display_message(f"High Score: {high_score}", RED, 10)
    display_message("Press C to Restart or Q to Quit", WHITE, 50)
    pygame.display.update()
    
    # Chờ người chơi chọn tiếp tục hoặc thoát
    while True:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q: pygame.quit(); quit()
                if event.key == pygame.K_c: game_loop()

# Chạy màn hình bắt đầu và bắt đầu game
start_screen()
game_loop()
   