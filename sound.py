# pyright: reportMissingImports=false
import pyxel

def init_sounds():
    pyxel.sound(0).set(
        notes='c3g2',
        tones='p',
        volumes='5',
        effects='n',
        speed=10
    )

def play_hit():
    pyxel.play(0, 0)