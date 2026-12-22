# convert_gui.pyw
# Program to convert Celsius to Fahrenheit using a simple
#   graphical interface.

from graphics import *


def main():
    i = 0
    pointx = 0.0
    pointy = 0.0
    win = GraphWin("GUItest", 800, 600)
    win.setCoords(0.0, 0.0, 3.0, 4.0)

    Text(Point(1.5, 3.65), "0~2.5の間で小数を入力、終了したいときはxに9.9").draw(win)

    # Draw the interface
    Text(Point(0.5, 3.5), "setEneX:").draw(win)
    inputTextx = Entry(Point(1.5, 3.5), 5)
    inputTextx.setText("0.0")
    inputTextx.draw(win)


    Text(Point(0.5, 3.2), "setEneY:").draw(win)
    inputTexty = Entry(Point(1.5, 3.2), 5)
    inputTexty.setText("0.0")
    inputTexty.draw(win)

   
    button = Text(Point(1.5, 2.0), "Check")
    button.draw(win)
    Rectangle(Point(1, 1.5), Point(2, 2.5)).draw(win)

    while True:
        # wait for a mouse click
        win.getMouse()

        # convert input
        pointx = float(inputTextx.getText())
        pointy = float(inputTexty.getText())

        if(pointx == 9.9):
            win.close()
            break

            
        if(i == 1):
            outputText.undraw()
        
        
        # display output and change button
        outputText = Text(Point(pointx, pointy), "I'm here!")
        outputText.draw(win)
        i = 1


main()
