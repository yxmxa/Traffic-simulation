import pygame
import random

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 900, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Smart Traffic Simulation")

font = pygame.font.SysFont("Arial", 24)
big_font = pygame.font.SysFont("Arial", 32)

clock = pygame.time.Clock()

# Directions
directions = ["North", "East", "South", "West"]

# Vehicle queues
queues = {
    "North": [],
    "East": [],
    "South": [],
    "West": []
}

# Statistics
total_passed = 0
total_wait_time = 0

green_light = "North"
green_timer = 80


class Vehicle:
    def __init__(self):
        self.wait = 0
        self.emergency = random.randint(1, 25) == 1


def spawn_vehicle():
    direction = random.choice(directions)
    queues[direction].append(Vehicle())


def smart_signal():
    global green_light, green_timer

    # Give priority to emergency vehicle
    for direction in directions:
        for vehicle in queues[direction]:
            if vehicle.emergency:
                green_light = direction
                green_timer = 80
                return

    # Otherwise choose longest queue
    green_light = max(queues, key=lambda d: len(queues[d]))
    green_timer = 80


running = True
frame = 0

while running:

    clock.tick(60)
    frame += 1

    screen.fill((235, 235, 235))

    # Spawn a vehicle every second
    if frame % 60 == 0:
        spawn_vehicle()

    # Update waiting time
    for direction in directions:
        for vehicle in queues[direction]:
            vehicle.wait += 1

    # Pass one vehicle every 20 frames
    if frame % 20 == 0:
        if queues[green_light]:
            vehicle = queues[green_light].pop(0)
            total_passed += 1
            total_wait_time += vehicle.wait

    # Change signal
    green_timer -= 1
    if green_timer <= 0:
        smart_signal()

    # Draw intersection
    pygame.draw.rect(screen, (60, 60, 60), (350, 0, 200, 700))
    pygame.draw.rect(screen, (60, 60, 60), (0, 250, 900, 200))

    positions = {
        "North": (80, 60),
        "East": (620, 60),
        "South": (620, 500),
        "West": (80, 500)
    }

    # Draw queues
    for direction in directions:
        x, y = positions[direction]

        color = (0, 200, 0) if direction == green_light else (220, 0, 0)

        pygame.draw.circle(screen, color, (x + 25, y - 15), 10)

        pygame.draw.rect(screen, (180, 180, 180), (x, y, 220, 120))

        title = font.render(direction, True, (0, 0, 0))
        screen.blit(title, (x + 10, y + 10))

        count = font.render(
            f"Vehicles : {len(queues[direction])}",
            True,
            (0, 0, 0)
        )
        screen.blit(count, (x + 10, y + 45))

        emergency = sum(v.emergency for v in queues[direction])

        emergency_text = font.render(
            f"Emergency : {emergency}",
            True,
            (200, 0, 0)
        )

        screen.blit(emergency_text, (x + 10, y + 80))

    # Statistics
    pygame.draw.rect(screen, (255, 255, 255), (250, 610, 400, 80))

    stats = big_font.render(
        f"Passed: {total_passed}",
        True,
        (0, 0, 255)
    )

    screen.blit(stats, (270, 620))

    avg = 0
    if total_passed > 0:
        avg = total_wait_time / total_passed

    avg_text = font.render(
        f"Average Wait: {avg:.1f} frames",
        True,
        (0, 0, 0)
    )

    screen.blit(avg_text, (270, 660))

    signal = font.render(
        f"GREEN SIGNAL : {green_light}",
        True,
        (0, 150, 0)
    )

    screen.blit(signal, (580, 20))

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()

pygame.quit()
