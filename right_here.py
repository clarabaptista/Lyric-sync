import time
import os
import pygame
import random

# initializes the pygame mixer with specific parameters to improve audio playback
pygame.mixer.pre_init(44100, -16, 2, 2048)
pygame.init()
pygame.mixer.init()

# not the real delays for now
def print_lyrics():
    lines = [
        ("Baby I'm here,", 0.06),
        ("I'm here to stay,", 0.05),
        ("I ain't going nowhere", 0.07),
        ("I know you're scared", 0.08),
        ("Cause you've been hurt,", 0.08),
        ("Baby it's alright", 0.08),
        ("Lost in your eyes,", 0.08),
        ("Every time", 0.06),
        ("That you look in mine", 0.08),
        ("Promise to be,", 0.06),
        ("All that you need,", 0.08),
        ("I won't leave you", 0.08),
        ("Baby", 0.06),
        ("Nooo,", 0.08),
        ("Cause I just wanna love you", 0.10),
        ("I will never ever put nobody up above you", 0.12),
        ("I just wana kiss you baby,", 0.10),
        ("I just wanna hug you 'til the end", 0.10),
        ("Baby 'til the end", 0.10),
        ("Cause I'm riii", 0.08),
        ("igh here,", 0.06),
        ("Ain't nobody gotta hold ya", 0.10),
        ("Cause I'm riii", 0.08),
        ("igh here,", 0.06),
        ("Ain't nobody gon' control ya", 0.10),
        ("Cause I'm right", 0.08),
        ("Right hereee,", 0.10),
        ("Yeah yeah", 0.08),
        ("I'm right here,", 0.08),
        ("I'm right here,", 0.08),
        ("I'm right here,", 0.08),
        ("I'm right here,", 0.08),
        ("Yeah", 0.06),
        ("I'm right here,", 0.08),
        ("I'm right here,", 0.08),
        ("Yeah", 0.06),
        ("I'm right here,", 0.08),
        ("I'm right here,", 0.08),
        ("Yeah", 0.06),
    ]

    for text, delay in lines:
        time.sleep(delay)
        print(text)

if __name__ == "__main__":
    print_lyrics()
    
def play_music(file_path):
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()
    
def stop_music():
    pygame.mixer.music.stop()
    

# def pause_music():
#     pygame.mixer.music.pause()

# def unpause_music():
#     pygame.mixer.music.unpause()

# for multiple songs
def play_song(folder_path):
    song_name = input("Enter the name of the song you want to play (include the file extension): ")
    file_path = os.path.join(folder_path, song_name)
    # if os.path.exists(file_path):
    