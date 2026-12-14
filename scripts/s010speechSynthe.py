#s010speechSynthe.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002")
lse.errToFile()

str1 = "This shows How to Use the Speech Synthesizer."
tk.updateMainLabel( str1 )
tk.title("\"speechSynthe.py\"")
##
import pjSpeech as sp
sp.speechSyntheSpeak( str1 )


def gameLoop():
  noope=0 # Replace with your Code.
tk.startTimerFunctionAfter("TutorialSeason002:s010speechSynthe.gameLoop", 0.1)
