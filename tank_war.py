import pygame
import sys
import random
from enum import Enum

# 游戏常量定义
WINDOW_WIDTH = 832
WINDOW_HEIGHT = 832
GRID_SIZE = 32
MAP_WIDTH = WINDOW_WIDTH // GRID_SIZE  # 26
MAP_HEIGHT = WINDOW_HEIGHT // GRID_SIZE  # 26

# 颜色定义（经典坦克大战风格）
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
GREEN = (0, 255, 0)
BROWN = (165, 42, 42)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# 地形类型枚举
class TerrainType(Enum):
    EMPTY = 0
    BRICK = 1
    STEEL = 2
    GRASS = 3
    WATER = 4
    BASE = 5

# 方向枚举
class Direction(Enum):
    UP = 0
    DOWN = 1
    LEFT = 2
    RIGHT = 3

# 游戏状态枚举
class GameState(Enum):
    PLAYING = 0
    GAME_OVER = 1
    VICTORY = 2

# 地图数据（26x26）
MAP_DATA = [
    [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 2],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 2],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
    [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
]

class Bullet:
    """子弹类"""
    def __init__(self, x, y, direction, owner, speed=8):
        self.x = x
        self.y = y
        self.direction = direction
        self.owner = owner  # 'player' 或 'enemy'
        self.speed = speed
        self.width = 4
        self.height = 4
        self.color = YELLOW if owner == 'player' else RED

        # 调整子弹位置，使其从坦克中心发射
        self.adjust_position()

    def adjust_position(self):
        """调整子弹位置，使其从坦克中心发射"""
        tank_center_x = self.x + GRID_SIZE // 2
        tank_center_y = self.y + GRID_SIZE // 2

        if self.direction == Direction.UP:
            self.x = tank_center_x - self.width // 2
            self.y = self.y - self.height
        elif self.direction == Direction.DOWN:
            self.x = tank_center_x - self.width // 2
            self.y = self.y + GRID_SIZE
        elif self.direction == Direction.LEFT:
            self.x = self.x - self.width
            self.y = tank_center_y - self.height // 2
        elif self.direction == Direction.RIGHT:
            self.x = self.x + GRID_SIZE
            self.y = tank_center_y - self.height // 2

    def update(self):
        """更新子弹位置"""
        if self.direction == Direction.UP:
            self.y -= self.speed
        elif self.direction == Direction.DOWN:
            self.y += self.speed
        elif self.direction == Direction.LEFT:
            self.x -= self.speed
        elif self.direction == Direction.RIGHT:
            self.x += self.speed

    def draw(self, screen):
        """绘制子弹"""
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))

    def is_off_screen(self):
        """检查子弹是否超出屏幕"""
        return self.x < 0 or self.x > WINDOW_WIDTH or self.y < 0 or self.y > WINDOW_HEIGHT

class Tank:
    """坦克基类"""
    def __init__(self, x, y, direction=Direction.UP, color=YELLOW):
        self.start_x = x
        self.start_y = y
        self.x = x
        self.y = y
        self.direction = direction
        self.color = color
        self.width = GRID_SIZE
        self.height = GRID_SIZE
        self.speed = 2
        self.shot_cooldown = 0
        self.shot_interval = 30  # 约0.5秒（60FPS）
        self.alive = True
        self.invulnerable = 0  # 无敌时间（帧数）
        self.invulnerable_duration = 120  # 约2秒
        self.blink_interval = 10  # 闪烁间隔

    def reset(self):
        """重置坦克状态"""
        self.x = self.start_x
        self.y = self.start_y
        self.direction = Direction.UP
        self.alive = True
        self.invulnerable = self.invulnerable_duration

    def update(self):
        """更新坦克状态"""
        if self.shot_cooldown > 0:
            self.shot_cooldown -= 1

        if self.invulnerable > 0:
            self.invulnerable -= 1

    def move(self, dx, dy, game_map):
        """移动坦克"""
        if not self.alive:
            return

        # 计算新位置
        new_x = self.x + dx
        new_y = self.y + dy

        # 边界检测
        if new_x < 0 or new_x + self.width > WINDOW_WIDTH:
            return
        if new_y < 0 or new_y + self.height > WINDOW_HEIGHT:
            return

        # 地图碰撞检测
        if not self.check_collision(new_x, new_y, game_map):
            self.x = new_x
            self.y = new_y
            return True
        return False

    def check_collision(self, x, y, game_map):
        """检查坦克与地图的碰撞"""
        # 转换为网格坐标
        grid_x1 = x // GRID_SIZE
        grid_y1 = y // GRID_SIZE
        grid_x2 = (x + self.width - 1) // GRID_SIZE
        grid_y2 = (y + self.height - 1) // GRID_SIZE

        # 检查所有占据的网格
        for gy in range(grid_y1, grid_y2 + 1):
            for gx in range(grid_x1, grid_x2 + 1):
                if gy < 0 or gy >= MAP_HEIGHT or gx < 0 or gx >= MAP_WIDTH:
                    return True
                terrain = game_map[gy][gx]
                if terrain == TerrainType.STEEL or terrain == TerrainType.WATER:
                    return True
        return False

    def shoot(self):
        """发射子弹"""
        if not self.alive or self.shot_cooldown > 0:
            return None

        self.shot_cooldown = self.shot_interval
        return Bullet(self.x, self.y, self.direction, 'player' if isinstance(self, PlayerTank) else 'enemy')

    def take_damage(self):
        """受到伤害"""
        if self.invulnerable > 0:
            return False

        self.alive = False
        return True

    def draw(self, screen):
        """绘制坦克"""
        if not self.alive:
            return

        # 无敌时闪烁效果
        if self.invulnerable > 0 and (self.invulnerable // self.blink_interval) % 2 == 0:
            return

        # 绘制坦克主体
        pygame.draw.rect(screen, self.color, (self.x + 4, self.y + 4, self.width - 8, self.height - 8))
        pygame.draw.rect(screen, GRAY, (self.x + 8, self.y + 8, self.width - 16, self.height - 16))

        # 绘制炮管
        barrel_length = 12
        center_x = self.x + self.width // 2
        center_y = self.y + self.height // 2

        if self.direction == Direction.UP:
            pygame.draw.line(screen, self.color, (center_x, center_y), (center_x, center_y - barrel_length), 4)
        elif self.direction == Direction.DOWN:
            pygame.draw.line(screen, self.color, (center_x, center_y), (center_x, center_y + barrel_length), 4)
        elif self.direction == Direction.LEFT:
            pygame.draw.line(screen, self.color, (center_x, center_y), (center_x - barrel_length, center_y), 4)
        elif self.direction == Direction.RIGHT:
            pygame.draw.line(screen, self.color, (center_x, center_y), (center_x + barrel_length, center_y), 4)

class PlayerTank(Tank):
    """玩家坦克类"""
    def __init__(self, x, y):
        super().__init__(x, y, Direction.UP, YELLOW)
        self.lives = 3
        self.speed = 3

    def update(self, keys, game_map):
        """更新玩家坦克"""
        super().update()

        if not self.alive:
            return

        # 处理移动
        moved = False
        if keys[pygame.K_UP]:
            if self.move(0, -self.speed, game_map):
                self.direction = Direction.UP
                moved = True
        elif keys[pygame.K_DOWN]:
            if self.move(0, self.speed, game_map):
                self.direction = Direction.DOWN
                moved = True
        elif keys[pygame.K_LEFT]:
            if self.move(-self.speed, 0, game_map):
                self.direction = Direction.LEFT
                moved = True
        elif keys[pygame.K_RIGHT]:
            if self.move(self.speed, 0, game_map):
                self.direction = Direction.RIGHT
                moved = True

class EnemyTank(Tank):
    """敌人坦克类"""
    def __init__(self, x, y, tank_type=0):
        colors = [RED, BLUE, GREEN]
        super().__init__(x, y, Direction.DOWN, colors[tank_type % len(colors)])

        self.tank_type = tank_type
        self.move_cooldown = 0
        self.move_interval = random.randint(30, 60)  # 随机移动间隔
        self.next_direction = random.choice(list(Direction))
        self.shoot_chance = 0.02  # 2%的射击概率

    def update(self, game_map, player_pos=None):
        """更新敌人坦克"""
        super().update()

        if not self.alive:
            return

        # 随机移动
        if self.move_cooldown <= 0:
            # 尝试移动到下一个方向
            dx, dy = 0, 0
            if self.next_direction == Direction.UP:
                dy = -self.speed
            elif self.next_direction == Direction.DOWN:
                dy = self.speed
            elif self.next_direction == Direction.LEFT:
                dx = -self.speed
            elif self.next_direction == Direction.RIGHT:
                dx = self.speed

            if self.move(dx, dy, game_map):
                self.direction = self.next_direction
            else:
                # 如果不能移动，随机选择另一个方向
                self.next_direction = random.choice(list(Direction))

            # 重置移动冷却
            self.move_cooldown = self.move_interval

        self.move_cooldown -= 1

        # 随机射击
        if random.random() < self.shoot_chance:
            return self.shoot()

        return None

class Explosion:
    """爆炸效果类"""
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.frames = 8
        self.current_frame = 0
        self.max_frame = 8
        self.color = YELLOW

    def update(self):
        """更新爆炸效果"""
        self.current_frame += 1
        return self.current_frame < self.max_frame

    def draw(self, screen):
        """绘制爆炸效果"""
        if self.current_frame >= self.max_frame:
            return

        size = (self.current_frame + 1) * 4
        center_x = self.x + GRID_SIZE // 2
        center_y = self.y + GRID_SIZE // 2

        pygame.draw.circle(screen, self.color, (center_x, center_y), size)
        pygame.draw.circle(screen, RED, (center_x, center_y), size // 2)

class Game:
    """游戏主类"""
    def __init__(self):
        pygame.init()

        # 设置窗口
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("坦克大战")

        # 游戏状态
        self.game_state = GameState.PLAYING
        self.wave = 1
        self.max_waves = 5
        self.enemies_per_wave = 4
        self.enemies_alive = 0
        self.score = 0

        # 初始化游戏对象
        self.reset()

        # 加载字体（尝试系统字体以解决中文显示问题）
        try:
            # 尝试加载系统中文字体
            self.font = pygame.font.SysFont('simhei', 36)
            self.large_font = pygame.font.SysFont('simhei', 72)
        except:
            try:
                self.font = pygame.font.SysFont('microsoftyahei', 36)
                self.large_font = pygame.font.SysFont('microsoftyahei', 72)
            except:
                # 如果没有中文字体，使用默认字体
                self.font = pygame.font.Font(None, 36)
                self.large_font = pygame.font.Font(None, 72)

        # 游戏时钟
        self.clock = pygame.time.Clock()

    def reset(self):
        """重置游戏状态"""
        # 初始化地图
        self.map = []
        for row in MAP_DATA:
            new_row = []
            for cell in row:
                new_row.append(TerrainType(cell))
            self.map.append(new_row)

        # 调试信息
        print(f"地图初始化完成: {len(self.map)} 行 x {len(self.map[0]) if self.map else 0} 列")
        print(f"预期尺寸: {MAP_HEIGHT} 行 x {MAP_WIDTH} 列")

        # 初始化玩家坦克
        player_start_x = (MAP_WIDTH // 2 - 1) * GRID_SIZE
        player_start_y = (MAP_HEIGHT - 2) * GRID_SIZE
        self.player = PlayerTank(player_start_x, player_start_y)

        # 初始化敌人坦克列表
        self.enemies = []
        self.spawn_enemies()

        # 初始化子弹列表
        self.bullets = []

        # 初始化爆炸效果列表
        self.explosions = []

    def spawn_enemies(self):
        """生成敌人坦克"""
        self.enemies = []
        spawn_positions = [(i * 3 + 1) * GRID_SIZE for i in range(self.enemies_per_wave)]

        for i, x in enumerate(spawn_positions):
            if i >= self.enemies_per_wave:
                break
            y = 1 * GRID_SIZE  # 从屏幕顶部生成
            tank_type = i % 3  # 三种不同类型的敌人坦克
            self.enemies.append(EnemyTank(x, y, tank_type))

        self.enemies_alive = len(self.enemies)

    def update(self):
        """更新游戏状态"""
        if self.game_state == GameState.PLAYING:
            # 获取键盘输入
            keys = pygame.key.get_pressed()

            # 更新玩家坦克
            self.player.update(keys, self.map)

            # 处理玩家射击
            if keys[pygame.K_SPACE]:
                bullet = self.player.shoot()
                if bullet:
                    self.bullets.append(bullet)

            # 更新敌人坦克
            player_pos = (self.player.x, self.player.y)
            for enemy in self.enemies:
                if enemy.alive:
                    bullet = enemy.update(self.map, player_pos)
                    if bullet:
                        self.bullets.append(bullet)

            # 更新子弹
            bullets_to_remove = []
            for bullet in self.bullets:
                bullet.update()

                # 检查子弹是否超出屏幕
                if bullet.is_off_screen():
                    bullets_to_remove.append(bullet)
                    continue

                # 检查子弹与坦克的碰撞
                if bullet.owner == 'player':
                    # 玩家子弹击中敌人
                    for enemy in self.enemies:
                        if enemy.alive and self.check_collision(bullet, enemy):
                            if enemy.take_damage():
                                self.enemies_alive -= 1
                                self.score += 100
                                self.explosions.append(Explosion(enemy.x, enemy.y))
                            bullets_to_remove.append(bullet)
                            break
                else:
                    # 敌人子弹击中玩家
                    if self.player.alive and self.check_collision(bullet, self.player):
                        if self.player.take_damage():
                            self.player.lives -= 1
                            self.explosions.append(Explosion(self.player.x, self.player.y))

                            # 检查玩家是否还有生命
                            if self.player.lives <= 0:
                                self.game_state = GameState.GAME_OVER
                            else:
                                # 重生玩家坦克
                                self.player.reset()
                        bullets_to_remove.append(bullet)
                        continue

                # 检查子弹与地图的碰撞
                if self.check_bullet_map_collision(bullet):
                    bullets_to_remove.append(bullet)

            # 移除需要删除的子弹
            for bullet in bullets_to_remove:
                if bullet in self.bullets:
                    self.bullets.remove(bullet)

            # 更新爆炸效果
            explosions_to_remove = []
            for explosion in self.explosions:
                if not explosion.update():
                    explosions_to_remove.append(explosion)

            # 移除需要删除的爆炸效果
            for explosion in explosions_to_remove:
                if explosion in self.explosions:
                    self.explosions.remove(explosion)

            # 检查是否所有敌人都被消灭
            if self.enemies_alive == 0:
                if self.wave < self.max_waves:
                    self.wave += 1
                    self.spawn_enemies()
                else:
                    # 所有波次完成，游戏胜利
                    self.game_state = GameState.VICTORY

    def check_collision(self, obj1, obj2):
        """检查两个矩形对象是否碰撞"""
        return (obj1.x < obj2.x + obj2.width and
                obj1.x + obj1.width > obj2.x and
                obj1.y < obj2.y + obj2.height and
                obj1.y + obj1.height > obj2.y)

    def check_bullet_map_collision(self, bullet):
        """检查子弹与地图的碰撞"""
        grid_x = bullet.x // GRID_SIZE
        grid_y = bullet.y // GRID_SIZE

        if grid_x < 0 or grid_x >= MAP_WIDTH or grid_y < 0 or grid_y >= MAP_HEIGHT:
            return False

        terrain = self.map[grid_y][grid_x]

        if terrain == TerrainType.BRICK:
            # 摧毁砖墙
            self.map[grid_y][grid_x] = TerrainType.EMPTY
            return True
        elif terrain == TerrainType.STEEL:
            # 钢墙阻挡子弹
            return True
        elif terrain == TerrainType.BASE:
            # 基地被击中，游戏失败
            self.game_state = GameState.GAME_OVER
            return True

        return False

    def draw(self):
        """绘制游戏界面"""
        # 清空屏幕
        self.screen.fill(BLACK)

        # 绘制地图
        self.draw_map()

        # 绘制玩家坦克
        self.player.draw(self.screen)

        # 绘制敌人坦克
        for enemy in self.enemies:
            enemy.draw(self.screen)

        # 绘制子弹
        for bullet in self.bullets:
            bullet.draw(self.screen)

        # 绘制爆炸效果
        for explosion in self.explosions:
            explosion.draw(self.screen)

        # 绘制UI
        self.draw_ui()

        # 绘制游戏结束界面
        if self.game_state != GameState.PLAYING:
            self.draw_game_over()

        # 更新屏幕
        pygame.display.flip()

    def draw_map(self):
        """绘制地图"""
        # 安全检查地图尺寸
        if not self.map or len(self.map) != MAP_HEIGHT:
            return

        for y in range(MAP_HEIGHT):
            # 检查行长度
            if len(self.map[y]) != MAP_WIDTH:
                continue

            for x in range(MAP_WIDTH):
                terrain = self.map[y][x]
                rect = (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)

                if terrain == TerrainType.BRICK:
                    pygame.draw.rect(self.screen, BROWN, rect)
                    pygame.draw.rect(self.screen, GRAY, (x * GRID_SIZE + 4, y * GRID_SIZE + 4, GRID_SIZE - 8, GRID_SIZE - 8))
                elif terrain == TerrainType.STEEL:
                    pygame.draw.rect(self.screen, GRAY, rect)
                    pygame.draw.rect(self.screen, WHITE, (x * GRID_SIZE + 4, y * GRID_SIZE + 4, GRID_SIZE - 8, GRID_SIZE - 8))
                elif terrain == TerrainType.GRASS:
                    pygame.draw.rect(self.screen, GREEN, rect)
                elif terrain == TerrainType.WATER:
                    pygame.draw.rect(self.screen, BLUE, rect)
                elif terrain == TerrainType.BASE:
                    pygame.draw.rect(self.screen, RED, rect)
                    pygame.draw.circle(self.screen, YELLOW, (x * GRID_SIZE + GRID_SIZE // 2, y * GRID_SIZE + GRID_SIZE // 2), GRID_SIZE // 3)

    def draw_ui(self):
        """绘制UI"""
        # 绘制玩家生命
        life_text = self.font.render(f"生命: {self.player.lives}", True, WHITE)
        self.screen.blit(life_text, (10, 10))

        # 绘制当前波次
        wave_text = self.font.render(f"波次: {self.wave}/{self.max_waves}", True, WHITE)
        self.screen.blit(wave_text, (WINDOW_WIDTH // 2 - 100, 10))

        # 绘制剩余敌人
        enemy_text = self.font.render(f"敌人: {self.enemies_alive}", True, WHITE)
        self.screen.blit(enemy_text, (WINDOW_WIDTH - 150, 10))

        # 绘制分数
        score_text = self.font.render(f"分数: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, WINDOW_HEIGHT - 40))

    def draw_game_over(self):
        """绘制游戏结束界面"""
        # 创建半透明遮罩
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        self.screen.blit(overlay, (0, 0))

        # 绘制游戏结束文字
        if self.game_state == GameState.GAME_OVER:
            game_over_text = self.large_font.render("游戏结束", True, RED)
        else:
            game_over_text = self.large_font.render("游戏胜利", True, YELLOW)

        text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100))
        self.screen.blit(game_over_text, text_rect)

        # 绘制分数
        score_text = self.font.render(f"最终分数: {self.score}", True, WHITE)
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        self.screen.blit(score_text, score_rect)

        # 绘制重新开始提示
        restart_text = self.font.render("按 R 键重新开始游戏", True, WHITE)
        restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 100))
        self.screen.blit(restart_text, restart_rect)

    def run(self):
        """游戏主循环"""
        running = True

        while running:
            # 处理事件
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        # 重新开始游戏
                        self.reset()
                        self.game_state = GameState.PLAYING
                        self.wave = 1
                        self.score = 0

            # 更新游戏状态
            self.update()

            # 绘制游戏界面
            self.draw()

            # 控制游戏帧率
            self.clock.tick(60)

if __name__ == "__main__":
    game = Game()
    game.run()