#s001calc.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002")
lse.errToFile()
###
import os
##lse.print("PYTHONHOME:"+os.environ.get("PYTHONHOME")+"\n")
##lse.print("PYTHONPATH:"+os.environ.get("PYTHONPATH")+"\n")
##lse.print("PATH:"+os.environ.get("PATH")+"\n")
###
from math import *
from random import *
tk.updateMainLabel("")
tk.title("This shows that You Can Use \"PeterJohn\" as a Calculator.\nYou Can Calculate using Variables.\nEx1; a=123 [Enter] \n       b=456 [Enter]\n       a+b [Enter]\n" + "Ex2; int('f1',16) [Enter]\nEx3; randint(1,6) [Enter][ControlP][Enter]\n")
###
try :
  noop=0 # replace with you Code.
  ###import numpy as np
  ###from PIL import Image as im
except Exception as e :
  lse.printExc(e)
### for Testing;;
clList = [
"s=input('?')\n",
"t=input('?')\n",
"int('f1',16)\n",
"randint(1,6)\n",
"wv.show()\n",
"wv.hide()\n",
"plt.saveFig(lse.sandBoxProjDirPath + '/images/plot.png')\n",
"speak('In the name of King Jesus, I Order you Viper to Come Out Of her!!')\n",
"lse.print('King Jesus')\n",
"from pjNumPyReplacement import numpy as np\n",
"x=np.array([[1,2],[3,4]])\n",
"y=np.array([[5,6],[7,8]])\n",
"lse.print('x@y:'+str(x@y))\n",
"lse.sandBoxProjDirPath\n",
"lse.errFilePath\n"
]
try :
  f = open(lse.clHistoryFilePath, "a" )
  for i in range( 0, len(clList) ) :
    f.write( clList[ i ] )
  f.close()
except Exception as e :
  lse.printExc(e)
####
pj.loadCommandLineHistory()
pj.changeFromGamePadToEnglishKey()
pj.changeEnglishKeyTo123()
####pj.changeTitleLabelToReplMode()##YassunRemoved;2026-1006;;
pj.setIntegratedEnterKeyApp(1)
pj.setAppendTitleLabelApp(1)
pj.setEveryTimeInputResultClearApp(1)
####pj.moveInputFieldToBottom()##YassunRemoved;2026-1006;;
####
import pjPlot as plt
plt.initLineGraph()
years = "2011,2012,2013,2014,2015,2016,2017,2018,2019,2020,2021"
usa = "50008,51737,53246,55084,56730,57840,59886,62770,65052,63078,69231"
japan = "48761,49175,40935,38523,35006,39411,38903,39826,40590,40049,39340"
korea = "25100,25459,27180,29253,28737,29274,31601,33433,31937,31638,34801"
taiwan = "20839,21256,21945,22844,22753,23071,25062,25826,25903,28405,33775"
plt.plot(years,usa,"USA",0, 0, 255, 255)
plt.plot(years,japan,"Japan",255, 0, 0, 255)
plt.plot(years,korea,"Korea",255, 140, 0, 255) # DarkOrange
plt.plot(years,taiwan,"Taiwan",0, 255, 0, 255)
plt.title("GDP per Person ( unit:US Dollars, from:IMF )")
plt.xLabel("Year")
plt.yLabel("GDP per Person [ unit:US Dollars ]")
###
destAbsPath=lse.sandBoxProjDirPath + "/images/plot.png"
plt.saveFig(destAbsPath)
####
import pjWebView as wv
wv.loadRequest("file://" + destAbsPath, 0, 0, 375, 281 ) ## (x,y,w,h) isNot Used in PeterJohnNumPy;;
####
pj.setInputPromptLabelStr(">>>")
pj.setInputResultLabelStr("")
####
import pjSpeech as sp
from pjSpeech import speechSyntheSpeak as speak
##pj.setInputResultLabelStr("speak('In the name of King Jesus, I Order you Viper to Come Out Of her!!')")

def gameLoop():
    noope=0 # Replace with your Code.
tk.startTimerFunctionAfter("TutorialSeason002:s001calc.gameLoop", 0.2)
