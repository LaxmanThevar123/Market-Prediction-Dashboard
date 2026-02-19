import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objs as go
from datetime import datetime, timedelta
import pytz

# ----------------------------
# Configuration
# ----------------------------
INDIAN_TZ = pytz.timezone("Asia/Kolkata")

@st.cache_data
def get_nse_stocks():
    return [
        "20MICRONS","21STCENMGM","360ONE","3IINFOLTD","3MINDIA","3PLAND","5PAISA","63MOONS","A2ZINFRA",
        "AAATECH","AADHARHFC","AAKASH","AAREYDRUGS","AARON","AARTECH","AARTIDRUGS","AARTIIND","AARTIPHARM","AARTISURF",
        "AARVI","AAVAS","ABAN","ABB","ABBOTINDIA","ABCAPITAL","ABCOTS","ABDL","ABFRL","ABINFRA","ABLBL","ABMINTLLTD","ABREL",
        "ABSLAMC","ACC","ACCELYA","ACCURACY","ACE","ACEINTEG","ACI","ACL","ACLGATI","ACMESOLAR","ACUTAAS","ADANIENSOL","ADANIENT",
        "ADANIGREEN","ADANIPORTS","ADANIPOWER","ADFFOODS","ADL","ADOR","ADROITINFO","ADSL","ADVANCE","ADVANIHOTR","ADVENZYMES","AEGISLOG",
        "AEGISVOPAK","AEROENTER","AEROFLEX","AERONEU","AETHER","AFCONS","AFFLE","AFFORDABLE","AFIL","AFSL","AGARIND","AGARWALEYE","AGI",
        "AGIIL","AGRITECH","AGROPHOS","AGSTRA","AHCL","AHLADA","AHLEAST","AHLUCONT","AIAENG","AIIL","AIRAN","AIROLAM","AJANTPHARM","AJAXENGG","AJMERA","AJOONI","AKASH","AKG","AKI","AKSHAR","AKSHARCHEM","AKSHOPTFBR","AKUMS","AKZOINDIA","ALANKIT","ALBERTDAVD","ALEMBICLTD","ALICON","ALIVUS","ALKALI","ALKEM","ALKYLAMINE","ALLCARGO","ALLDIGI","ALLTIME","ALMONDZ","ALOKINDS","ALPA","ALPHAGEO","ALPSINDUS","AMANTA","AMBER","AMBICAAGAR","AMBIKCO","AMBUJACEM","AMDIND","AMJLAND","AMNPLST","AMRUTANJAN","ANANDRATHI","ANANTRAJ","ANDHRAPAP","ANDHRSUGAR","ANGELONE","ANIKINDS","ANKITMETAL","ANMOL","ANSALAPI","ANTELOPUS","ANTGRAPHIC","ANTHEM","ANUHPHR","ANUP","ANURAS","APARINDS","APCL","APCOTEXIND","APEX","APLAPOLLO","APLLTD","APOLLO","APOLLOHOSP","APOLLOPIPE","APOLLOTYRE","APOLSINHOT","APTECHT","APTUS","ARCHIDPLY","ARCHIES","ARE&M","ARENTERP","ARFIN","ARIES","ARIHANTCAP","ARIHANTSUP","ARISINFRA",
        "ARKADE","ARMANFIN","AROGRANITE","ARROWGREEN","ARSHIYA","ARSSBL","ARTEMISMED","ARTNIRMAN","ARVEE","ARVIND","ARVINDFASN","ARVSMART",
        "ASAHIINDIA","ASAHISONG","ASAL","ASALCBR","ASHAPURMIN","ASHIANA","ASHIMASYN","ASHOKA","ASHOKAMET","ASHOKLEY","ASIANENE","ASIANHOTNR","ASIANPAINT","ASIANTILES","ASKAUTOLTD","ASMS","ASPINWALL","ASTEC","ASTERDM","ASTRAL","ASTRAMICRO","ASTRAZEN","ASTRON","ATALREAL","ATAM","ATGL","ATHERENERG","ATL","ATLANTAA","ATLANTAELE","ATLASCYCLE","ATUL","ATULAUTO","AUBANK","AURIGROW","AURIONPRO","AUROPHARMA","AURUM","AUSOMENT","AUTOAXLES","AUTOIND","AVADHSUGAR","AVALON","AVANTEL","AVANTIFEED","AVG","AVL","AVONMORE","AVROIND","AVTNPL","AWFIS","AWHCL","AWL","AXISBANK","AXISCADES","AXITA","AYMSYNTEX","AZAD","BAFNAPH","BAGFILMS","BAIDFIN","BAJAJ-AUTO","BAJAJCON","BAJAJELEC","BAJAJFINSV","BAJAJHCARE","BAJAJHFL","BAJAJHIND","BAJAJHLDNG","BAJAJINDEF","BAJEL","BAJFINANCE","BALAJEE","BALAJITELE","BALAMINES","BALAXI","BALKRISHNA","BALKRISIND","BALMLAWRIE","BALPHARMA","BALRAMCHIN","BALUFORGE","BANARBEADS","BANARISUG","BANCOINDIA","BANDHANBNK","BANG","BANKA","BANKBARODA","BANKINDIA","BANSALWIRE","BANSWRAS","BASF","BASML","BATAINDIA","BAYERCROP","BBL","BBOX","BBTC","BBTCL","BCG","BCLIND","BCONCEPTS","BDL","BEARDSELL","BECTORFOOD","BEDMUTHA","BEL","BELLACASA","BELRISE","BEML","BEPL","BERGEPAINT","BESTAGRO","BFINVEST","BFUTILITIE","BGLOBAL","BGRENERGY","BHAGCHEM","BHAGERIA","BHAGYANGR","BHANDARI","BHARATFORG","BHARATGEAR","BHARATRAS","BHARATSE","BHARATWIRE","BHARTIARTL","BHARTIHEXA","BHEL","BIGBLOC","BIKAJI","BIL","BILVYAPAR","BIOCON","BIOFILCHEM","BIRLACABLE","BIRLACORPN","BIRLAMONEY","BIRLANU","BLACKBUCK","BLAL","BLBLIMITED","BLISSGVS","BLKASHYAP","BLS","BLSE","BLUECHIP","BLUECOAST","BLUEDART","BLUEJET","BLUESTARCO","BLUESTONE","BLUSPRING","BMWVENTLTD","BODALCHEM","BOHRAIND","BOMDYEING","BORANA","BOROLTD","BORORENEW","BOROSCI","BOSCHLTD","BPCL","BPL","BRIGADE","BRIGHOTEL","BRITANNIA","BRNL","BROOKS","BSE","BSHSL","BSL","BSOFT","BTML","BUTTERFLY","BVCL","BYKE","CALSOFT","CAMLINFINE","CAMPUS","CAMS","CANBK","CANFINHOME","CANHLIFE","CANTABIL","CAPACITE","CAPITALSFB","CAPLIPOINT","CAPTRU-RE1","CAPTRUST","CARBORUNIV","CARERATING","CARRARO","CARTRADE","CARYSIL","CASTROLIND","CCCL","CCHHL","CCL","CDSL","CEATLTD","CEIGALL","CELEBRITY","CELLO","CEMPRO","CENTENKA","CENTEXT","CENTRALBK","CENTRUM","CENTUM","CENTURYPLY","CERA","CEREBRAINT","CESC","CEWATER","CGCL","CGPOWER","CHALET","CHAMBLFERT","CHEMBOND","CHEMBONDCH","CHEMCON","CHEMFAB","CHEMPLASTS","CHENNPETRO","CHEVIOT","CHOICEIN","CHOLAFIN","CHOLAHLDNG","CIEINDIA","CIFL","CIGNITITEC","CINELINE","CINEVISTA","CIPLA","CLEAN","CLEDUCATE","CLSEL","CMICABLES","CMSINFO","COALINDIA","COASTCORP","COCHINSHIP","COFFEEDAY","COFORGE","COHANCE","COLPAL","COMPINFO","COMPUSOFT","COMSYN","CONCOR","CONCORDBIO","CONFIPET","CONSOFINVT","CONTROLPR","CORALFINAC","CORDSCABLE","COROMANDEL","COSMOFIRST","COUNCODOS","CPCAP","CPEDU","CPPLUS","CRAFTSMAN","CRAMC","CREATIVE","CREATIVEYE","CREDITACC","CREST","CRISIL","CRIZAC","CROMPTON","CROWN","CSBBANK","CSLFINANCE","CTE","CUB","CUBEXTUB","CUMMINSIND","CUPID","CURAA","CYBERMEDIA","CYBERTECH","CYIENT","CYIENTDLM","DABUR","DALBHARAT","DALMIASUG","DAMCAPITAL","DAMODARIND","DANGEE","DATAMATICS","DATAPATTNS","DAVANGERE","DBCORP","DBEIL","DBL","DBOL","DBREALTY","DBSTOCKBRO","DCAL","DCBBANK","DCI","DCM","DCMFINSERV","DCMNVL","DCMSHRIRAM","DCMSRIND","DCW","DCXINDIA","DDEVPLSTIK","DECCANCE","DEEDEV","DEEPAKFERT","DEEPAKNTR","DEEPINDS","DELHIVERY","DELPH-RE","DELPHIFX","DELTACORP","DELTAMAGNT","DEN","DENORA","DENTA","DEVIT","DEVX","DEVYANI","DGCONTENT","DHAMPURSUG","DHANBANK","DHANUKA","DHARAN","DHARMAJ","DHRUV","DHUNINV","DIACABS","DIAMINESQ","DIAMONDYD","DICIND","DIFFNKG","DIGIDRIVE","DIGISPICE","DIGITIDE","DIGJAMLMTD","DIL","DISHTV","DIVGIITTS","DIVISLAB","DIXON","DJML","DLF","DLINKINDIA","DMART","DMCC","DNAMEDIA","DODLA","DOLATALGO","DOLLAR","DOLPHIN","DOMS","DONEAR","DPABHUSHAN","DPSCLTD","DPWIRES","DRCSYSTEMS","DREAMFOLKS","DREDGECORP","DRREDDY","DSSL","DTIL","DUCON","DVL","DWARKESH","DYCL","DYNAMATECH","DYNPRO","E2E","EASEMYTRIP","EASTSILK","EBGNG","ECLERX","ECOSMOBLTY","EDELWEISS","EDUCOMP","EFCIL","EICHERMOT","EIDPARRY","EIEL","EIFFL","EIHAHOTELS","EIHOTEL","EIMCOELECO","EKC","ELDEHSG","ELECON","ELECTCAST","ELECTHERM","ELGIEQUIP","ELGIRUBCO","ELIN","ELLEN","EMAMILTD","EMAMIPAP","EMAMIREAL","EMBDL","EMCURE","EMIL","EMKAY","EMMBI","EMSLIMITED","EMUDHRA","ENDURANCE","ENERGYDEV","ENGINERSIN","ENIL","ENRIN","ENTERO","EPACK","EPACKPEB","EPIGRAL","EPL","EQUIPPP","EQUITASBNK","ERIS","ESABINDIA","ESAFSFB","ESCORTS","ESSARSHPNG","ESSENTIA","ESTER","ETERNAL","ETHOSLTD","EUREKAFORB","EUROBOND","EUROPRATIK","EUROTEXIND","EVEREADY","EVERESTIND","EXCEL","EXCELINDUS","EXICOM","EXIDEIND","EXPLEOSOL","EXXARO","FABTECH","FACT","FAIRCHEMOR","FAZE3Q","FCL","FCONSUMER","FCSSOFT","FDC","FEDERALBNK","FEDFINA","FEL","FELDVR","FIBERWEB","FIEMIND","FILATEX","FILATFASH","FINCABLES","FINEORG","FINKURVE","FINOPB","FINPIPE","FIRSTCRY","FISCHER","FIVESTAR","FLAIR","FLEXITUFF","FLFL","FLUOROCHEM","FMGOETZE","FMNL","FOCUS","FOODSIN","FORCEMOT","FORTIS","FOSECOIND","FSL","FUSION","GABRIEL","GAEL","GAIL","GALAPREC","GALAXYSURF","GALLANTT","GANDHAR","GANDHITUBE","GANECOS","GANESHBE","GANESHCP","GANESHHOU","GANGAFORGE","GANGESSECU","GARFIBRES","GARUDA","GATECH","GATECHDVR","GATEWAY","GAYAHWS","GAYAPROJ","GCSL","GEECEE","GEEKAYWIRE","GEMAROMA","GENCON","GENESYS","GENSOL","GENUSPAPER","GENUSPOWER","GEOJITFSL","GESHIP","GFLLIMITED","GFSTEELS","GHCL","GHCLTEXTIL","GICHSGFIN","GICRE","GILLANDERS","GILLETTE","GINNIFILA","GIPCL","GKENERGY","GKWLIMITED","GLAND","GLAXO","GLENMARK","GLFL","GLOBAL","GLOBALE","GLOBALVECT","GLOBE","GLOBECIVIL","GLOBUSSPR","GLOSTERLTD","GLOTTIS","GMBREW","GMDCLTD","GMMPFAUDLR","GMRAIRPORT","GMRP&UI","GNA","GNFC","GOACARBON","GOCLCORP","GOCOLORS","GODAVARIB","GODFRYPHLP","GODIGIT","GODREJAGRO","GODREJCP","GODREJIND","GODREJPROP","GOENKA","GOKEX","GOKUL","GOKULAGRO","GOLDENTOBC","GOLDIAM","GOLDTECH","GOODLUCK","GOPAL","GOYALALUM","GPIL","GPPL","GPTHEALTH","GPTINFRA","GRANULES","GRAPHITE","GRASIM","GRAVITA","GREAVESCOT","GREENLAM","GREENPANEL","GREENPLY","GREENPOWER","GRINDWELL","GRINFRA","GRMOVER","GROBTEA","GRPLTD","GRSE","GRWRHITECH","GSFC","GSLSU","GSPL","GSS","GTECJAINX","GTL","GTLINFRA","GTPL","GUFICBIO","GUJALKALI","GUJAPOLLO","GUJGASLTD","GUJRAFFIA","GUJTHEM","GULFOILLUB","GULFPETRO","GULPOLY","GVKPIL","GVPIL","GVPTECH","GVT&D","HAL","HAPPSTMNDS","HAPPYFORGE","HARDWYN","HARIOMPIPE","HARRMALAYA","HARSHA","HATHWAY","HATSUN","HAVELLS","HAVISHA","HBLENGINE","HBSL","HCC","HCG","HCL-INSYS","HCLTECH","HDBFS","HDFCAMC","HDFCBANK","HDFCLIFE","HDIL","HEADSUP","HECPROJECT","HEG","HEIDELBERG","HEMIPROP","HERANBA","HERCULES","HERITGFOOD","HEROMOTOCO","HESTERBIO","HEUBACHIND","HEXATRADEX","HEXT","HFCL","HGINFRA","HGM","HGS","HIKAL","HILINFRA","HILTON","HIMATSEIDE","HINDALCO","HINDCOMPOS","HINDCON","HINDCOPPER","HINDOILEXP","HINDPETRO","HINDUNILVR","HINDWAREAP","HINDZINC","HIRECT","HISARMETAL","HITECH","HITECHCORP","HITECHGEAR","HLEGLAS","HLVLTD","HMAAGRO","HMT","HMVL","HNDFDS","HOMEFIRST","HONASA","HONAUT","HONDAPOWER","HPAL","HPIL","HPL","HSCL","HTMEDIA","HUBTOWN","HUDCO","HUHTAMAKI","HYBRIDFIN","HYUNDAI","ICDSLTD","ICEMAKE","ICICIBANK","ICICIGI","ICICIPRULI","ICIL","ICRA","IDBI","IDEA","IDEAFORGE","IDFCFIRSTB","IEX","IFBAGRO","IFBIND","IFCI","IFGLEXPOR","IGARASHI","IGCL","IGIL","IGL","IGPL","IIFL","IIFLCAPS","IITL","IKIO","IKS","IL&FSENGG","IL&FSTRANS","IMAGICAA","IMFA","IMPAL","IMPEXFERRO","INCREDIBLE","INDBANK","INDGN","INDHOTEL","INDIACEM","INDIAGLYCO","INDIAMART","INDIANB","INDIANCARD","INDIANHUME","INDIASHLTR","INDIGO","INDIGOPNTS","INDIQUBE","INDNIPPON","INDOAMIN","INDOBORAX","INDOCO","INDOFARM","INDORAMA","INDOSTAR","INDOTECH","INDOTHAI","INDOUS","INDOWIND","INDRAMEDCO","INDSWFTLAB","INDTERRAIN","INDUSINDBK","INDUSTOWER","INFIBEAM","INFOBEAN","INFOMEDIA","INFY","INGERRAND","INNOVACAP","INNOVANA","INOXGREEN","INOXINDIA","INOXWIND","INSECTICID","INSPIRISYS","INTELLECT","INTENTECH","INTERARCH","INTLCONV","INVENTURE","IOB","IOC","IOLCP","IONEXCHANG","IPCALAB","IPL","IRB","IRCON","IRCTC","IREDA","IRFC","IRIS","IRISDOREME","IRMENERGY","ISFT","ISGEC","ISHANCH","ITC","ITCHOTELS","ITDC","ITI","IVALUE","IVC","IVP","IXIGO","IZMO","J&KBANK","JAGRAN","JAGSNPHARM","JAIBALAJI","JAICORPLTD","JAINREC","JAIPURKURT","JAMNAAUTO","JARO","JASH","JAYAGROGN","JAYBARMARU","JAYNECOIND","JAYSREETEA","JBCHEPHARM","JBMA","JCHAC","JETFREIGHT","JGCHEM","JHS","JINDALPHOT","JINDALPOLY","JINDALSAW","JINDALSTEL","JINDRILL","JINDWORLD","JIOFIN","JISLDVREQS","JISLJALEQS","JITFINFRA","JKCEMENT","JKIL","JKIPL","JKLAKSHMI","JKPAPER","JKTYRE","JLHL","JMA","JMFINANCIL","JNKINDIA","JOCIL","JPASSOCIAT","JPOLYINVST","JPPOWER","JSFB","JSL","JSLL","JSWCEMENT","JSWENERGY","JSWHL","JSWINFRA","JSWSTEEL","JTEKTINDIA","JTLIND","JUBLCPL","JUBLFOOD","JUBLINGREA","JUBLPHARMA","JUNIPER","JUSTDIAL","JWL","JYOTHYLAB","JYOTICNC","JYOTISTRUC","KABRAEXTRU","KAJARIACER","KAKATCEM","KALAMANDIR","KALPATARU","KALYANI","KALYANIFRG","KALYANKJIL","KAMATHOTEL","KAMDHENU","KAMOPAINTS","KANANIIND","KANORICHEM","KANPRPLA","KANSAINER","KAPSTON","KARMAENG","KARURVYSYA","KAUSHALYA","KAVDEFENCE","KAYA","KAYNES","KCP","KCPSUGIND","KDDL","KEC","KECL","KEEPLEARN","KEI","KELLTONTEC","KERNEX","KESORAMIND","KEYFINSERV","KFINTECH","KHADIM","KHAICHEM","KHAITANLTD","KHANDSE","KICL","KILITCH","KIMS","KINGFA","KIOCL","KIRIINDUS","KIRLOSBROS","KIRLOSENG","KIRLOSIND","KIRLPNU","KITEX","KKCL","KMEW","KMSUGAR","KNRCON","KOHINOOR","KOKUYOCMLN","KOLTEPATIL","KOPRAN","KOTAKBANK","KOTARISUG","KOTHARIPET","KOTHARIPRO","KPEL","KPIGREEN","KPIL","KPITTECH","KPRMILL","KRBL","KREBSBIO","KRIDHANINF","KRISHANA","KRISHIVAL","KRITI","KRITIKA","KRITINUT","KRN","KRONOX","KROSS","KRSNAA","KRYSTAL","KSB","KSCL","KSHITIJPOL","KSL","KSOLVES","KTKBANK","KUANTUM","LAGNAM","LAKPRE","LAL","LALPATHLAB","LAMBODHARA","LANCORHOL","LANDMARK","LAOPALA","LASA","LATENTVIEW","LATTEYS","LAURUSLABS","LAXMICOT","LAXMIDENTL","LAXMIINDIA","LCCINFOTEC","LEMONTREE","LEXUS","LFIC","LGBBROSLTD","LGEINDIA","LGHL","LIBAS","LIBERTSHOE","LICHSGFIN","LICI","LIKHITHA","LINC","LINCOLN","LINDEINDIA","LLOYDSENGG","LLOYDSENT","LLOYDSME","LMW","LODHA","LOKESHMACH","LORDSCHLO","LOTUSDEV","LOTUSEYE","LOVABLE","LOYALTEX","LPDC","LT","LTF","LTFOODS","LTIM","LTTS","LUMAXIND","LUMAXTECH","LUPIN","LUXIND","LXCHEM","LYKALABS","LYPSAGEMS","M&M","M&MFIN","MAANALU","MACPOWER","MADHAV","MADHUCON","MADRASFERT","MAGADSUGAR","MAGNUM","MAHABANK","MAHAPEXLTD","MAHASTEEL","MAHEPC","MAHESHWARI","MAHLIFE","MAHLOG","MAHSCOOTER","MAHSEAMLES","MAITHANALL","MALLCOM","MALUPAPER","MAMATA","MANAKALUCO","MANAKCOAT","MANAKSIA","MANAKSTEEL","MANALIPETC","MANAPPURAM","MANBA","MANCREDIT","MANGALAM","MANGLMCEM","MANINDS","MANINFRA","MANKIND","MANOMAY","MANORAMA","MANORG","MANUGRAPH","MANYAVAR","MAPMYINDIA","MARALOVER","MARATHON","MARICO","MARINE","MARKOLINES","MARKSANS","MARSHALL","MARUTI","MASFIN","MASKINVEST","MASTEK","MASTERTR","MATRIMONY","MAWANASUG","MAXESTATES","MAXHEALTH","MAXIND","MAYURUNIQ","MAZDA","MAZDOCK","MBAPL","MBEL","MBLINFRA","MCL","MCLEODRUSS","MCLOUD","MCX","MEDANTA","MEDIASSIST","MEDICAMEQ","MEDICO","MEDPLUS","MEGASOFT","MEGASTAR","MEIL","MENONBE","MEP","METROBRAND","METROPOLIS","MFML","MFSL","MGEL","MGL","MHLXMIRU","MHRIL","MICEL","MIDHANI","MIDWESTLTD","MINDACORP","MINDTECK","MIRCELECTR","MIRZAINT","MITCON","MITTAL","MKPL","MMFL","MMP","MMTC","MOBIKWIK","MODIRUBBER","MODISONLTD","MODTHREAD","MOHITIND","MOIL","MOKSH","MOL","MOLDTECH","MOLDTKPAC","MONARCH","MONEYBOXX","MONTECARLO","MORARJEE","MOREPENLAB","MOSCHIP","MOTHERSON","MOTILALOFS","MOTISONS","MOTOGENFIN","MPHASIS","MPSLTD","MRF","MRPL","MSPL","MSTCLTD","MSUMI","MTARTECH","MTEDUCARE","MTNL","MUFIN","MUFTI","MUKANDLTD","MUKKA","MUKTAARTS","MUNJALAU","MUNJALSHOW","MURUDCERA","MUTHOOTCAP","MUTHOOTFIN","MUTHOOTMF","MVGJL","MWL","NACLIND","NAGAFERT","NAGREEKCAP","NAGREEKEXP","NAHARCAP","NAHARINDUS","NAHARPOLY","NAHARSPING","NAM-INDIA","NARMADA","NATCAPSUQ","NATCOPHARM","NATHBIOGEN","NATIONALUM","NAUKRI","NAVA","NAVINFLUOR","NAVKARCORP","NAVKARURB","NAVNETEDUL","NAZARA","NBCC","NBIFIN","NCC","NCLIND","NDGL","NDL","NDLVENTURE","NDRAUTO","NDTV","NECCLTD","NECLIFE","NELCAST","NELCO","NEOGEN","NESCO","NESTLEIND","NETWEB","NETWORK18","NEULANDLAB","NEWGEN","NEXTMEDIA","NFL","NGIL","NGLFINE","NH","NHPC","NIACL","NIBE","NIBL","NIITLTD","NIITMTS","NILAINFRA","NILASPACES","NILKAMAL","NINSYS","NIPPOBATRY","NIRAJ","NIRAJISPAT","NITCO","NITINSPIN","NITIRAJ","NIVABUPA","NKIND","NLCINDIA","NMDC","NOCIL","NOIDATOLL","NORBTEAEXP","NORTHARC","NOVAAGRI","NPST","NRAIL","NRBBEARING","NRL","NSIL","NSLNISP","NTPC","NTPCGREEN","NUCLEUS","NURECA","NUVAMA","NUVOCO","NYKAA","OAL","OBCL","OBEROIRLTY","OCCLLTD","ODIGMA","OFSS","OIL","OILCOUNTUB","OLAELEC","OLECTRA","OMAXAUTO","OMAXE","OMFREIGHT","OMINFRAL","OMKARCHEM","ONELIFECAP","ONEPOINT","ONESOURCE","ONGC","ONMOBILE","ONWARDTEC","OPTIEMUS","ORBTEXP","ORCHASP","ORCHPHARMA","ORICONENT","ORIENTALTL","ORIENTBELL","ORIENTCEM","ORIENTCER","ORIENTELEC","ORIENTHOT","ORIENTLTD","ORIENTPPR","ORIENTTECH","ORISSAMINE","ORTEL","ORTINGLOBE","OSIAHYPER","OSWALAGRO","OSWALGREEN","OSWALPUMPS","OSWALSEEDS","PACEDIGITK","PAGEIND","PAISALO","PAKKA","PALASHSECU","PALREDTEC","PANACEABIO","PANACHE","PANAMAPET","PANSARI","PAR","PARACABLES","PARADEEP","PARAGMILK","PARAS","PARASPETRO","PARKHOTELS","PARSVNATH","PASHUPATI","PASUPTAC","PATANJALI","PATELENG","PATELRMART","PATINTLOG","PAVNAIND","PAYTM","PCBL","PCJEWELLER","PDMJEPAPER","PDSL","PEARLPOLY","PENIND","PENINLAND","PERSISTENT","PETRONET","PFC","PFIZER","PFOCUS","PFS","PGEL","PGHH","PGHL","PGIL","PHOENIXLTD","PICCADIL","PIDILITIND","PIGL","PIIND","PILANIINVS","PILITA","PIONEEREMB","PITTIENG","PIXTRANS","PKTEA","PLASTIBLEN","PLATIND","PLAZACABLE","PNB","PNBGILTS","PNBHOUSING","PNC","PNCINFRA","PNGJL","POCL","PODDARMENT","POKARNA","POLICYBZR","POLYCAB","POLYMED","POLYPLEX","PONNIERODE","POONAWALLA","POWERGRID","POWERINDIA","POWERMECH","PPAP","PPL","PPLPHARMA","PRABHA","PRAENG","PRAJIND","PRAKASH","PRAKASHSTL","PRAXIS","PRECAM","PRECOT","PRECWIRE","PREMEXPLN","PREMIER","PREMIERENE","PREMIERPOL","PRESTIGE","PRICOLLTD","PRIMESECU","PRIMO","PRINCEPIPE","PRITI","PRITIKAUTO","PRIVISCL","PROSTARM","PROTEAN","PROZONER","PRSMJOHNSN","PRUDENT","PRUDMOULI","PSB","PSPPROJECT","PTC","PTCIL","PTL","PUNJABCHEM","PURVA","PVP","PVRINOX","PVSL","PYRAMID","QPOWER","QUADFUTURE","QUESS","QUICKHEAL","QUINTEGRA","RACE","RACLGEAR","RADAAN","RADHIKAJWE","RADIANTCMS","RADICO","RADIOCITY","RAILTEL","RAIN","RAINBOW","RAJESHEXPO","RAJMET","RAJOOENG","RAJRATAN","RAJRILTD","RAJSREESUG","RAJTV","RAJVIR","RALLIS","RAMANEWS","RAMAPHO","RAMASTEEL","RAMCOCEM","RAMCOIND","RAMCOSYS","RAMKY","RAMRAT","RANASUG","RANEHOLDIN","RATEGAIN","RATNAMANI","RATNAVEER","RAYMOND","RAYMONDLSL","RAYMONDREL","RBA","RBLBANK","RBZJEWEL","RCF","RCOM","RECLTD","REDINGTON","REDTAPE","REFEX","REGAAL","REGENCERAM","RELAXO","RELCHEMQ","RELIABLE","RELIANCE","RELIGARE","RELINFRA","RELTD","REMSONSIND","RENUKA","REPCOHOME","REPL","REPRO","RESPONIND","RETAIL","RGL","RHETAN","RHFL","RHIM","RHL","RICOAUTO","RIIL","RISHABH","RITCO","RITES","RKDL","RKEC","RKFORGE","RKSWAMY","RMDRIP","RML","RNBDENIMS","ROHLTD","ROLEXRINGS","ROLLT","ROLTA","ROML","ROSSARI","ROSSELLIND","ROSSTECH","ROTO","ROUTE","RPEL","RPGLIFE","RPOWER","RPPINFRA","RPPL","RPSGVENT","RPTECH","RRKABEL","RSSOFTWARE","RSWM","RSYSTEMS","RTNINDIA","RTNPOWER","RUBFILA","RUBICON","RUBYMILLS","RUCHINFRA","RUCHIRA","RUPA","RUSHIL","RUSTOMJEE","RVHL","RVNL","RVTH","S&SPOWER","SAATVIKGL","SABEVENTS","SABTNL","SADBHAV","SADBHIN","SADHNANIQ","SAFARI","SAGARDEEP","SAGCEM","SAGILITY","SAHYADRI","SAIL","SAILIFE","SAKAR","SAKHTISUG","SAKSOFT","SAKUMA","SALASAR","SALONA","SALSTEEL","SALZERELEC","SAMBHAAV","SAMBHV","SAMHI","SAMMAANCAP","SAMPANN","SANATHAN","SANCO","SANDESH","SANDHAR","SANDUMA","SANGAMIND","SANGHIIND","SANGHVIMOV","SANGINITA","SANOFI","SANOFICONR","SANSERA","SANSTAR","SANWARIA","SAPPHIRE","SARDAEN","SAREGAMA","SARLAPOLY","SARVESHWAR","SASKEN","SASTASUNDR","SATIA","SATIN","SAURASHCEM","SBC","SBCL","SBFC","SBGLP","SBICARD","SBILIFE","SBIN","SCHAEFFLER","SCHAND","SCHNEIDER","SCI","SCILAL","SCODATUBES","SCPL","SDBL","SEAMECLTD","SECMARK","SECURKLOUD","SEJALLTD","SELMC","SEMAC","SENCO","SENORES","SEPC","SEQUENT","SERVOTECH","SESHAPAPER","SETCO","SETUINFRA","SEYAIND","SFL","SGFIN","SGIL","SGL","SGLTL","SGMART","SHAH","SHAHALLOYS","SHAILY","SHAKTIPUMP","SHALBY","SHALPAINTS","SHANKARA","SHANTI","SHANTIGEAR","SHANTIGOLD","SHARDACROP","SHARDAMOTR","SHAREINDIA","SHEKHAWATI","SHEMAROO","SHILPAMED","SHIVALIK","SHIVAMAUTO","SHIVAMILLS","SHIVATEX","SHK","SHOPERSTOP","SHRADHA","SHREDIGCEM","SHREECEM","SHREEJISPG","SHREEPUSHK","SHREERAMA","SHRENIK","SHREYANIND","SHRINGARMS","SHRIPISTON","SHRIRAMFIN","SHRIRAMPPS","SHYAMCENT","SHYAMMETL","SHYAMTEL","SICALLOG","SIEMENS","SIGACHI","SIGIND","SIGMA","SIGNATURE","SIGNPOST","SIKKO","SIL","SILGO","SILINV","SILLYMONKS","SILVERTUC","SIMBHALS","SIMPLEXINF","SINCLAIR","SINDHUTRAD","SINTERCOM","SIRCA","SIS","SITINET","SIYSIL","SJS","SJVN","SKFINDIA","SKIL","SKIPPER","SKMEGGPROD","SKYGOLD","SMARTLINK","SMARTWORKS","SMCGLOBAL","SMLISUZU","SMLT","SMSLIFE","SMSPHARMA","SNOWMAN","SOBHA","SOFTTECH","SOLARA","SOLARINDS","SOLARWORLD","SOLEX","SOMANYCERA","SOMATEX","SOMICONVEY","SONACOMS","SONAMLTD","SONATSOFTW","SOTL","SOUTHBANK","SOUTHWEST","SPAL","SPANDANA","SPARC","SPCENET","SPECIALITY","SPECTRUM","SPENCERS","SPIC","SPLIL","SPLPETRO","SPMLINFRA","SPORTKING","SRD","SREEL","SRF","SRGHFL","SRHHYPOLTD","SRM","SRPL","SSDL","SSWL","STALLION","STANLEY","STAR","STARCEMENT","STARHEALTH","STARPAPER","STARTECK","STCINDIA","STEELCAS","STEELCITY","STEELXIND","STEL","STERTOOLS","STLNETWORK","STLTECH","STOVEKRAFT","STYL","STYLAMIND","STYLEBAAZA","STYRENIX","SUBEXLTD","SUBROS","SUDARSCHEM","SUKHJITS","SULA","SUMEETINDS","SUMICHEM","SUMIT","SUMMITSEC","SUNCLAY","SUNDARAM","SUNDARMFIN","SUNDRMBRAK","SUNDRMFAST","SUNDROP","SUNFLAG","SUNPHARMA","SUNTECK","SUNTV","SUPERHOUSE","SUPERSPIN","SUPRAJIT","SUPREME","SUPREMEENG","SUPREMEIND","SUPREMEINF","SUPRIYA","SURAJEST","SURAJLTD","SURAKSHA","SURANASOL","SURANAT&P","SURYALAXMI","SURYAROSNI","SURYODAY","SUTLEJTEX","SUULD","SUVEN","SUVIDHAA","SUYOG","SUZLON","SVLL","SVPGLOB","SWANCORP","SWANDEF","SWARAJENG","SWELECTES","SWIGGY","SWSOLAR","SYMPHONY","SYNCOMF","SYNGENE","SYRMA","SYSTMTXC","TAINWALCHM","TAJGVK","TAKE","TALBROAUTO","TANLA","TARACHAND","TARAPUR","TARC","TARIL","TARMAT","TARSONS","TASTYBITE","TATACAP","TATACHEM","TATACOMM","TATACONSUM","TATAELXSI","TATAINVEST","TATAPOWER","TATASTEEL","TATATECH","TATVA","TBOTEK","TBZ","TCI","TCIEXP","TCIFINANCE","TCPLPACK","TCS","TDPOWERSYS","TEAMGTY","TEAMLEASE","TECHM","TECHNOE","TECILCHEM","TEGA","TEJASNET","TEMBO","TERASOFT","TEXINFRA","TEXMOPIPES","TEXRAIL","TFCILTD","TFL","TGBHOTELS","THANGAMAYL","THEINVEST","THEJO","THELEELA","THEMISMED","THERMAX","THOMASCOOK","THOMASCOTT","THYROCARE","TI","TICL","TIGERLOGS","TIIL","TIINDIA","TIJARIA","TIL","TIMETECHNO","TIMKEN","TINNARUBR","TIPSFILMS","TIPSMUSIC","TIRUMALCHM","TIRUPATIFL","TITAGARH","TITAN","TMB","TMPV","TNPETRO","TNPL","TNTELE","TOKYOPLAST","TOLINS","TORNTPHARM","TORNTPOWER","TOTAL","TOUCHWOOD","TPHQ","TPLPLASTEH","TRACXN","TRANSRAILL","TRANSWORLD","TRAVELFOOD","TREEHOUSE","TREJHARA","TREL","TRENT","TRF","TRIDENT","TRIGYN","TRITURBINE","TRIVENI","TRU","TRUALT","TSFINV","TTKHLTCARE","TTKPRESTIG","TTL","TTML","TVSELECT","TVSHLTD","TVSMOTOR","TVSSCS","TVSSRICHAK","TVTODAY","TVVISION","UBL","UCAL","UCOBANK","UDS","UEL","UFBL","UFLEX","UFO","UGARSUGAR","UGROCAP","UJJIVANSFB","ULTRACEMCO","UMAEXPORTS","UMESLTD","UMIYA-MRO","UNICHEMLAB","UNIDT","UNIECOM","UNIENTER","UNIINFO","UNIMECH","UNIONBANK","UNIPARTS","UNITDSPR","UNITECH","UNITEDPOLY","UNITEDTEA","UNIVAFOODS","UNIVASTU","UNIVCABLES","UNIVPHOTO","UNOMINDA","UPL","URAVIDEF","URBANCO","URJA","USHAMART","USK","UTIAMC","UTKARSHBNK","UTTAMSUGAR","UYFINCORP","V2RETAIL","VADILALIND","VAIBHAVGBL","VAISHALI","VAKRANGEE","VALIANTLAB","VALIANTORG","VARDHACRLC","VARDMNPOLY","VARROC","VASCONEQ","VASWANI","VBL","VCL","VEDL","VEEDOL","VENKEYS","VENTIVE","VENUSPIPES","VENUSREM","VERANDA","VERTOZ","VESUVIUS","VETO","VGL","VGUARD","VHL","VHLTD","VIDHIING","VIJAYA","VIJIFIN","VIKASECO","VIKASLIFE","VIKRAMSOLR","VIKRAN","VIMTALABS","VINATIORGA","VINCOFE","VINDHYATEL","VINEETLAB","VINNY","VINYLINDIA","VIPCLOTHNG","VIPIND","VIPULLTD","VIRINCHI","VISAKAIND","VISASTEEL","VISHNU","VISHWARAJ","VIVIDHA","VLEGOV","VLSFINANCE","VMART","VMM","VMSTMT","VOLTAMP","VOLTAS","VPRPL","VRAJ","VRLLOG","VSSL","VSTIND","VSTL","VSTTILLERS","VTL","WAAREEENER","WAAREEINDO","WAAREERTL","WABAG","WALCHANNAG","WANBURY","WCIL","WEALTH","WEBELSOLAR","WEIZMANIND","WEL","WELCORP","WELENT","WELINV","WELSPUNLIV","WENDT","WESTLIFE","WEWIN","WEWORK","WHEELS","WHIRLPOOL","WILLAMAGOR","WINDLAS","WINDMACHIN","WINSOME","WIPL","WIPRO","WOCKPHARMA","WONDERLA","WORTHPERI","WSI","WSTCSTPAPR","XCHANGING","XELPMOC","XPROINDIA","XTGLOBAL","YAARI","YASHO","YATHARTH","YATRA","YESBANK","YUKEN","ZAGGLE","ZEEL","ZEELEARN","ZEEMEDIA","ZENITHEXPO","ZENITHSTL","ZENSARTECH","ZENTEC","ZFCVINDIA","ZIMLAB","ZODIAC","ZODIACLOTH","ZOTA","ZUARI","ZUARIIND","ZYDUSLIFE","ZYDUSWELL"
    ]

# Pattern success rates (Bulkowski)
PATTERN_DATA = {
    "Inverse Head & Shoulders": {"type": "Bullish", "success": 89},
    "Double Bottom": {"type": "Bullish", "success": 88},
    "Triple Bottom": {"type": "Bullish", "success": 87},
    "Descending Triangle": {"type": "Bearish", "success": 87},
    "Rectangle Top": {"type": "Bullish", "success": 85},
    "Rectangle Bottom": {"type": "Bullish", "success": 85},
    "Bull Flag": {"type": "Bullish", "success": 85},
    "Ascending Triangle": {"type": "Bullish", "success": 83},
    "Rising Wedge": {"type": "Bearish", "success": 81},
    "Head & Shoulders Top": {"type": "Bearish", "success": 81},
    "Falling Wedge": {"type": "Bullish", "success": 74},
    "Pennant": {"type": "Neutral", "success": 46}
}

# ----------------------------
# Technical Functions
# ----------------------------
def calculate_support_resistance(df, window=20):
    try:
        df = df.copy()
        df['High_rolling'] = df['High'].rolling(window=window).max()
        df['Low_rolling'] = df['Low'].rolling(window=window).min()
        support = df['Low_rolling'].iloc[-1]
        resistance = df['High_rolling'].iloc[-1]
        return support, resistance
    except Exception:
        return 0, 0

def fibonacci_levels(df):
    try:
        high = df['High'].max()
        low = df['Low'].min()
        diff = high - low
        return {
            '0%': high,
            '23.6%': high - 0.236 * diff,
            '38.2%': high - 0.382 * diff,
            '50%': high - 0.5 * diff,
            '61.8%': high - 0.618 * diff,
            '100%': low
        }
    except Exception:
        return {'0%': 0, '23.6%': 0, '38.2%': 0, '50%': 0, '61.8%': 0, '100%': 0}

def detect_patterns(df):
    try:
        patterns = []
        if len(df) < 20:
            return patterns
        close = df['Close'].values
        high = df['High'].values
        low = df['Low'].values
        
        # Double Bottom
        if len(close) >= 20:
            window1 = close[-20:-10]
            window2 = close[-10:]
            if len(window1) > 0 and len(window2) > 0:
                left_min = window1.min()
                right_min = window2.min()
                if left_min > 0 and abs(left_min - right_min) / left_min < 0.03:
                    peak = close[-20 + np.argmin(window1) : -10].max() if len(close[-20 + np.argmin(window1) : -10]) > 0 else 0
                    if close[-1] > peak and peak > 0:
                        patterns.append("Double Bottom")
        
        # Head & Shoulders Top
        if len(close) >= 5:
            if close[-5] > close[-4] and close[-4] < close[-3] and close[-3] > close[-2] and close[-2] < close[-1]:
                if high[-3] > high[-5] and high[-3] > high[-1]:
                    patterns.append("Head & Shoulders Top")
        
        # Bull Flag
        if len(close) >= 10:
            if close[-5] > 0 and close[-10] < close[-5] and close[-5] > close[-1] and abs(close[-5] - close[-1]) / close[-5] < 0.05:
                patterns.append("Bull Flag")
        
        return patterns if patterns else ["No Strong Pattern"]
    except Exception:
        return ["No Strong Pattern"]

def calculate_macd(df):
    try:
        df = df.copy()
        exp1 = df['Close'].ewm(span=12).mean()
        exp2 = df['Close'].ewm(span=26).mean()
        df['MACD'] = exp1 - exp2
        df['Signal'] = df['MACD'].ewm(span=9).mean()
        df['MACD_Hist'] = df['MACD'] - df['Signal']
        return df
    except Exception:
        df['MACD'] = 0
        df['Signal'] = 0
        df['MACD_Hist'] = 0
        return df

def calculate_bollinger_bands(df, window=20):
    try:
        df = df.copy()
        df['BB_Middle'] = df['Close'].rolling(window).mean()
        bb_std = df['Close'].rolling(window).std()
        df['BB_Upper'] = df['BB_Middle'] + (bb_std * 2)
        df['BB_Lower'] = df['BB_Middle'] - (bb_std * 2)
        return df
    except Exception:
        df['BB_Middle'] = df['Close']
        df['BB_Upper'] = df['Close']
        df['BB_Lower'] = df['Close']
        return df

def calculate_adx(df, window=14):
    try:
        df = df.copy()
        df['H-L'] = df['High'] - df['Low']
        df['H-PC'] = abs(df['High'] - df['Close'].shift(1))
        df['L-PC'] = abs(df['Low'] - df['Close'].shift(1))
        df['TR'] = df[['H-L', 'H-PC', 'L-PC']].max(axis=1)
        
        df['+DM'] = np.where(
            (df['High'] - df['High'].shift(1)) > (df['Low'].shift(1) - df['Low']),
            np.maximum(df['High'] - df['High'].shift(1), 0), 0
        )
        df['-DM'] = np.where(
            (df['Low'].shift(1) - df['Low']) > (df['High'] - df['High'].shift(1)),
            np.maximum(df['Low'].shift(1) - df['Low'], 0), 0
        )
        
        tr_smooth = df['TR'].rolling(window).mean().replace(0, 1e-10)
        plus_dm_smooth = df['+DM'].rolling(window).mean()
        minus_dm_smooth = df['-DM'].rolling(window).mean()
        
        df['+DI'] = 100 * (plus_dm_smooth / tr_smooth)
        df['-DI'] = 100 * (minus_dm_smooth / tr_smooth)
        dx = 100 * (abs(df['+DI'] - df['-DI']) / (df['+DI'] + df['-DI']).replace(0, 1e-10))
        df['ADX'] = dx.rolling(window).mean()
        return df
    except Exception:
        df['ADX'] = 0
        df['+DI'] = 0
        df['-DI'] = 0
        return df

def add_technical_indicators(df):
    try:
        df = df.copy()
        df['SMA_20'] = df['Close'].rolling(20).mean()
        df['SMA_50'] = df['Close'].rolling(50).mean()
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
        rs = gain / loss.replace(0, 1e-10)
        df['RSI'] = 100 - (100 / (1 + rs))
        df = calculate_macd(df)
        df = calculate_bollinger_bands(df)
        df = calculate_adx(df)
        return df
    except Exception as e:
        st.error(f"Error calculating indicators: {e}")
        return df

def get_asset_data(asset_type, symbol, days=365):
    try:
        if asset_type == "Stock (India)":
            yf_symbol = symbol + ".NS"
        elif asset_type == "Crypto":
            yf_symbol = symbol if "-" in symbol else symbol + "-USD"
        elif asset_type == "Forex":
            yf_symbol = symbol + "=X" if not symbol.endswith("=X") else symbol
        else:
            yf_symbol = symbol

        data = yf.download(yf_symbol, period=f"{days}d", interval="1d")
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.droplevel(1)
        if data.empty:
            st.error(f"No data for {yf_symbol}")
            return pd.DataFrame()

        data = data.dropna()
        data = data[~data.index.duplicated(keep='first')]
        for col in ['Open', 'High', 'Low', 'Close', 'Volume']:
            if col not in data.columns:
                data[col] = data.get('Close', pd.Series(0, index=data.index))
        if data.index.tz is None:
            data.index = data.index.tz_localize("UTC").tz_convert(INDIAN_TZ)
        else:
            data.index = data.index.tz_convert(INDIAN_TZ)
        return data
    except Exception as e:
        st.error(f"Error: {e}")
        return pd.DataFrame()

# ----------------------------
# Streamlit App
# ----------------------------
st.set_page_config(page_title="AlphaPredict Pro – Technical Analysis", layout="wide")
st.title("📈 Advanced Technical Analysis Dashboard")
st.caption("Support/Resistance • Fibonacci • Chart Patterns • Multi-Indicator Signals")

# Sidebar
with st.sidebar:
    asset_type = st.selectbox("Asset Class", ["Stock (India)", "Crypto", "Forex", "Commodity"])
    
    if asset_type == "Stock (India)":
        nse_stocks = get_nse_stocks()
        symbol = st.selectbox("Symbol", nse_stocks)
    else:
        symbol_map = {
            "Crypto": ["BTC-USD", "ETH-USD", "XRP-USD", "SOL-USD", "DOGE-USD", "ADA-USD", "LTC-USD", "BCH-USD",
"AVAX-USD", "LINK-USD", "UNI-USD", "DOT-USD", "PEPE-USD", "TRX-USD", "XLM-USD", "XMR-USD",
"ZEC-USD", "USDT-USD", "USDC-USD", "FDUSD-USD", "BNB-USD"],
            "Forex": ["USDINR=X", "EURUSD=X"],
            "Commodity": ["GC=F", "SI=F"]
        }
        symbol = st.selectbox("Symbol", symbol_map[asset_type])
    
    days = st.selectbox("Historical Data", [90, 180, 365], index=1)

# Main App
df = get_asset_data(asset_type, symbol, days)
if df.empty:
    st.stop()

df = add_technical_indicators(df)

# Generate Signal
def generate_signals(df):
    try:
        signals = []
        confidence = 0
        current_price = df['Close'].iloc[-1]
        volume = df['Volume'].iloc[-1]
        avg_volume = df['Volume'].mean()
        rsi = df['RSI'].iloc[-1]

    # Support/Resistance
    support, resistance = calculate_support_resistance(df)
    if current_price < support * 0.98:
        signals.append("Price below support → Bullish")
        confidence += 20
    elif current_price > resistance * 1.02:
        signals.append("Price above resistance → Bearish")
        confidence += 20

    # RSI
    if rsi < 30:
        signals.append("RSI < 30 → Oversold (Bullish)")
        confidence += 25
    elif rsi > 70:
        signals.append("RSI > 70 → Overbought (Bearish)")
        confidence += 25

    # MACD
    if df['MACD'].iloc[-1] > df['Signal'].iloc[-1]:
        signals.append("MACD > Signal → Bullish")
        confidence += 20
    else:
        signals.append("MACD < Signal → Bearish")
        confidence += 20

    # Bollinger Bands
    if current_price <= df['BB_Lower'].iloc[-1]:
        signals.append("Price at Lower BB → Oversold (Bullish)")
        confidence += 15
    elif current_price >= df['BB_Upper'].iloc[-1]:
        signals.append("Price at Upper BB → Overbought (Bearish)")
        confidence += 15

    # ADX
    adx = df['ADX'].iloc[-1]
    if adx > 25:
        if df['+DI'].iloc[-1] > df['-DI'].iloc[-1]:
            signals.append("Strong Uptrend (ADX > 25)")
            confidence += 15
        else:
            signals.append("Strong Downtrend (ADX > 25)")
            confidence += 15

    # SMA
    if df['SMA_20'].iloc[-1] > df['SMA_50'].iloc[-1]:
        signals.append("SMA20 > SMA50 → Uptrend")
        confidence += 10
    else:
        signals.append("SMA20 < SMA50 → Downtrend")
        confidence += 10

    # Volume
    if volume > avg_volume * 1.5:
        signals.append("Volume Spike → Confirms Momentum")
        confidence += 10

    # Patterns
    patterns = detect_patterns(df)
    for pat in patterns:
        if pat in PATTERN_DATA:
            score = min(PATTERN_DATA[pat]["success"], 25)
            if PATTERN_DATA[pat]["type"] == "Bullish":
                signals.append(f"{pat} → Bullish")
                confidence += score
            elif PATTERN_DATA[pat]["type"] == "Bearish":
                signals.append(f"{pat} → Bearish")
                confidence += score

    confidence = min(confidence, 100)
    buy_signals = sum(1 for s in signals if "Bullish" in s or "Uptrend" in s or "Oversold" in s)
    sell_signals = sum(1 for s in signals if "Bearish" in s or "Downtrend" in s or "Overbought" in s)
    
    if confidence >= 80:
        if buy_signals > sell_signals:
            overall = "🟢 STRONG BUY"
        elif sell_signals > buy_signals:
            overall = "🔴 STRONG SELL"
        else:
            overall = "⚪ HOLD"
    else:
        if buy_signals > sell_signals:
            overall = "🟡 BUY"
        elif sell_signals > buy_signals:
            overall = "🟠 SELL"
        else:
            overall = "⚪ HOLD"
    
        return overall, confidence, signals
    except Exception as e:
        st.error(f"Error generating signals: {e}")
        return "⚪ HOLD", 0, ["Error calculating signals"]

try:
    overall_signal, confidence, detailed_signals = generate_signals(df)
except Exception as e:
    st.error(f"Signal error: {e}")
    st.stop()

# Display Signal
st.subheader("🎯 Trading Signal")
col1, col2 = st.columns(2)
with col1:
    st.metric("Recommendation", overall_signal)
with col2:
    st.metric("Confidence Score", f"{confidence}%")

# Charts
st.subheader("📊 Price Chart with Technical Levels")
fig = go.Figure()
fig.add_trace(go.Candlestick(x=df.index, open=df['Open'], high=df['High'], low=df['Low'], close=df['Close'], name='Price'))
fig.add_trace(go.Scatter(x=df.index, y=df['SMA_20'], line=dict(color='orange'), name='SMA 20'))
fig.add_trace(go.Scatter(x=df.index, y=df['SMA_50'], line=dict(color='purple'), name='SMA 50'))

# Support/Resistance
support, resistance = calculate_support_resistance(df)
fig.add_hline(y=support, line_dash="dot", line_color="green", annotation_text="Support")
fig.add_hline(y=resistance, line_dash="dot", line_color="red", annotation_text="Resistance")

# Fibonacci
fib_levels = fibonacci_levels(df)
for level in ['38.2%', '61.8%']:
    fig.add_hline(y=fib_levels[level], line_dash="dash", line_color="blue", 
                 annotation_text=f"Fib {level}")

fig.update_layout(height=500, title=f"{symbol} Technical Analysis")
st.plotly_chart(fig, use_container_width=True)

# Momentum Indicators
st.subheader("📈 Momentum & Volatility")

# RSI
fig_rsi = go.Figure()
fig_rsi.add_trace(go.Scatter(x=df.index, y=df['RSI'], name='RSI'))
fig_rsi.add_hline(y=70, line_dash="dot", line_color="red")
fig_rsi.add_hline(y=30, line_dash="dot", line_color="green")
fig_rsi.update_layout(height=200, title="RSI", yaxis_range=[0,100])
st.plotly_chart(fig_rsi, use_container_width=True)

# MACD
fig_macd = go.Figure()
fig_macd.add_trace(go.Scatter(x=df.index, y=df['MACD'], name='MACD'))
fig_macd.add_trace(go.Scatter(x=df.index, y=df['Signal'], name='Signal'))
fig_macd.add_bar(x=df.index, y=df['MACD_Hist'], name='Histogram')
fig_macd.update_layout(height=200, title="MACD")
st.plotly_chart(fig_macd, use_container_width=True)

# ADX
fig_adx = go.Figure()
fig_adx.add_trace(go.Scatter(x=df.index, y=df['ADX'], name='ADX'))
fig_adx.add_hline(y=25, line_dash="dot", line_color="blue")
fig_adx.update_layout(height=200, title="ADX (Trend Strength)")
st.plotly_chart(fig_adx, use_container_width=True)

# ----------------------------
# 🔍 DYNAMIC CONFIDENCE BREAKDOWN
# ----------------------------
st.subheader("🎯 Confidence Breakdown by Technique (for Selected Asset)")

def get_dynamic_confidence_breakdown(df, asset_class):
    try:
        breakdown = []
        current_price = df['Close'].iloc[-1]
        volume = df['Volume'].iloc[-1]
        avg_volume = df['Volume'].mean()
        rsi = df['RSI'].iloc[-1]
    
    # 1. Support/Resistance
    support, resistance = calculate_support_resistance(df)
    sr_conf = 0
    sr_status = "Neutral"
    if current_price < support * 0.98:
        sr_conf = 20
        sr_status = "Bullish (Price < Support)"
    elif current_price > resistance * 1.02:
        sr_conf = 20
        sr_status = "Bearish (Price > Resistance)"
    breakdown.append({"Technique": "Support/Resistance", "Status": sr_status, "Confidence Added": sr_conf})

    # 2. Fibonacci
    fib_conf = 0
    fib_status = "Neutral"
    fib_levels = fibonacci_levels(df)
    if abs(current_price - fib_levels['61.8%']) / fib_levels['61.8%'] < 0.01:
        fib_conf = 15
        fib_status = "Bullish Reversal Zone (61.8%)"
    elif abs(current_price - fib_levels['38.2%']) / fib_levels['38.2%'] < 0.01:
        fib_conf = 10
        fib_status = "Bearish Reversal Zone (38.2%)"
    breakdown.append({"Technique": "Fibonacci Retracement", "Status": fib_status, "Confidence Added": fib_conf})

    # 3. RSI
    rsi_conf = 0
    rsi_status = "Neutral"
    if rsi < 30:
        rsi_conf = 25
        rsi_status = "Oversold (Bullish)"
    elif rsi > 70:
        rsi_conf = 25
        rsi_status = "Overbought (Bearish)"
    breakdown.append({"Technique": "RSI", "Status": rsi_status, "Confidence Added": rsi_conf})

    # 4. MACD
    macd_conf = 0
    macd_status = "Neutral"
    if df['MACD'].iloc[-1] > df['Signal'].iloc[-1]:
        macd_conf = 20
        macd_status = "Bullish Crossover"
    else:
        macd_conf = 20
        macd_status = "Bearish Crossover"
    breakdown.append({"Technique": "MACD", "Status": macd_status, "Confidence Added": macd_conf})

    # 5. Bollinger Bands
    bb_conf = 0
    bb_status = "Neutral"
    if current_price <= df['BB_Lower'].iloc[-1]:
        bb_conf = 15
        bb_status = "Oversold (Bullish)"
    elif current_price >= df['BB_Upper'].iloc[-1]:
        bb_conf = 15
        bb_status = "Overbought (Bearish)"
    breakdown.append({"Technique": "Bollinger Bands", "Status": bb_status, "Confidence Added": bb_conf})

    # 6. ADX
    adx_conf = 0
    adx_status = "Neutral"
    adx = df['ADX'].iloc[-1]
    if adx > 25:
        adx_conf = 15
        if df['+DI'].iloc[-1] > df['-DI'].iloc[-1]:
            adx_status = "Strong Uptrend"
        else:
            adx_status = "Strong Downtrend"
    breakdown.append({"Technique": "ADX (Trend Strength)", "Status": adx_status, "Confidence Added": adx_conf})

    # 7. SMA Crossover
    sma_conf = 0
    sma_status = "Neutral"
    if df['SMA_20'].iloc[-1] > df['SMA_50'].iloc[-1]:
        sma_conf = 10
        sma_status = "Uptrend"
    else:
        sma_conf = 10
        sma_status = "Downtrend"
    breakdown.append({"Technique": "SMA Crossover", "Status": sma_status, "Confidence Added": sma_conf})

    # 8. Volume
    vol_conf = 0
    vol_status = "Neutral"
    if volume > avg_volume * 1.5:
        vol_conf = 10
        vol_status = "Volume Spike Confirmed"
    breakdown.append({"Technique": "Volume Analysis", "Status": vol_status, "Confidence Added": vol_conf})

    # 9. Chart Patterns
    patterns = detect_patterns(df)
    pattern_conf = 0
    pattern_status = "No Pattern"
    for pat in patterns:
        if pat in PATTERN_DATA:
            score = min(PATTERN_DATA[pat]["success"], 25)
            pattern_conf = score
            pattern_status = f"{pat} ({PATTERN_DATA[pat]['type']})"
            break
    breakdown.append({"Technique": "Chart Pattern", "Status": pattern_status, "Confidence Added": pattern_conf})

        return breakdown
    except Exception:
        return [{"Technique": "Error", "Status": "Unable to calculate", "Confidence Added": 0}]

breakdown = get_dynamic_confidence_breakdown(df, asset_type)
conf_df = pd.DataFrame(breakdown)
conf_df["Confidence %"] = conf_df["Confidence Added"].apply(lambda x: f"{x}%")

st.dataframe(
    conf_df[["Technique", "Status", "Confidence %"]].style.set_properties(**{'text-align': 'left'}),
    use_container_width=True,
    hide_index=True
)

st.metric("✅ **Total Confidence for Selected Asset**", f"{confidence}%")

# Final Note
st.divider()
st.caption("✅ All signals based on technical analysis • Not financial advice • For educational use only")