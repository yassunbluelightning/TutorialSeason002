#s002midiKeyboard.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002")
lse.errToFile()
###
import traceback
def printException(e) :
  s = traceback.format_exc()
  f = open(lse.errFilePath, "a")
  f.write(s)
  f.close()
  tk.appendTitleLabel(s)
###
tk.updateMainLabel("\"midiKeyboard.py\" shows how to Create \"Canvas Touch App\" using tk.createRectangle() and tk.bindMotionCanvasFunction().")
tk.title('"midiKeyboard.py"\n')
###
try :
## Main.
  from pjMidiKeyboardClass import pjMidiKeyboardClass
  midiKey = pjMidiKeyboardClass()
  midiKey.initScreen()
  tk.bindMotionCanvasFunction(\
"TutorialSeason002:s002midiKeyboard.midiKey.motionCanvas")

  tk.startTimerFunctionAfter(\
"TutorialSeason002:s002midiKeyboard.midiKey.gameLoop", 0.1)
except Exception as e :
  printException(e)