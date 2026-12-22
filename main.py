import pygame
import cv2
import numpy as np
import os

# ---------- SETTINGS ----------

VIDEO = "her_eyes.mp4"

COLS = 140
GAP = 5

BG = (2, 2, 12)

INTRO = 5

THRESHOLD = 20

DOT_SIZE = 2

# ------------------------------

pygame.init()

# Video location
folder = os.path.dirname(os.path.abspath(__file__))
video_path = os.path.join(folder, VIDEO)

# Open video
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Video not found!")
    pygame.quit()
    exit()

fps = cap.get(cv2.CAP_PROP_FPS)

if fps <= 0:
    fps = 30

# Read first frame
success, frame = cap.read()

if not success:
    print("Cannot read video!")
    cap.release()
    pygame.quit()
    exit()

# Calculate dimensions
h, w = frame.shape[:2]

ROWS = int(COLS * h / w * 0.5)

WIDTH = COLS * GAP
HEIGHT = ROWS * GAP

# Resize first frame
screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("REAL LED DOT EYES")

clock = pygame.time.Clock()

# Reset video
cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

running = True

start_time = pygame.time.get_ticks()

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

    # Read video
    success, frame = cap.read()

    if not success:

        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    # Grayscale
    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    # Resize
    small = cv2.resize(
        gray,
        (COLS, ROWS),
        interpolation=cv2.INTER_AREA
    )

    # Background
    screen.fill(BG)

    # Drawing animation
    current_time = (
        pygame.time.get_ticks() - start_time
    ) / 1000

    reveal = min(1, current_time / INTRO)

    # LED DOT DRAWING
    for y in range(ROWS):

        for x in range(COLS):

            brightness = int(small[y, x])

            if brightness > THRESHOLD:

                # Dot brightness
                value = int(brightness)

                color = (
                    value,
                    value,
                    min(255, value + 10)
                )

                # Dot size
                radius = max(
                    1,
                    int(DOT_SIZE * brightness / 255)
                )

                # Draw dots
                pygame.draw.circle(
                    screen,
                    color,
                    (
                        x * GAP + GAP // 2,
                        y * GAP + GAP // 2
                    ),
                    radius
                )

    pygame.display.flip()

    clock.tick(fps)

# Close
cap.release()

pygame.quit()