#s004startTcpInputResultServer.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002")
lse.errToFile()
####
tk.title("This shows how you Can Get the Result Inputted from Keyboard using TCP Socket Communication and MultiThreading. This Server ( pj.startTcpInputResultServer() ) Can Send Multiple of Times.")
###
pj.changeFromGamePadToEnglishKey()
pj.changeEnglishKeyToAbc()
pj.setEveryTimeInputResultClearApp(1)
###
hostname = "127.0.0.1"
samePortNumber = 12346 ## If "Already in Use portNumber" Happend, Please ReWrite the Value of this Variable by yourself.
requestInputResultWord = "Send Me InputResult."
completionWord = "Accomplished."
####
import time
import threading
import sys
import queue
import socket
from pjInputRequestClientThreadBaseClass import pjInputRequestClientThreadBaseClass
class TcpClientThread(pjInputRequestClientThreadBaseClass):
  ####
  def afterConnected(self):
    tk.updateMainLabel( "ThreadName:" + self.name)
    if int( self.name[7:] ) == 1 :
      self.join()
    ####
    helloMsgStr = self.helloMsgStr
    tk.updateMainLabel( "PortNumber:" + str(self.portNumber) + "\nConnected." + "\nReceived helloMsg:" + helloMsgStr )
    ####
    firstName = self.input(\
"Type your First Name.")
    tk.updateMainLabel(\
"firstName:" + firstName + "\n" )
    motherName = self.input(\
"Type the Name of your Mother.")
    tk.appendMainLabel(\
"motherName:" + motherName + "\n" )
    fatherName = self.input(\
"Type the Name of your Father.")
    tk.appendMainLabel(\
"fatherName:" + fatherName + "\n" )
    tk.title(firstName + " is one of kids of " + motherName + " and " + fatherName + ".\nWhat a Beautiful Family!!")
    pj.setInputPromptLabelStr("Thank you for watching.")
    self.sendCompletionWord()

#### Main Thread;;
import os
q = queue.Queue()
th = TcpClientThread(hostname, samePortNumber,
requestInputResultWord, completionWord,  q)
th.daemon=True ###ForWhenTouchedDismissButton;;
th.start()

def gameLoop():
    noope=0 # Replace with your Code.
tk.startTimerFunctionAfter("TutorialSeason002:s004startTcpInputResultServer.gameLoop", 0.1)
