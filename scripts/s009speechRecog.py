#s009speechRecog.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002")
lse.errToFile()
tk.updateMainLabel("This shows How to Use the Speech Recognition.")
tk.title("\"speechRecog.py\"")

## Main.
from pjSpeechRecogClass import pjSpeechRecogClass
spRecog = pjSpeechRecogClass()
spRecog.initScreen()
tk.bindMotionCanvasFunction("TutorialSeason002:s009speechRecog.spRecog.motionCanvas")

tk.startTimerFunctionAfter("TutorialSeason002:s009speechRecog.spRecog.gameLoop", 0.1)
