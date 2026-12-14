#pjTcpClientThread.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002")
lse.errToFile()
####


  ####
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
        whileBreak = True

  ####
  def sendCompletionWord(self):
    sockInLoop=self.sockInLoop
    try:
      completionBytes = bytes(self.completionWord, encoding="utf-8")
      sockInLoop.send(completionBytes)
      sockInLoop.close()
    except ConnectionResetError:
      tk.updateMainLabel("(sendCompletionWord)ConnectionResetError")