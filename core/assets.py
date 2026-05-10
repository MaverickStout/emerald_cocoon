import pygame as pg
import json

class AssetManager():
    def __init__(self):
        self.images = {}
        self.audio = {}
        self.data = {}

    def fill_all(self, images, audio, data):
        for name, inner in images.items():
            self.load_image(name, inner)
        for name, path in audio.items():
            self.load_audio(name, path)
        for name, path in data.items():
            self.load_data(name, path)

    def load_image(self, name, image):
        path = image["path"]
        alpha = image["alpha"]
        if path:
            ram_img = pg.image.load(path)
            if alpha:
                self.images[name] = ram_img.convert_alpha()
            else:
                self.images[name] = ram_img.convert()
        else:
            print("Missing img path")

    def load_audio(self, name, path):
        if path:
            ram_snd = pg.mixer.Sound(path)
            self.audio[name] = ram_snd
        else:
            print("Missing audio path")

    def load_data(self, name, path):
        if path:
            with open(path, 'r') as f:
                ram_json = json.load(f)
            self.data[name] = ram_json
        else:
            print("Missing data path")

    def get_image(self, name):
        fallback = pg.Surface((16, 16))
        fallback.fill((255, 8, 232))
        return self.images.get(name,  fallback)
    
    def get_audio(self, name):
        return self.audio.get(name,  None)
    
    def get_data(self, name):
        return self.data.get(name,  None)