#s006pipInstallTest.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002")
lse.errToFile()

import pj
tk.updateMainLabel(
"Now you Can download and Install Python3 Package from PyPI. In order to Use PyPI, you Need to Connect Internet.")
tk.title("This shows How to Use 'pip' Module.")

####
def truncateOutFilePath() :
  try:
    import sys
    import os
    sys.stdout.seek(0, os.SEEK_SET)
    f = open(lse.outFilePath, 'w')
    for i in range(0,10) :
      f.write("\n")
    f.close()
    sys.stdout.seek(0, os.SEEK_SET)
  except IOError:
    pass

####
def displayPipListResult():
  maxLineNumber=9
  f = open(lse.outFilePath, 'r', encoding='UTF-8')
  dataList = f.readlines()
  f.close()
  tempStr = ""
  if len(dataList) <= maxLineNumber :
    for i in range(0, len(dataList) ) :
      tempStr += dataList[ i ]
  else :
    for i in range(len(dataList)-maxLineNumber, len(dataList)) :
      tempStr += dataList[ i ]
  try :
    tk.title( tempStr )
  except ValueError as e :
    pass

### Main;;
import pip
pip.main(['uninstall', '-y',  'examplePackageYassun'])
pip.main(['install', '--force-reinstall',  '--upgrade', 'examplePackageYassun'])
truncateOutFilePath()
from examplePackageYassun import example
pip.main(['list'])
displayPipListResult()
tk.appendTitleLabel(\
"example.addOne(2):" + str(example.addOne(2)) )

def gameLoop():
    noope=0 # Replace with your Code.
tk.startTimerFunctionAfter("TutorialSeason002:s006pipInstallTest.gameLoop", 0.1)
