#!/usr/bin/env python3

import random
import time
import pygame
import os
import sys

min_seconds = 600
max_seconds = 6000

def sleep_random_duration(min_seconds=600, max_seconds=6000):
    duration = random.uniform(min_seconds, max_seconds)
    time.sleep(duration)


if __name__ == "__main__":


    args = sys.argv

    

    for arg in args:
        if arg.startswith("--min="):
            try:
                min_val = int(arg.split("=")[1])
                if min_val > 0:
                    min_seconds = min_val * 60
            except ValueError:
                pass
        elif arg.startswith("--max="):
            try:
                max_val = int(arg.split("=")[1])
                if max_val > 0:
                    max_seconds = max_val * 60
            except ValueError:
                pass

    pygame.mixer.init()

    sounds = os.listdir("sounds")
    while True:
        sound_file = random.choice(sounds)
        if not sound_file.endswith(('.mp3', '.wav', '.ogg')):
            continue  # Skip non-audio files
        sound_path = os.path.join("sounds", sound_file)
        pygame.mixer.music.load(sound_path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(1)
        sleep_random_duration(5, 10)
