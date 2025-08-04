
import pyxel
# #キャラクターを描く関数（X座標、Y座標、体の色、輪郭の色、顔の色）
#ゲームで学ぶPython!参照
def draw_character(x,y,body_color,outline_color,face_color):
    pyxel.circ(x,y,8,body_color)            #円を描く         半径8
    pyxel.circb(x,y,8,outline_color)        #円の輪郭を描く
    pyxel.line(x-4,y-3,x-4,y,face_color)    #線を描く(左側の目)
    pyxel.line(x+2,y-3,x+2,y,face_color)    #線を描く（右側の目）
    pyxel.line(x-4,y+3,x+2,y+3,face_color)  #線を描く（口）
    pyxel.pset(x-5,y+2,face_color)          #点を描く（口の左側）
    pyxel.pset(x+3,y+2,face_color)          #点を描く（口の右端）