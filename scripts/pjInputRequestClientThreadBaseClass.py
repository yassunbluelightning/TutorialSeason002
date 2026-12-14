#pjInputRequestClientThreadBaseClass.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002")
lse.errToFile()

import time
import threading
import sys
import queue
import socket
class pjInputRequestClientThreadBaseClass(threading.Thread):
  ###
  def __init__(self, hostname, samePortNumber,
requestInputResultWord, completionWord, q):
    threading.Thread.__init__(self)
    self.hostname = hostname
    self.samePortNumber = samePortNumber
    self.requestInputResultWord = requestInputResultWord
    self.completionWord = completionWord
    self.q = q
    self.resultStr = ""

  ###
  def run(self):
    try :
      self.getNewBind()
    except ConnectionRefusedError:
      tk.updateMainLabel("(run)ConnectionRefusedError." + "\nIf you see this, ReStart this App.")
    self.getNewSock()
    self.afterConnected()

  ###
  def getNewBind(self) :
    hostname = self.hostname
    samePortNumber = self.samePortNumber
    requestInputResultWord = self.requestInputResultWord
    completionWord = self.completionWord
    roundRobinNumber = 0
    roundRobinMax = 32
    roundRobinWhileBreak = False
    while roundRobinWhileBreak == False:
      portNumber = ( roundRobinNumber % roundRobinMax ) + samePortNumber
      ##tk.updateMainLabel("portNumber:" + str(portNumber))
      ## "Line Folding" in One Word does Not Work.
      ## So We inserted "Explicit Line Joining" ( BackSlash ).
      retValue = pj.\
startTcpInputResultServer(
hostname, portNumber, requestInputResultWord, completionWord )
      if retValue == -1 :
        tk.updateMainLabel("Already in Use portNumber:" + str(portNumber) + "\nIf you See this, ReStart this App.")
        roundRobinNumber += 1
        if roundRobinNumber > roundRobinMax :
          roundRobinWhileBreak = True
          return
        continue
      else :
        self.portNumber = portNumber
        return

  ###
  def getNewSock(self) :
    hostname = self.hostname
    portNumber = self.portNumber
    sockInLoop = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sockInLoop.connect( ( hostname, portNumber ) )
    self.sockInLoop = sockInLoop
    self.portNumber = portNumber
    helloMsgBytes = b""
    try:
      self.recvHelloMsgBytes()
      return
      ########
    except ConnectionError:
      tk.updateMainLabel("(getNewSock)ConnectionError")

  ####
  def recvHelloMsgBytes(self):
    sockInLoop = self.sockInLoop
    helloMsgBytes = b""
    helloMsgBytes = sockInLoop.recv(5)
    helloMsgStr = helloMsgBytes.decode("utf-8")
    self.helloMsgStr = helloMsgStr
    ##tk.updateMainLabel("Received Msg:" + helloMsgStr)

  ####
  def afterConnected(self):
    tk.updateMainLabel( "ThreadName:" + self.name)
    if int( self.name[7:] ) == 1 :
      self.join()
    noop = 0 ###
    helloMsgStr = self.helloMsgStr
    tk.updateMainLabel( "PortNumber:" + str(self.portNumber) + "\nConnected." + "\nReceived helloMsg:" + helloMsgStr )

  ### When Called "self.print()", Thread.join;;RuntimeError Happens;;
  ###def print(self, anyStr) :
  ##  tk.appendTitleLabel(anyStr + '\n')

  ###
  def input(self, promptStr) :
    import sys
    import os
    sys.stdin.seek(0, os.SEEK_SET)
    pj.setInputPromptLabelStr(promptStr)
    ##resultStr = pj.getInputResultAfterEnterKey()
    ##tk.updateMainLabel("resultStr:"+resultStr)
    ##return resultStr
    ####pj.setInputResultLabelStr("")
    self.sendRequestInputResultWord()
    resultStr = self.recvResultStr()
    while resultStr == "HeartBeat" :
      self.sendRequestInputResultWord()
      resultStr = self.recvResultStr()
    return resultStr

  ###
  def recvResultStr(self):
    sockInLoop = self.sockInLoop
    msgBytes = b""
    count = 0
    fullMsgBytes = b""
    resultStr = ""
    whileBreak = False
    while whileBreak == False:
      count += 1
      ##tk.updateMainLabel("count:" + str(count))
      try:
        try :
          msgBytes = sockInLoop.recv(8)
        except OSError : ## Bad File Descriptor;;
          tk.updateMainLabel("(recvResultStr)OSError;BadFileDescriptor" )
          self.getNewSock()
          sockInLoop = self.sockInLoop
          msgBytes = sockInLoop.recv(8)
        fullMsgBytes += msgBytes
        ##tk.updateMainLabel("Received Msg(Each 8 Bytes):\n" + msgBytes.decode("utf-8") )
        #ConnectionReset occurs Here;;
        if len(msgBytes) <= 7:
          whileBreak = True
          resultStr = fullMsgBytes.decode("utf-8")
          self.resultStr = resultStr
          return resultStr
      except ConnectionResetError:
        tk.updateMainLabel("(recvResultStr)ConnectionResetError" )
        whileBreak = True

####
  def sendRequestInputResultWord(self):
    sockInLoop=self.sockInLoop
    try:
      requestInputResultBytes = bytes(self.requestInputResultWord, encoding="utf-8")
      try :
        sockInLoop.send(requestInputResultBytes)
      except BrokenPipeError :
        self.getNewSock()
        sockInLoop=self.sockInLoop
        sockInLoop.send(requestInputResultBytes)
      ## Don't close sockInLoop Here.
      ## Please Use sendCompletionWord() to Close sockInLoop.
    except ConnectionResetError:
      tk.updateMainLabel(
"(sendRequestInputResultWord)ConnectionResetError")

####
  def sendCompletionWord(self):
    sockInLoop=self.sockInLoop
    try:
      completionBytes = bytes(self.completionWord, encoding="utf-8")
      sockInLoop.send(completionBytes)
      sockInLoop.close()
    except ConnectionResetError:
      tk.updateMainLabel("(sendCompletionWord)ConnectionResetError")

###
  def keyPress(self, eventKeySym) :
    if tk.getEventKeySym() == "ControlC" :
    ##if eventKeySym == "ControlC" :
      tk.updateMainLabel("tk.eventKeySym():" + tk.getEventKeySym())