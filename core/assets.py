import pygame as pg
import json

class AssetManager():
    def __init__(self):
        self.images = {}
        self.audio = {}
        self.data = {}

    def fill_all(self, images, audio, data):
        for name, path in images.items():
            self.load_image(name, path)
        for name, path in audio.items():
            self.load_audio(name, path)
        for name, path in data.items():
            self.load_data(name, path)

    def load_image(self, name, path):
        ram_img = pg.image.load(path)
        self.images[name] = ram_img

    def load_audio(self, name, path):
        ram_snd = pg.mixer.Sound(path)
        self.audio[name] = ram_snd

    def load_data(self, name, path):
        with open(path, 'r') as f:
            ram_json = json.load(f)
        self.data[name] = ram_json