#pjMidiKeyboardClass.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002")
lse.errToFile()
####
class pjMidiKeyboardClass :
  def __init__(self) :
    self.initGame()

  def initGame(self):
    self.whiteRectWidth = (640-64)/7
    self.blackRectWidth = 80
    self.secondOctave = 5
    self.beforeNote = -1
    self.avoidConsecutive = -1
    sound.setTouchesEndedOn()

  def initScreen(self):
    tk.removeAllFromCanvas()
    tk.createRectangle("bg",
640,480, 1.0,
0, 0,10000,
0,0,0,255)
    tk.createRectangle("secondOctaveBG",
640,64, 1.0,
0, 480-64,20000,
128, 128, 0, 255) ##Olive;;
    tk.createRectangle("verticalSpacer1",
640,16, 1.0,
0, 480-64-128-16,20000,
128, 128, 0, 255) ##Olive;;
    tk.createRectangle("verticalSpacer2",
640,16, 1.0,
0, 480-64-128-16-128-16,20000,
128, 128, 0, 255) ##Olive;;
    tk.createRectangle("leftSideBG",
64,480-64, 1.0,
0, 0,20000,
205, 133, 63, 255) ## Peru;;

    for i in range(0,7): ###UpperBound(6);;
      for j in range(0, 3):
        tk.createRectangle("whiteRect" + str(i) + str(j),
self.whiteRectWidth - 2 ,128 - 2, 1.0,
self.whiteRectWidth*i + 2 + 64,128*j + 2 +(j*16), 30000,
255,255,255,255)

    for i in [ 0, 1, 3, 4, 5]:
      for j in range(0, 3):
        tk.createRectangle("blackRect" + str(i) + str(j),
self.blackRectWidth - 2 ,64 - 2, 1.0,
self.whiteRectWidth*i + 2 + (self.whiteRectWidth - (self.whiteRectWidth/2)) + 64,
128*j + 2 + 64 +(j*16), 35000,
0,0,0,255)

    tk.createLabel("lbl1",
1.0,
5,480-15+16,50000,
42,
135, 206, 235, 255) ## SkyBlue;;
    tk.setText("lbl1","2nd Line Octave:")

    tk.createLabel("secondOctaveLbl",
1.0,
400, 480,50000,
42,
135, 206, 235, 255) ## SkyBlue;;
    tk.setText("secondOctaveLbl",str(self.secondOctave))

    tk.createLabel("lblPlus",
1.0,
472.5,480 + 5,50000,
42,
135, 206, 235, 255) ## SkyBlue;;
    tk.setText("lblPlus","+") ## Plus

    tk.createLabel("lblMinus",
1.0,
560,480 + 5,50000,
42,
135, 206, 235, 255) ## SkyBlue;;
    tk.setText("lblMinus","-") ## Minus


  def motionCanvas(self, evCanvasX, evCanvasY):
    secOct = 12 * ( self.secondOctave - 4 )
    currentNote = -1
    if evCanvasX == -1 and evCanvasY == -1 and self.beforeNote != -1 :
      sound.midiStop(0, self.beforeNote )
    for i in range(0,8):
      for j in range(0, 3):
        tempX = self.blackRectWidth*i + 2 + 64
        tempY = 128*j + 2 +(j*16)
        if  tempX <=evCanvasX <= tempX + 128 :
          if tempY <=evCanvasY <= tempY + 64 :
            if i == 0:
              currentNote = 48 + (12 * j) + secOct
            elif i == 1:
              currentNote = 50 + (12 * j) + secOct
            elif i == 2:
              currentNote = 52 + (12 * j) + secOct
            elif i == 3:
              currentNote = 53 + (12 * j) + secOct
            elif i == 4:
              currentNote = 55 + (12 * j) + secOct
            elif i == 5:
              currentNote = 57 + (12 * j) + secOct
            elif i == 6:
              currentNote = 59 + (12 * j) + secOct
    for i in [ 0, 1, 3, 4, 5]:
      for j in range(0, 3):
        tempX = self.blackRectWidth*i + 2 + (self.blackRectWidth - (self.whiteRectWidth/2)) + 64
        tempY = 128*j + 2 + 64 +(j*16)
        if tempX  <= evCanvasX <= tempX + 80 :
          if tempY  <= evCanvasY <= tempY+ 64 :
            if i == 0:
              currentNote = 49 + (12 * j) + secOct
            elif i == 1:
              currentNote = 51+ (12 * j) + secOct
            elif i == 3:
              currentNote = 54+ (12 * j) + secOct
            elif i == 4:
              currentNote = 56+ (12 * j) + secOct
            elif i == 5:
              currentNote = 58+ (12 * j) + secOct
    if currentNote != -1:
      if currentNote != self.beforeNote :
        if self.beforeNote != -1 :
          sound.midiStop(0, self.beforeNote )
        sound.midiPlay(0, currentNote)
        self.beforeNote = currentNote
        ####
        tk.updateMainLabel(\
"currentNote:" + str(currentNote) + "\n(evCanvasX,evCanvasY):(" + str(evCanvasX) + "," + str(evCanvasY) + ")" )
    elif currentNote == -1 :
      if self.beforeNote != -1 :
        sound.midiStop(0, self.beforeNote)
        self.beforeNote = -1
    if evCanvasX == -1 and evCanvasY == -1 :
      self.avoidConsecutive = -1
      return
    if 440 <= evCanvasX <= 500 : ## touched Plus(472.5);;
      if 480-64 <= evCanvasY <= 480 :
        if self.avoidConsecutive == -1 :
          self.secondOctave = self.secondOctave + 1
          if self.secondOctave >= 7 :
            self.secondOctave = 7
          self.avoidConsecutive = self.secondOctave
    elif 530 <= evCanvasX <= 590 : ## touched Minus(560);;
      if 480-64 <= evCanvasY <= 480 :
        if self.avoidConsecutive == -1 :
          self.secondOctave = self.secondOctave - 1
          if self.secondOctave <= 2 :
            self.secondOctave = 2
          self.avoidConsecutive = self.secondOctave
    tk.setText("secondOctaveLbl",str(self.secondOctave))
    if 480-64 <= evCanvasY <= 480 :
      tk.updateMainLabel( "secondOctaveLbl:" + str(self.secondOctave) + "\n(evCanvasX,evCanvasY):(" + str(evCanvasX) + "," + str(evCanvasY) + ")")

  def gameLoop(self):
    noope=0 # Replace with your Code.