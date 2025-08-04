import os
import json

SAVE_FILES = {
    "easy": "score_easy.json",
    "normal": "score_normal.json",
    "hard": "score_hard.json"
}
MAX_SCORES = 3

#ハイスコアを読み込む関数
def load_scores(difficulty):
    path = SAVE_FILES[difficulty]
    if not os.path.exists(path):     #ファイルがなければ空白を返す
        return []
    with open(path, "r") as f:       #ファイルを読み込みオープン
        return json.load(f)


#ハイスコアを保存する関数   
def save_score(difficulty, new_score):
    scores = load_scores(difficulty)
    scores.append(new_score)
    scores = sorted(scores, reverse=True)[:MAX_SCORES]  # 上位3つだけ残す
    with open(SAVE_FILES[difficulty], "w") as f:
        json.dump(scores, f)
    return scores  # 保存後のランキングを返す