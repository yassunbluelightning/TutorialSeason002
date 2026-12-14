#pjSpeechRecogClass.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002")
lse.errToFile()

class pjSpeechRecogClass:
  def __init__(self):
    self.initGame()

  def initGame(self):
    self.avoidConsecutive = -1
    sound.setTouchesEndedOn()
    self.whileRecognizing = -1

  def initScreen(self):
    import pjSpeech as sp
    sp.initSpeechRecog()
    tk.removeAllFromCanvas()
    tk.createRectangle("bg",
640,480, 1,
0,0,10000,
0,200,200,255)
    tk.createRectangle("startStopButton",
64+(80*4),(64*3), 1,
64,16,20000,
255,255,240,255) ## Ivory(255    255    240);;

    tk.createLabel("startStopLabel",
1.0,
5+64,480-15+16-128-16-128,50000,
42, ## fontSize
255, 0, 0, 255)
    tk.setText("startStopLabel","Touch Here to Start SpeechRecognition")

  def motionCanvas(self, evCanvasX, evCanvasY):
    import pjSpeech as sp
    if evCanvasX == -1 and evCanvasY == -1 :
      self.avoidConsecutive = -1
      return
    if 64 <= evCanvasX <= 384 + 64 : ##
      if 16 <= evCanvasY <= 16 + (64*3) :
        if self.avoidConsecutive != -1 :
          return
        elif self.avoidConsecutive == -1 :
          self.avoidConsecutive = 1
          if self.whileRecognizing == -1 :
            tk.setText("startStopLabel","Touch Here to Stop SpeechRecognition")
            self.whileRecognizing = 1
            tk.title("While Recognizing...")
            sp.startSpeechRecog()
          elif self.whileRecognizing == 1 :
            sp.stopSpeechRecog()
            self.whileRecognizing = -1
            recogResult = sp.getSpeechRecogResult()
            tk.updateMainLabel("speechRecogResult:\n"+ recogResult)
            tk.setText("startStopLabel","Touch Here to Start SpeechRecognition")
            tk.title("\"speechRecog.py\"")

  def gameLoop(self):
    noope=0 # Replace with your Code.