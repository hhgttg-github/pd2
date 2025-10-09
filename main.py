import curses
import pict

def main(stdscr):
    # 1. カラー機能の初期化
    # wrapperを使っている場合、has_colors()のチェックはオプション
    if curses.has_colors():
        curses.start_color()

    # 2. カラーペアの定義
    # ペア番号1: 赤文字に白背景
    RED_ON_WHITE = 1
    curses.init_pair(RED_ON_WHITE, curses.COLOR_RED, curses.COLOR_BLACK)
    
    # ペア番号2: 黄文字に青背景
    YELLOW_ON_BLUE = 2
    curses.init_pair(YELLOW_ON_BLUE, curses.COLOR_BLACK, curses.COLOR_WHITE)

    stdscr.clear()

    # 3. addstrでカラーペアを指定
    # (0, 0)に赤文字/白背景で表示
#    stdscr.addstr(0, 0, "これは赤文字、白背景です。", curses.color_pair(RED_ON_WHITE))

    # (2, 5)に黄文字/青背景で表示
#    stdscr.addstr(2, 5, "これは黄文字、青背景です。", curses.color_pair(YELLOW_ON_BLUE))
    
    # 属性の組み合わせ
    # 例えば、A_BOLD（太字）属性とカラーペアをビットOR (|) で組み合わせて指定できます
    HIGHLIGHTED = curses.color_pair(RED_ON_WHITE) | curses.A_BOLD
#    stdscr.addstr(4, 0, "これは太字の赤文字です。", HIGHLIGHTED)


#    pt = ["☻◢","えお☻◢","☻◢くけ"]
#    pict.draw_pict(stdscr,11,2,pt)
    stdscr.addstr(5,11,"あおしｆを＝{}".format(1234),curses.color_pair(YELLOW_ON_BLUE))
    stdscr.refresh()
    stdscr.getch() # キー入力を待つ

curses.wrapper(main)
