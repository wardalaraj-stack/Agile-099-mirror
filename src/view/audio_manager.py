# Mado's template for loading audio and volume setting

import pygame

class AudioManager:
    def __init__(self):
        """store loaded sounds and manage volume."""
        self.sounds = {}
        self.music = {}
        self.volume= 0.5
        
    def load_sound(self, name, file_path):
        """Load a sound file and store it in the sounds dictionary."""
        sound = pygame.mixer.Sound(file_path)
        sound.set_volume(self.volume)
        self.sounds[name] = sound
   

    def play(self, name):
        """Play a sound by name."""
        if name in self.sounds:
            sound = self.sounds[name]
            sound.play()
        else:
            print("sound not found:", name)

    def set_volume(self, value):
        """Set the volume for all sounds."""
        if value >= 0 and value <= 1:
            self.volume = value
            for sound in self.sounds.values():
                sound.set_volume(self.volume)
        else:
            print("Invalid volume")

# kinda same logic follow up for music 
    def play_music(self, name):
        if name in self.music: 
            pygame.mixer.music.load(self.music[name])
            pygame.mixer.music.set_volume(self.volume)
            pygame.mixer.music.play(-1) # music is played in a loop
        else:
            print("Music not found")

    def load_music(self, name, file_path):
       self.music[name] = file_path

    def set_music_volume(self,value):
        if value >= 0 and value <= 1:
            self.volume = value
            pygame.mixer.music.set_volume(self.volume)      
        else: 
            print("Invalid volume")