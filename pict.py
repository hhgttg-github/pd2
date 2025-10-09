
import curses

def draw_str(std,x,y,str):
    std.addstr(y,x,str)

def draw_pict(std,x,y,p_list):
    for i in p_list:
        std.addstr(y,x,i)
        y += 1