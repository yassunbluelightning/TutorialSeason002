#s007tellMeAt.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.errToFile()
###
import pjGeo as geo
class pjTellMeAtClass:
  def __init__(self):
    self.initGame()

  def initGame(self):
    pj.changeFromGamePadToEnglishKey()
    pj.changeEnglishKeyTo123()
    pj.setInputPromptLabelStr("Destination Address")
    ###
    self.destSearchKey = "jusohigashi 2-12-1" # for RealMachine
    ##self.destSearchKey = "jp532-0021" # for Even RealMachine
    ###self.destSearchKey = "jp532-0021" # for Simulator
    pj.setInputResultLabelStr( self.destSearchKey )
    ####
    self.speed = 2.0 #### Needs to be More than 1.20;;Apple's Restriction;less than 50times within 60seconds;
    ####geo.initMapView()
    self.scrWidth = tk.getScrWidth()
    self.scrHeight = tk.getScrHeight()
    self.iPhone6dot5inchHeightPortRait = 896 ##YassunAdd;2026-0701;
    self.iPhone6dot5inchHeightLandScape = 414 ##YassunAdd;2026-0701;
    self.iPhone6dot5inchWidthPortRait = 414 ##YassunAdd;2026-0701;
    self.iPhone6dot5inchWidthLandScape = 896 ##YassunAdd;2026-0701;
    if self.scrWidth >= self.scrHeight : ## LandScape;
      self.ratioX = self.scrWidth / self.iPhone6dot5inchWidthLandScape
      self.ratioY = self.scrHeight / self.iPhone6dot5inchHeightLandScape
    else : ## PortRait;
      self.ratioX = self.scrWidth / self.iPhone6dot5inchWidthPortRait
      self.ratioY = self.scrHeight / self.iPhone6dot5inchHeightPortRait
    ####
    self.destDir=lse.sandBoxProjDirPath +"/images"
    self.destFileName = "image.html"
    self.destAbsPath = self.destDir + "/" + self.destFileName
    ####
    x,y = tk.getSysSpritePositionList("Canvas")
    w, h = tk.getSysSpriteSizeList("Canvas")
    lse.print(f"Canvas;x,y,w,h;{x,y,w,h}")
    if self.scrWidth >= self.scrHeight : ## LandScape;
      geo.initMapViewFrame(x,self.scrHeight-y-255*self.ratioY,w,h-60*self.ratioY )
    else : ## PortRait;
      geo.initMapViewFrame(x,self.scrHeight-y-270*self.ratioY,w,h)
    geo.setSearchKeyUpdated( 1 )
  ####
  def updateMapMainLabel(self) :
    geo.updateCurrentLoc()
    geo.setCurrentAnnotation()
    geo.setDestAnnotation()
    geo.updateRegion()
    geo.updateRoute()
    currentLocLati = str(geo.getCurrentLocLati())
    currentLocLongi = str(geo.getCurrentLocLongi())
    destLocLati = str(geo.getDestLocLati())
    destLocLongi = str(geo.getDestLocLongi())
    horizonAccuracy = geo.getHorizonAccuracy()
    dist = geo.getDist()
    distStr = str( dist )
    tk.updateMainLabel(
      "yourLoc:("+currentLocLati[0:10]+","+currentLocLongi[0:10]+")\n"+
      "horizonAccuracy in yourLoc:"+str(int(horizonAccuracy))+"[m]\n"+
      "destLoc:("+destLocLati[0:10]+","+destLocLongi[0:10]+")\n"+
      "dist:"+distStr[0:10]
    )####
    tk.title("PeterJohn GeoCoding")
    if dist >= 0 and dist <= 200 :
      tk.title("You Arrived.")
      ## sound.midi(0,81,3.0)
      ##sound.playSoundEffectsBundle(
      absPath=lse.bundleAppPath + \
        "/PeterJohnAudios/2022-0422-0420PM(fWri)aLarm.mp3"
      sound.playSoundEffects( absPath )
      ###pj.stopTimer()

  ####
  def processSearchKeyUpdated(self) :
    self.destSearchKey = pj.getInputResultLabelText()
    lse.print("\ndestSearchKey:"+self.destSearchKey) ####for DEBUG;
    result = geo.getDestLocGeoCodeFromSearchKey(self.destSearchKey) ###GeoCoding;
    if result == -1 :
      tk.updateMainLabel( "CouldNot Get GeoCode from the SearchKey." )
      geo.setSearchKeyUpdated( -1 )
      return
    ####
    destLocLati = str(geo.getDestLocLati())
    destLocLongi = str(geo.getDestLocLongi())
    lse.print("\ndestLoc:("+destLocLati[0:10]+","+destLocLongi[0:10]+")" ) ####for DEBUG;
    geo.setSearchKeyUpdated( -1 )
  ####
  def gameLoop(self) :
    try :
      if geo.getLocUseAuthorized() != 1 :
        return
      if geo.getMapViewNewLocDataisAvailable() != 1 :
        return
      if geo.getSearchKeyUpdated() == 1 :
          self.updateMapMainLabel()
          self.processSearchKeyUpdated()
          return
      self.updateMapMainLabel()
    except Exception as e :
      tk.stopTkTimer()
      tk.removeAllFromCanvas()
      lse.printExc(e)
####
tk.updateMainLabel(
"This shows How to Get the Current Location and How to Get the Location from the Address Information using GeoCoding.")
tk.title("'tellMeAt.py'")
####from pjTellMeAtClass import pjTellMeAtClass
tellMeAt = pjTellMeAtClass()
tk.startTimerFunctionAfter("TutorialSeason002:s007tellMeAt.tellMeAt.gameLoop", tellMeAt.speed)
