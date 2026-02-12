import pygame
import numpy as np
import sys

# ---------- CONFIG ----------
WHITE_KEY_WIDTH = 20
WHITE_KEY_HEIGHT = 200
BLACK_KEY_WIDTH = 12
BLACK_KEY_HEIGHT = 120
SAMPLE_RATE = 44100
VOLUME = 0.4
# ----------------------------

pygame.init()
pygame.mixer.init(frequency=SAMPLE_RATE, size=-16, channels=2)  # Stereo mixer

# 88 keys
NUM_KEYS = 88
screen_width = WHITE_KEY_WIDTH * 52
screen_height = WHITE_KEY_HEIGHT
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("88-Key Python Piano")

# A0 = 27.5 Hz
def note_frequency(n):
    return 27.5 * (2 ** (n / 12))

def generate_sound(freq):
    duration = 0.5
    t = np.linspace(0, duration, int(SAMPLE_RATE * duration), False)
    
    wave = 0.5 * np.sin(2 * np.pi * freq * t)
    audio = (wave * 32767).astype(np.int16)

    # Convert mono to stereo
    stereo_audio = np.column_stack((audio, audio))

    return pygame.sndarray.make_sound(stereo_audio)

# Pre-generate sounds
sounds = []
for i in range(NUM_KEYS):
    freq = note_frequency(i)
    sounds.append(generate_sound(freq))

white_pattern = [0,2,4,5,7,9,11]
black_pattern = [1,3,6,8,10]

white_keys = []
black_keys = []
white_index = 0

for i in range(NUM_KEYS):
    octave_note = i % 12
    if octave_note in white_pattern:
        rect = pygame.Rect(
            white_index * WHITE_KEY_WIDTH,
            0,
            WHITE_KEY_WIDTH,
            WHITE_KEY_HEIGHT
        )
        white_keys.append((rect, i))
        white_index += 1

for i in range(NUM_KEYS):
    octave_note = i % 12
    if octave_note in black_pattern:
        x = int((i / 12) * 7)
        rect = pygame.Rect(
            x * WHITE_KEY_WIDTH + WHITE_KEY_WIDTH - BLACK_KEY_WIDTH // 2,
            0,
            BLACK_KEY_WIDTH,
            BLACK_KEY_HEIGHT
        )
        black_keys.append((rect, i))

# ----------- MAIN LOOP ----------
running = True

while running:
    screen.fill((255, 255, 255))

    for rect, _ in white_keys:
        pygame.draw.rect(screen, (255, 255, 255), rect)
        pygame.draw.rect(screen, (0, 0, 0), rect, 1)

    for rect, _ in black_keys:
        pygame.draw.rect(screen, (0, 0, 0), rect)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()

            # Black keys first
            for rect, index in black_keys:
                if rect.collidepoint(pos):
                    sounds[index].play()
                    break
            else:
                for rect, index in white_keys:
                    if rect.collidepoint(pos):
                        sounds[index].play()
                        break

    pygame.display.flip()

pygame.quit()
sys.exit()
