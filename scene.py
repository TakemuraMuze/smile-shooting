game_state = "title"     # "title", "playing", "game_over"
difficulty = "normal"
game_over = False

#タイトル画面
def set_title():
    global game_state, game_over
    game_state = "title"
    game_over = False

#ゲーム開始
def start_game(selected_difficulty):
    global game_state, difficulty, game_over
    game_state = "playing"
    difficulty = selected_difficulty
    game_over = False

#ゲーム終了
def end_game():
    global game_over, game_state
    game_over = True
    game_state = "game_over"