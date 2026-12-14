#s008plot.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason002")
lse.errToFile()
####
import pjWebView as wv
class pjWebViewHelperClass :
  def __init__(self):
    self.initGame()
  ####
  def initGame(self):
    pj.changeFromGamePadToEnglishKey()
    pj.changeEnglishKeyTo123()
    ###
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
  def createImgHTML(self, imgFileAbsPath) :
    self.destDir=lse.sandBoxProjDirPath +"/images"
    self.destFileName = "img.html"
    self.destAbsPath = self.destDir + "/" + self.destFileName
    with open(self.destAbsPath, mode='w', encoding='utf-8' ) as f:
      f.write('<html lang="ja">')
      f.write('<head>')
      f.write('<meta charset="UTF-8">')
      f.write('<meta name="viewport" content="width=device-width, initial-scale=1.0">')
      f.write('<meta http-equiv="X-UA-Compatible" content="ie=edge">')
      f.write('<title>table</title>')
      f.write('<style media="screen">')
      ##
      f.write('.equal-table. th,td{')
      f.write('border:1px #333 solid; /* Add Border */')
      f.write('}')
      ##
      f.write('.equal-table{')
      f.write('width: 100%;')
      f.write('table-layout: fixed;')
      ##f.write('border-collapse: collapse;')
      f.write('}')
      ##
      f.write('.top-left {')
      f.write('text-align: left;')
      f.write('vertical-align: top;')
      f.write('}')
      ##
      f.write('</style>')
      f.write('</head>')
      f.write('<body>')
      ####
      f.write('<img src="')
      f.write(imgFileAbsPath)
      f.write('" alt="plotView" width="414" height="310">')
      ####
      f.write('</body>')
      f.write('</html>')
  ####
  def createTextHTML(self, textFileAbsPath) :
    import html
    # 2. read TextFile
    try:
      with open(textFileAbsPath, "r", encoding="utf-8") as f:
            textContent = f.read()
    except FileNotFoundError:
      lse.print(f"⚠️ FileNotFound;'{input_txt_file}'")
    # 3. SpecialCharacter HtmlEscape and Replace NewLine;
    escapedText = html.escape(textContent)
    htmlLines = escapedText.replace("\n", "<br>\n")
    ####
    self.destDir=lse.sandBoxProjDirPath +"/images"
    self.destFileName = "txt.html"
    self.destAbsPath = self.destDir + "/" + self.destFileName
    with open(self.destAbsPath, mode='w', encoding='utf-8' ) as f:
      f.write('<html lang="ja">')
      f.write('<head>')
      f.write('<meta charset="UTF-8">')
      f.write('<meta name="viewport" content="width=device-width, initial-scale=1.0">')
      f.write('<meta http-equiv="X-UA-Compatible" content="ie=edge">')
      f.write('<title>table</title>')
      f.write('<style media="screen">')
      ##
      f.write('.equal-table. th,td{')
      f.write('border:1px #333 solid; /* Add Border */')
      f.write('}')
      ##
      f.write('.equal-table{')
      f.write('width: 100%;')
      f.write('table-layout: fixed;')
      ##f.write('border-collapse: collapse;')
      f.write('}')
      ##
      f.write('.top-left {')
      f.write('text-align: left;')
      f.write('vertical-align: top;')
      f.write('}')
      ##
      f.write('body {{')
      f.write('font-family: "Helvetica Neue", Arial, "Hiragino Kaku Gothic ProN", "Hiragino Sans", "Meiryo, sans-serif"; ')
      f.write('line-height: 1.8;')
      f.write('color: #333333;')
      f.write('background-color: #f9f9f9;')
      f.write('margin: 0;')
      f.write('padding: 40px 20px;')
      f.write('}}')
      f.write('.container {{')
      f.write('max-width: 800px;')
      f.write('margin: 0 auto;')
      f.write('background-color: #ffffff;')
      f.write('padding: 40px;')
      f.write('border-radius: 8px;')
      f.write('box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);')
      f.write('word-wrap: break-word;')
      f.write('}}')
      ##
      f.write('</style>')
      f.write('</head>')
      f.write('<body>')
      ####
      f.write('<div class="container">')
      f.write(htmlLines)
      f.write('</div>')
      ####
      f.write('</body>')
      f.write('</html>')
  ####
  def showHTML(self) :
    self.destDir=lse.sandBoxProjDirPath +"/images"
    self.destFileName = "img.html"
    self.destAbsPath = self.destDir + "/" + self.destFileName
    import pjWebView as wv
    x,y = tk.getSysSpritePositionList("Canvas")
    w, h = tk.getSysSpriteSizeList("Canvas")
    lse.print(f"Canvas;x,y,w,h;{x,y,w,h}")
    if self.scrWidth >= self.scrHeight : ## LandScape;
      wv.initWebViewFrame(x,self.scrHeight-y-(255+15)*self.ratioY,w,h-(0)*self.ratioY )
    else : ## PortRait;
      wv.initWebViewFrame(x,self.scrHeight-y-(270+10)*self.ratioY,w,h*1.1)
    ####
    wv.setURL("file://" + self.destAbsPath)
    wv.setBackGroundColor(0,0,0,0)
    ##UIColor.clear;YassunAdd;2026-0524;
    ##wv.setBackGroundColor(200,250,200,255) ##LightGray;YassunAdd;2026-0524;
    wv.addToSuperview()
  ####
  def hideHTML(self) :
    import pjWebView as wv
    wv.removeFromSuperview()
####
tk.updateMainLabel(
"This Analysis shows Only Japan has Gotten Worse Through Ten Years of the 'AbeNomics' Great DePression.")
tk.title("'pjPlot' is Similar to 'Matplotlib'.\n")
### for Testing;;
clList = [
"wvHelper.showHTML()\n",
"wv.removeFromSuperview()\n",
"plt.saveFig(lse.sandBoxProjDirPath + '/images/plot.png')\n"
]
try :
  f = open(lse.clHistoryFilePath, "a" )
  for i in range( 0, len(clList) ) :
    f.write( clList[ i ] )
  f.close()
except Exception as e :
  lse.printExc(e)
####
####from pjWebViewHelperClass import pjWebViewHelperClass
try :
  wvHelper = pjWebViewHelperClass()
  destAbsPath = lse.sandBoxProjDirPath + '/images/plot.png'
  wvHelper.createImgHTML(destAbsPath)
  destAbsPath = lse.sandBoxProjDirPath + '/scripts/s008plot.py'
  wvHelper.createTextHTML(destAbsPath)
except Exception as e :
  lse .printExc(e)
##wvHelper.showHTML()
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
pj.loadCommandLineHistory()
pj.changeFromGamePadToEnglishKey()
pj.changeEnglishKeyTo123()
pj.setInputPromptLabelStr(">>>")
pj.setInputResultLabelStr("wvHelper.showHTML()")
##
pj.setIntegratedEnterKeyApp(1)
pj.setAppendTitleLabelApp(1)
pj.setEveryTimeInputResultClearApp(1)
####pj.moveInputFieldToBottom()##YassunRemoved;2026-1006;;
####
####
def gameLoop():
  noop = 0 # Replace with your Code.
tk.startTimerFunctionAfter("TutorialSeason002:s008plot.gameLoop", 1.0)
