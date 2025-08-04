import pyxel
import random

import config
import scene
import sound
import character
import scoredata

score = 0
timer = config.INITIAL_TIMER
frame_count = 0
characters = []
rankings = []

pyxel.init(config.SCREEN_WIDTH, config.SCREEN_HEIGHT, title=config.GAME_TITLE)
pyxel.mouse(True)
sound.init_sounds()

def center_text(text, y, color):
    text_width = len(text) * 4
    x = (config.SCREEN_WIDTH - text_width) // 2
    pyxel.text(x, y, text, color)

def reset_game():
    global score, timer, frame_count, characters, rankings
    score = 0
    timer = config.INITIAL_TIMER
    frame_count = 0
    characters = []
    rankings = []
    scene.set_title()

def get_speed_factor(frame_count):
    if scene.difficulty == "easy":
        return max(10, 40 - frame_count // 300)
    elif scene.difficulty == "normal":
        return max(5, 30 - frame_count // 300)
    elif scene.difficulty == "hard":
        return max(3, 20 - frame_count // 300)

def update():
    global score, timer, frame_count, rankings

    if scene.game_state in ["title", "game_over"]:
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()
        if pyxel.btnp(pyxel.KEY_R):
            reset_game()

    if scene.game_state == "title":
        if pyxel.btnp(pyxel.KEY_1):
            scene.start_game("easy")
        elif pyxel.btnp(pyxel.KEY_2):
            scene.start_game("normal")
        elif pyxel.btnp(pyxel.KEY_3):
            scene.start_game("hard")
        return

    if scene.game_state == "playing":
        if scene.game_over:
            return

        frame_count += 1
        timer -= 1

        if timer <= 0:
            scene.end_game()
            rankings = scoredata.save_score(scene.difficulty, score)
            return

        speed_factor = get_speed_factor(frame_count)
        if frame_count % speed_factor == 0:
            characters.append({
                "x": random.randint(8, config.SCREEN_WIDTH - 8),
                "y": random.randint(8, config.SCREEN_HEIGHT - 8),
                "body": random.randint(6, 11),
                "outline": random.randint(12, 15),
                "face": random.randint(1, 5),
                "alive": True
            })

        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
            mx = pyxel.mouse_x
            my = pyxel.mouse_y
            for c in characters:
                if c["alive"]:
                    dx = c["x"] - mx
                    dy = c["y"] - my
                    if dx * dx + dy * dy < 8 * 8:
                        c["alive"] = False
                        score += 1
                        sound.play_hit()
                        return

def draw():
    pyxel.cls(config.COLORS["background"])

    if scene.game_state == "title":
        center_text(config.GAME_TITLE, 30, 7)
        difficulty_options = [
            ("1: Easy", config.COLORS["easy"]),
            ("2: Normal", config.COLORS["normal"]),
            ("3: Hard", config.COLORS["hard"])
        ]
        start_y = (config.SCREEN_HEIGHT - len(difficulty_options) * 10) // 2
        for i, (text, color) in enumerate(difficulty_options):
            center_text(text, start_y + i * 10, color)
        center_text("R: Retry   Q: Quit", 110, config.COLORS["text"])
        return

    if scene.game_state == "playing":
        for c in characters:
            if c["alive"]:
                character.draw_character(c["x"], c["y"], c["body"], c["outline"], c["face"])
        pyxel.text(5, 5, f"Score: {score}", 7)
        pyxel.text(5, 15, f"Time: {timer // 30}", 7)
        return

    if scene.game_state == "game_over":
        center_text("--- GAME OVER ---", 40, 8)
        center_text(f"Your Score: {score}", 60, 7)
        center_text("High Scores:", 80, 14)
        for i, s in enumerate(rankings):
            center_text(f"{i+1}. {s}", 90 + i * 10, 7)
        center_text("R: Retry   Q: Quit", 110, config.COLORS["text"])

pyxel.run(update, draw)