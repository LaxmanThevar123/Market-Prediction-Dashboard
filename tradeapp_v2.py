import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objs as go
from datetime import datetime, timedelta
import pytz

INDIAN_TZ = pytz.timezone("Asia/Kolkata")

@st.cache_data
def get_nse_stocks():
    return [ "20MICRONS","21STCENMGM","360ONE","3IINFOLTD","3MINDIA","3PLAND","5PAISA","63MOONS","A2ZINFRA",
        "AAATECH","AADHARHFC","AAKASH","AAREYDRUGS","AARON","AARTECH","AARTIDRUGS","AARTIIND","AARTIPHARM","AARTISURF",
        "AARVI","AAVAS","ABAN","ABB","ABBOTINDIA","ABCAPITAL","ABCOTS","ABDL","ABFRL","ABINFRA","ABLBL","ABMINTLLTD","ABREL",
        "ABSLAMC","ACC","ACCELYA","ACCURACY","ACE","ACEINTEG","ACI","ACL","ACLGATI","ACMESOLAR","ACUTAAS","ADANIENSOL","ADANIENT",
        "ADANIGREEN","ADANIPORTS","ADANIPOWER","ADFFOODS","ADL","ADOR","ADROITINFO","ADSL","ADVANCE","ADVANIHOTR","ADVENZYMES","AEGISLOG",
        "AEGISVOPAK","AEROENTER","AEROFLEX","AERONEU","AETHER","AFCONS","AFFLE","AFFORDABLE","AFIL","AFSL","AGARIND","AGARWALEYE","AGI",
        "AGIIL","AGRITECH","AGROPHOS","AGSTRA","AHCL","AHLADA","AHLEAST","AHLUCONT","AIAENG","AIIL","AIRAN","AIROLAM","AJANTPHARM","AJAXENGG","AJMERA","AJOONI","AKASH","AKG","AKI","AKSHAR","AKSHARCHEM","AKSHOPTFBR","AKUMS","AKZOINDIA","ALANKIT","ALBERTDAVD","ALEMBICLTD","ALICON","ALIVUS","ALKALI","ALKEM","ALKYLAMINE","ALLCARGO","ALLDIGI","ALLTIME","ALMONDZ","ALOKINDS","ALPA","ALPHAGEO","ALPSINDUS","AMANTA","AMBER","AMBICAAGAR","AMBIKCO","AMBUJACEM","AMDIND","AMJLAND","AMNPLST","AMRUTANJAN","ANANDRATHI","ANANTRAJ","ANDHRAPAP","ANDHRSUGAR","ANGELONE","ANIKINDS","ANKITMETAL","ANMOL","ANSALAPI","ANTELOPUS","ANTGRAPHIC","ANTHEM","ANUHPHR","ANUP","ANURAS","APARINDS","APCL","APCOTEXIND","APEX","APLAPOLLO","APLLTD","APOLLO","APOLLOHOSP","APOLLOPIPE","APOLLOTYRE","APOLSINHOT","APTECHT","APTUS","ARCHIDPLY","ARCHIES","ARE&M","ARENTERP","ARFIN","ARIES","ARIHANTCAP","ARIHANTSUP","ARISINFRA",
        "ARKADE","ARMANFIN","AROGRANITE","ARROWGREEN","ARSHIYA","ARSSBL","ARTEMISMED","ARTNIRMAN","ARVEE","ARVIND","ARVINDFASN","ARVSMART",
        "ASAHIINDIA","ASAHISONG","ASAL","ASALCBR","ASHAPURMIN","ASHIANA","ASHIMASYN","ASHOKA","ASHOKAMET","ASHOKLEY","ASIANENE","ASIANHOTNR","ASIANPAINT","ASIANTILES","ASKAUTOLTD","ASMS","ASPINWALL","ASTEC","ASTERDM","ASTRAL","ASTRAMICRO","ASTRAZEN","ASTRON","ATALREAL","ATAM","ATGL","ATHERENERG","ATL","ATLANTAA","ATLANTAELE","ATLASCYCLE","ATUL","ATULAUTO","AUBANK","AURIGROW","AURIONPRO","AUROPHARMA","AURUM","AUSOMENT","AUTOAXLES","AUTOIND","AVADHSUGAR","AVALON","AVANTEL","AVANTIFEED","AVG","AVL","AVONMORE","AVROIND","AVTNPL","AWFIS","AWHCL","AWL","AXISBANK","AXISCADES","AXITA","AYMSYNTEX","AZAD","BAFNAPH","BAGFILMS","BAIDFIN","BAJAJ-AUTO","BAJAJCON","BAJAJELEC","BAJAJFINSV","BAJAJHCARE","BAJAJHFL","BAJAJHIND","BAJAJHLDNG","BAJAJINDEF","BAJEL","BAJFINANCE","BALAJEE","BALAJITELE","BALAMINES","BALAXI","BALKRISHNA","BALKRISIND","BALMLAWRIE","BALPHARMA","BALRAMCHIN","BALUFORGE","BANARBEADS","BANARISUG","BANCOINDIA","BANDHANBNK","BANG","BANKA","BANKBARODA","BANKINDIA","BANSALWIRE","BANSWRAS","BASF","BASML","BATAINDIA","BAYERCROP","BBL","BBOX","BBTC","BBTCL","BCG","BCLIND","BCONCEPTS","BDL","BEARDSELL","BECTORFOOD","BEDMUTHA","BEL","BELLACASA","BELRISE","BEML","BEPL","BERGEPAINT","BESTAGRO","BFINVEST","BFUTILITIE","BGLOBAL","BGRENERGY","BHAGCHEM","BHAGERIA","BHAGYANGR","BHANDARI","BHARATFORG","BHARATGEAR","BHARATRAS","BHARATSE","BHARATWIRE","BHARTIARTL","BHARTIHEXA","BHEL","BIGBLOC","BIKAJI","BIL","BILVYAPAR","BIOCON","BIOFILCHEM","BIRLACABLE","BIRLACORPN","BIRLAMONEY","BIRLANU","BLACKBUCK","BLAL","BLBLIMITED","BLISSGVS","BLKASHYAP","BLS","BLSE","BLUECHIP","BLUECOAST","BLUEDART","BLUEJET","BLUESTARCO","BLUESTONE","BLUSPRING","BMWVENTLTD","BODALCHEM","BOHRAIND","BOMDYEING","BORANA","BOROLTD","BORORENEW","BOROSCI","BOSCHLTD","BPCL","BPL","BRIGADE","BRIGHOTEL","BRITANNIA","BRNL","BROOKS","BSE","BSHSL","BSL","BSOFT","BTML","BUTTERFLY","BVCL","BYKE","CALSOFT","CAMLINFINE","CAMPUS","CAMS","CANBK","CANFINHOME","CANHLIFE","CANTABIL","CAPACITE","CAPITALSFB","CAPLIPOINT","CAPTRU-RE1","CAPTRUST","CARBORUNIV","CARERATING","CARRARO","CARTRADE","CARYSIL","CASTROLIND","CCCL","CCHHL","CCL","CDSL","CEATLTD","CEIGALL","CELEBRITY","CELLO","CEMPRO","CENTENKA","CENTEXT","CENTRALBK","CENTRUM","CENTUM","CENTURYPLY","CERA","CEREBRAINT","CESC","CEWATER","CGCL","CGPOWER","CHALET","CHAMBLFERT","CHEMBOND","CHEMBONDCH","CHEMCON","CHEMFAB","CHEMPLASTS","CHENNPETRO","CHEVIOT","CHOICEIN","CHOLAFIN","CHOLAHLDNG","CIEINDIA","CIFL","CIGNITITEC","CINELINE","CINEVISTA","CIPLA","CLEAN","CLEDUCATE","CLSEL","CMICABLES","CMSINFO","COALINDIA","COASTCORP","COCHINSHIP","COFFEEDAY","COFORGE","COHANCE","COLPAL","COMPINFO","COMPUSOFT","COMSYN","CONCOR","CONCORDBIO","CONFIPET","CONSOFINVT","CONTROLPR","CORALFINAC","CORDSCABLE","COROMANDEL","COSMOFIRST","COUNCODOS","CPCAP","CPEDU","CPPLUS","CRAFTSMAN","CRAMC","CREATIVE","CREATIVEYE","CREDITACC","CREST","CRISIL","CRIZAC","CROMPTON","CROWN","CSBBANK","CSLFINANCE","CTE","CUB","CUBEXTUB","CUMMINSIND","CUPID","CURAA","CYBERMEDIA","CYBERTECH","CYIENT","CYIENTDLM","DABUR","DALBHARAT","DALMIASUG","DAMCAPITAL","DAMODARIND","DANGEE","DATAMATICS","DATAPATTNS","DAVANGERE","DBCORP","DBEIL","DBL","DBOL","DBREALTY","DBSTOCKBRO","DCAL","DCBBANK","DCI","DCM","DCMFINSERV","DCMNVL","DCMSHRIRAM","DCMSRIND","DCW","DCXINDIA","DDEVPLSTIK","DECCANCE","DEEDEV","DEEPAKFERT","DEEPAKNTR","DEEPINDS","DELHIVERY","DELPH-RE","DELPHIFX","DELTACORP","DELTAMAGNT","DEN","DENORA","DENTA","DEVIT","DEVX","DEVYANI","DGCONTENT","DHAMPURSUG","DHANBANK","DHANUKA","DHARAN","DHARMAJ","DHRUV","DHUNINV","DIACABS","DIAMINESQ","DIAMONDYD","DICIND","DIFFNKG","DIGIDRIVE","DIGISPICE","DIGITIDE","DIGJAMLMTD","DIL","DISHTV","DIVGIITTS","DIVISLAB","DIXON","DJML","DLF","DLINKINDIA","DMART","DMCC","DNAMEDIA","DODLA","DOLATALGO","DOLLAR","DOLPHIN","DOMS","DONEAR","DPABHUSHAN","DPSCLTD","DPWIRES","DRCSYSTEMS","DREAMFOLKS","DREDGECORP","DRREDDY","DSSL","DTIL","DUCON","DVL","DWARKESH","DYCL","DYNAMATECH","DYNPRO","E2E","EASEMYTRIP","EASTSILK","EBGNG","ECLERX","ECOSMOBLTY","EDELWEISS","EDUCOMP","EFCIL","EICHERMOT","EIDPARRY","EIEL","EIFFL","EIHAHOTELS","EIHOTEL","EIMCOELECO","EKC","ELDEHSG","ELECON","ELECTCAST","ELECTHERM","ELGIEQUIP","ELGIRUBCO","ELIN","ELLEN","EMAMILTD","EMAMIPAP","EMAMIREAL","EMBDL","EMCURE","EMIL","EMKAY","EMMBI","EMSLIMITED","EMUDHRA","ENDURANCE","ENERGYDEV","ENGINERSIN","ENIL","ENRIN","ENTERO","EPACK","EPACKPEB","EPIGRAL","EPL","EQUIPPP","EQUITASBNK","ERIS","ESABINDIA","ESAFSFB","ESCORTS","ESSARSHPNG","ESSENTIA","ESTER","ETERNAL","ETHOSLTD","EUREKAFORB","EUROBOND","EUROPRATIK","EUROTEXIND","EVEREADY","EVERESTIND","EXCEL","EXCELINDUS","EXICOM","EXIDEIND","EXPLEOSOL","EXXARO","FABTECH","FACT","FAIRCHEMOR","FAZE3Q","FCL","FCONSUMER","FCSSOFT","FDC","FEDERALBNK","FEDFINA","FEL","FELDVR","FIBERWEB","FIEMIND","FILATEX","FILATFASH","FINCABLES","FINEORG","FINKURVE","FINOPB","FINPIPE","FIRSTCRY","FISCHER","FIVESTAR","FLAIR","FLEXITUFF","FLFL","FLUOROCHEM","FMGOETZE","FMNL","FOCUS","FOODSIN","FORCEMOT","FORTIS","FOSECOIND","FSL","FUSION","GABRIEL","GAEL","GAIL","GALAPREC","GALAXYSURF","GALLANTT","GANDHAR","GANDHITUBE","GANECOS","GANESHBE","GANESHCP","GANESHHOU","GANGAFORGE","GANGESSECU","GARFIBRES","GARUDA","GATECH","GATECHDVR","GATEWAY","GAYAHWS","GAYAPROJ","GCSL","GEECEE","GEEKAYWIRE","GEMAROMA","GENCON","GENESYS","GENSOL","GENUSPAPER","GENUSPOWER","GEOJITFSL","GESHIP","GFLLIMITED","GFSTEELS","GHCL","GHCLTEXTIL","GICHSGFIN","GICRE","GILLANDERS","GILLETTE","GINNIFILA","GIPCL","GKENERGY","GKWLIMITED","GLAND","GLAXO","GLENMARK","GLFL","GLOBAL","GLOBALE","GLOBALVECT","GLOBE","GLOBECIVIL","GLOBUSSPR","GLOSTERLTD","GLOTTIS","GMBREW","GMDCLTD","GMMPFAUDLR","GMRAIRPORT","GMRP&UI","GNA","GNFC","GOACARBON","GOCLCORP","GOCOLORS","GODAVARIB","GODFRYPHLP","GODIGIT","GODREJAGRO","GODREJCP","GODREJIND","GODREJPROP","GOENKA","GOKEX","GOKUL","GOKULAGRO","GOLDENTOBC","GOLDIAM","GOLDTECH","GOODLUCK","GOPAL","GOYALALUM","GPIL","GPPL","GPTHEALTH","GPTINFRA","GRANULES","GRAPHITE","GRASIM","GRAVITA","GREAVESCOT","GREENLAM","GREENPANEL","GREENPLY","GREENPOWER","GRINDWELL","GRINFRA","GRMOVER","GROBTEA","GRPLTD","GRSE","GRWRHITECH","GSFC","GSLSU","GSPL","GSS","GTECJAINX","GTL","GTLINFRA","GTPL","GUFICBIO","GUJALKALI","GUJAPOLLO","GUJGASLTD","GUJRAFFIA","GUJTHEM","GULFOILLUB","GULFPETRO","GULPOLY","GVKPIL","GVPIL","GVPTECH","GVT&D","HAL","HAPPSTMNDS","HAPPYFORGE","HARDWYN","HARIOMPIPE","HARRMALAYA","HARSHA","HATHWAY","HATSUN","HAVELLS","HAVISHA","HBLENGINE","HBSL","HCC","HCG","HCL-INSYS","HCLTECH","HDBFS","HDFCAMC","HDFCBANK","HDFCLIFE","HDIL","HEADSUP","HECPROJECT","HEG","HEIDELBERG","HEMIPROP","HERANBA","HERCULES","HERITGFOOD","HEROMOTOCO","HESTERBIO","HEUBACHIND","HEXATRADEX","HEXT","HFCL","HGINFRA","HGM","HGS","HIKAL","HILINFRA","HILTON","HIMATSEIDE","HINDALCO","HINDCOMPOS","HINDCON","HINDCOPPER","HINDOILEXP","HINDPETRO","HINDUNILVR","HINDWAREAP","HINDZINC","HIRECT","HISARMETAL","HITECH","HITECHCORP","HITECHGEAR","HLEGLAS","HLVLTD","HMAAGRO","HMT","HMVL","HNDFDS","HOMEFIRST","HONASA","HONAUT","HONDAPOWER","HPAL","HPIL","HPL","HSCL","HTMEDIA","HUBTOWN","HUDCO","HUHTAMAKI","HYBRIDFIN","HYUNDAI","ICDSLTD","ICEMAKE","ICICIBANK","ICICIGI","ICICIPRULI","ICIL","ICRA","IDBI","IDEA","IDEAFORGE","IDFCFIRSTB","IEX","IFBAGRO","IFBIND","IFCI","IFGLEXPOR","IGARASHI","IGCL","IGIL","IGL","IGPL","IIFL","IIFLCAPS","IITL","IKIO","IKS","IL&FSENGG","IL&FSTRANS","IMAGICAA","IMFA","IMPAL","IMPEXFERRO","INCREDIBLE","INDBANK","INDGN","INDHOTEL","INDIACEM","INDIAGLYCO","INDIAMART","INDIANB","INDIANCARD","INDIANHUME","INDIASHLTR","INDIGO","INDIGOPNTS","INDIQUBE","INDNIPPON","INDOAMIN","INDOBORAX","INDOCO","INDOFARM","INDORAMA","INDOSTAR","INDOTECH","INDOTHAI","INDOUS","INDOWIND","INDRAMEDCO","INDSWFTLAB","INDTERRAIN","INDUSINDBK","INDUSTOWER","INFIBEAM","INFOBEAN","INFOMEDIA","INFY","INGERRAND","INNOVACAP","INNOVANA","INOXGREEN","INOXINDIA","INOXWIND","INSECTICID","INSPIRISYS","INTELLECT","INTENTECH","INTERARCH","INTLCONV","INVENTURE","IOB","IOC","IOLCP","IONEXCHANG","IPCALAB","IPL","IRB","IRCON","IRCTC","IREDA","IRFC","IRIS","IRISDOREME","IRMENERGY","ISFT","ISGEC","ISHANCH","ITC","ITCHOTELS","ITDC","ITI","IVALUE","IVC","IVP","IXIGO","IZMO","J&KBANK","JAGRAN","JAGSNPHARM","JAIBALAJI","JAICORPLTD","JAINREC","JAIPURKURT","JAMNAAUTO","JARO","JASH","JAYAGROGN","JAYBARMARU","JAYNECOIND","JAYSREETEA","JBCHEPHARM","JBMA","JCHAC","JETFREIGHT","JGCHEM","JHS","JINDALPHOT","JINDALPOLY","JINDALSAW","JINDALSTEL","JINDRILL","JINDWORLD","JIOFIN","JISLDVREQS","JISLJALEQS","JITFINFRA","JKCEMENT","JKIL","JKIPL","JKLAKSHMI","JKPAPER","JKTYRE","JLHL","JMA","JMFINANCIL","JNKINDIA","JOCIL","JPASSOCIAT","JPOLYINVST","JPPOWER","JSFB","JSL","JSLL","JSWCEMENT","JSWENERGY","JSWHL","JSWINFRA","JSWSTEEL","JTEKTINDIA","JTLIND","JUBLCPL","JUBLFOOD","JUBLINGREA","JUBLPHARMA","JUNIPER","JUSTDIAL","JWL","JYOTHYLAB","JYOTICNC","JYOTISTRUC","KABRAEXTRU","KAJARIACER","KAKATCEM","KALAMANDIR","KALPATARU","KALYANI","KALYANIFRG","KALYANKJIL","KAMATHOTEL","KAMDHENU","KAMOPAINTS","KANANIIND","KANORICHEM","KANPRPLA","KANSAINER","KAPSTON","KARMAENG","KARURVYSYA","KAUSHALYA","KAVDEFENCE","KAYA","KAYNES","KCP","KCPSUGIND","KDDL","KEC","KECL","KEEPLEARN","KEI","KELLTONTEC","KERNEX","KESORAMIND","KEYFINSERV","KFINTECH","KHADIM","KHAICHEM","KHAITANLTD","KHANDSE","KICL","KILITCH","KIMS","KINGFA","KIOCL","KIRIINDUS","KIRLOSBROS","KIRLOSENG","KIRLOSIND","KIRLPNU","KITEX","KKCL","KMEW","KMSUGAR","KNRCON","KOHINOOR","KOKUYOCMLN","KOLTEPATIL","KOPRAN","KOTAKBANK","KOTARISUG","KOTHARIPET","KOTHARIPRO","KPEL","KPIGREEN","KPIL","KPITTECH","KPRMILL","KRBL","KREBSBIO","KRIDHANINF","KRISHANA","KRISHIVAL","KRITI","KRITIKA","KRITINUT","KRN","KRONOX","KROSS","KRSNAA","KRYSTAL","KSB","KSCL","KSHITIJPOL","KSL","KSOLVES","KTKBANK","KUANTUM","LAGNAM","LAKPRE","LAL","LALPATHLAB","LAMBODHARA","LANCORHOL","LANDMARK","LAOPALA","LASA","LATENTVIEW","LATTEYS","LAURUSLABS","LAXMICOT","LAXMIDENTL","LAXMIINDIA","LCCINFOTEC","LEMONTREE","LEXUS","LFIC","LGBBROSLTD","LGEINDIA","LGHL","LIBAS","LIBERTSHOE","LICHSGFIN","LICI","LIKHITHA","LINC","LINCOLN","LINDEINDIA","LLOYDSENGG","LLOYDSENT","LLOYDSME","LMW","LODHA","LOKESHMACH","LORDSCHLO","LOTUSDEV","LOTUSEYE","LOVABLE","LOYALTEX","LPDC","LT","LTF","LTFOODS","LTIM","LTTS","LUMAXIND","LUMAXTECH","LUPIN","LUXIND","LXCHEM","LYKALABS","LYPSAGEMS","M&M","M&MFIN","MAANALU","MACPOWER","MADHAV","MADHUCON","MADRASFERT","MAGADSUGAR","MAGNUM","MAHABANK","MAHAPEXLTD","MAHASTEEL","MAHEPC","MAHESHWARI","MAHLIFE","MAHLOG","MAHSCOOTER","MAHSEAMLES","MAITHANALL","MALLCOM","MALUPAPER","MAMATA","MANAKALUCO","MANAKCOAT","MANAKSIA","MANAKSTEEL","MANALIPETC","MANAPPURAM","MANBA","MANCREDIT","MANGALAM","MANGLMCEM","MANINDS","MANINFRA","MANKIND","MANOMAY","MANORAMA","MANORG","MANUGRAPH","MANYAVAR","MAPMYINDIA","MARALOVER","MARATHON","MARICO","MARINE","MARKOLINES","MARKSANS","MARSHALL","MARUTI","MASFIN","MASKINVEST","MASTEK","MASTERTR","MATRIMONY","MAWANASUG","MAXESTATES","MAXHEALTH","MAXIND","MAYURUNIQ","MAZDA","MAZDOCK","MBAPL","MBEL","MBLINFRA","MCL","MCLEODRUSS","MCLOUD","MCX","MEDANTA","MEDIASSIST","MEDICAMEQ","MEDICO","MEDPLUS","MEGASOFT","MEGASTAR","MEIL","MENONBE","MEP","METROBRAND","METROPOLIS","MFML","MFSL","MGEL","MGL","MHLXMIRU","MHRIL","MICEL","MIDHANI","MIDWESTLTD","MINDACORP","MINDTECK","MIRCELECTR","MIRZAINT","MITCON","MITTAL","MKPL","MMFL","MMP","MMTC","MOBIKWIK","MODIRUBBER","MODISONLTD","MODTHREAD","MOHITIND","MOIL","MOKSH","MOL","MOLDTECH","MOLDTKPAC","MONARCH","MONEYBOXX","MONTECARLO","MORARJEE","MOREPENLAB","MOSCHIP","MOTHERSON","MOTILALOFS","MOTISONS","MOTOGENFIN","MPHASIS","MPSLTD","MRF","MRPL","MSPL","MSTCLTD","MSUMI","MTARTECH","MTEDUCARE","MTNL","MUFIN","MUFTI","MUKANDLTD","MUKKA","MUKTAARTS","MUNJALAU","MUNJALSHOW","MURUDCERA","MUTHOOTCAP","MUTHOOTFIN","MUTHOOTMF","MVGJL","MWL","NACLIND","NAGAFERT","NAGREEKCAP","NAGREEKEXP","NAHARCAP","NAHARINDUS","NAHARPOLY","NAHARSPING","NAM-INDIA","NARMADA","NATCAPSUQ","NATCOPHARM","NATHBIOGEN","NATIONALUM","NAUKRI","NAVA","NAVINFLUOR","NAVKARCORP","NAVKARURB","NAVNETEDUL","NAZARA","NBCC","NBIFIN","NCC","NCLIND","NDGL","NDL","NDLVENTURE","NDRAUTO","NDTV","NECCLTD","NECLIFE","NELCAST","NELCO","NEOGEN","NESCO","NESTLEIND","NETWEB","NETWORK18","NEULANDLAB","NEWGEN","NEXTMEDIA","NFL","NGIL","NGLFINE","NH","NHPC","NIACL","NIBE","NIBL","NIITLTD","NIITMTS","NILAINFRA","NILASPACES","NILKAMAL","NINSYS","NIPPOBATRY","NIRAJ","NIRAJISPAT","NITCO","NITINSPIN","NITIRAJ","NIVABUPA","NKIND","NLCINDIA","NMDC","NOCIL","NOIDATOLL","NORBTEAEXP","NORTHARC","NOVAAGRI","NPST","NRAIL","NRBBEARING","NRL","NSIL","NSLNISP","NTPC","NTPCGREEN","NUCLEUS","NURECA","NUVAMA","NUVOCO","NYKAA","OAL","OBCL","OBEROIRLTY","OCCLLTD","ODIGMA","OFSS","OIL","OILCOUNTUB","OLAELEC","OLECTRA","OMAXAUTO","OMAXE","OMFREIGHT","OMINFRAL","OMKARCHEM","ONELIFECAP","ONEPOINT","ONESOURCE","ONGC","ONMOBILE","ONWARDTEC","OPTIEMUS","ORBTEXP","ORCHASP","ORCHPHARMA","ORICONENT","ORIENTALTL","ORIENTBELL","ORIENTCEM","ORIENTCER","ORIENTELEC","ORIENTHOT","ORIENTLTD","ORIENTPPR","ORIENTTECH","ORISSAMINE","ORTEL","ORTINGLOBE","OSIAHYPER","OSWALAGRO","OSWALGREEN","OSWALPUMPS","OSWALSEEDS","PACEDIGITK","PAGEIND","PAISALO","PAKKA","PALASHSECU","PALREDTEC","PANACEABIO","PANACHE","PANAMAPET","PANSARI","PAR","PARACABLES","PARADEEP","PARAGMILK","PARAS","PARASPETRO","PARKHOTELS","PARSVNATH","PASHUPATI","PASUPTAC","PATANJALI","PATELENG","PATELRMART","PATINTLOG","PAVNAIND","PAYTM","PCBL","PCJEWELLER","PDMJEPAPER","PDSL","PEARLPOLY","PENIND","PENINLAND","PERSISTENT","PETRONET","PFC","PFIZER","PFOCUS","PFS","PGEL","PGHH","PGHL","PGIL","PHOENIXLTD","PICCADIL","PIDILITIND","PIGL","PIIND","PILANIINVS","PILITA","PIONEEREMB","PITTIENG","PIXTRANS","PKTEA","PLASTIBLEN","PLATIND","PLAZACABLE","PNB","PNBGILTS","PNBHOUSING","PNC","PNCINFRA","PNGJL","POCL","PODDARMENT","POKARNA","POLICYBZR","POLYCAB","POLYMED","POLYPLEX","PONNIERODE","POONAWALLA","POWERGRID","POWERINDIA","POWERMECH","PPAP","PPL","PPLPHARMA","PRABHA","PRAENG","PRAJIND","PRAKASH","PRAKASHSTL","PRAXIS","PRECAM","PRECOT","PRECWIRE","PREMEXPLN","PREMIER","PREMIERENE","PREMIERPOL","PRESTIGE","PRICOLLTD","PRIMESECU","PRIMO","PRINCEPIPE","PRITI","PRITIKAUTO","PRIVISCL","PROSTARM","PROTEAN","PROZONER","PRSMJOHNSN","PRUDENT","PRUDMOULI","PSB","PSPPROJECT","PTC","PTCIL","PTL","PUNJABCHEM","PURVA","PVP","PVRINOX","PVSL","PYRAMID","QPOWER","QUADFUTURE","QUESS","QUICKHEAL","QUINTEGRA","RACE","RACLGEAR","RADAAN","RADHIKAJWE","RADIANTCMS","RADICO","RADIOCITY","RAILTEL","RAIN","RAINBOW","RAJESHEXPO","RAJMET","RAJOOENG","RAJRATAN","RAJRILTD","RAJSREESUG","RAJTV","RAJVIR","RALLIS","RAMANEWS","RAMAPHO","RAMASTEEL","RAMCOCEM","RAMCOIND","RAMCOSYS","RAMKY","RAMRAT","RANASUG","RANEHOLDIN","RATEGAIN","RATNAMANI","RATNAVEER","RAYMOND","RAYMONDLSL","RAYMONDREL","RBA","RBLBANK","RBZJEWEL","RCF","RCOM","RECLTD","REDINGTON","REDTAPE","REFEX","REGAAL","REGENCERAM","RELAXO","RELCHEMQ","RELIABLE","RELIANCE","RELIGARE","RELINFRA","RELTD","REMSONSIND","RENUKA","REPCOHOME","REPL","REPRO","RESPONIND","RETAIL","RGL","RHETAN","RHFL","RHIM","RHL","RICOAUTO","RIIL","RISHABH","RITCO","RITES","RKDL","RKEC","RKFORGE","RKSWAMY","RMDRIP","RML","RNBDENIMS","ROHLTD","ROLEXRINGS","ROLLT","ROLTA","ROML","ROSSARI","ROSSELLIND","ROSSTECH","ROTO","ROUTE","RPEL","RPGLIFE","RPOWER","RPPINFRA","RPPL","RPSGVENT","RPTECH","RRKABEL","RSSOFTWARE","RSWM","RSYSTEMS","RTNINDIA","RTNPOWER","RUBFILA","RUBICON","RUBYMILLS","RUCHINFRA","RUCHIRA","RUPA","RUSHIL","RUSTOMJEE","RVHL","RVNL","RVTH","S&SPOWER","SAATVIKGL","SABEVENTS","SABTNL","SADBHAV","SADBHIN","SADHNANIQ","SAFARI","SAGARDEEP","SAGCEM","SAGILITY","SAHYADRI","SAIL","SAILIFE","SAKAR","SAKHTISUG","SAKSOFT","SAKUMA","SALASAR","SALONA","SALSTEEL","SALZERELEC","SAMBHAAV","SAMBHV","SAMHI","SAMMAANCAP","SAMPANN","SANATHAN","SANCO","SANDESH","SANDHAR","SANDUMA","SANGAMIND","SANGHIIND","SANGHVIMOV","SANGINITA","SANOFI","SANOFICONR","SANSERA","SANSTAR","SANWARIA","SAPPHIRE","SARDAEN","SAREGAMA","SARLAPOLY","SARVESHWAR","SASKEN","SASTASUNDR","SATIA","SATIN","SAURASHCEM","SBC","SBCL","SBFC","SBGLP","SBICARD","SBILIFE","SBIN","SCHAEFFLER","SCHAND","SCHNEIDER","SCI","SCILAL","SCODATUBES","SCPL","SDBL","SEAMECLTD","SECMARK","SECURKLOUD","SEJALLTD","SELMC","SEMAC","SENCO","SENORES","SEPC","SEQUENT","SERVOTECH","SESHAPAPER","SETCO","SETUINFRA","SEYAIND","SFL","SGFIN","SGIL","SGL","SGLTL","SGMART","SHAH","SHAHALLOYS","SHAILY","SHAKTIPUMP","SHALBY","SHALPAINTS","SHANKARA","SHANTI","SHANTIGEAR","SHANTIGOLD","SHARDACROP","SHARDAMOTR","SHAREINDIA","SHEKHAWATI","SHEMAROO","SHILPAMED","SHIVALIK","SHIVAMAUTO","SHIVAMILLS","SHIVATEX","SHK","SHOPERSTOP","SHRADHA","SHREDIGCEM","SHREECEM","SHREEJISPG","SHREEPUSHK","SHREERAMA","SHRENIK","SHREYANIND","SHRINGARMS","SHRIPISTON","SHRIRAMFIN","SHRIRAMPPS","SHYAMCENT","SHYAMMETL","SHYAMTEL","SICALLOG","SIEMENS","SIGACHI","SIGIND","SIGMA","SIGNATURE","SIGNPOST","SIKKO","SIL","SILGO","SILINV","SILLYMONKS","SILVERTUC","SIMBHALS","SIMPLEXINF","SINCLAIR","SINDHUTRAD","SINTERCOM","SIRCA","SIS","SITINET","SIYSIL","SJS","SJVN","SKFINDIA","SKIL","SKIPPER","SKMEGGPROD","SKYGOLD","SMARTLINK","SMARTWORKS","SMCGLOBAL","SMLISUZU","SMLT","SMSLIFE","SMSPHARMA","SNOWMAN","SOBHA","SOFTTECH","SOLARA","SOLARINDS","SOLARWORLD","SOLEX","SOMANYCERA","SOMATEX","SOMICONVEY","SONACOMS","SONAMLTD","SONATSOFTW","SOTL","SOUTHBANK","SOUTHWEST","SPAL","SPANDANA","SPARC","SPCENET","SPECIALITY","SPECTRUM","SPENCERS","SPIC","SPLIL","SPLPETRO","SPMLINFRA","SPORTKING","SRD","SREEL","SRF","SRGHFL","SRHHYPOLTD","SRM","SRPL","SSDL","SSWL","STALLION","STANLEY","STAR","STARCEMENT","STARHEALTH","STARPAPER","STARTECK","STCINDIA","STEELCAS","STEELCITY","STEELXIND","STEL","STERTOOLS","STLNETWORK","STLTECH","STOVEKRAFT","STYL","STYLAMIND","STYLEBAAZA","STYRENIX","SUBEXLTD","SUBROS","SUDARSCHEM","SUKHJITS","SULA","SUMEETINDS","SUMICHEM","SUMIT","SUMMITSEC","SUNCLAY","SUNDARAM","SUNDARMFIN","SUNDRMBRAK","SUNDRMFAST","SUNDROP","SUNFLAG","SUNPHARMA","SUNTECK","SUNTV","SUPERHOUSE","SUPERSPIN","SUPRAJIT","SUPREME","SUPREMEENG","SUPREMEIND","SUPREMEINF","SUPRIYA","SURAJEST","SURAJLTD","SURAKSHA","SURANASOL","SURANAT&P","SURYALAXMI","SURYAROSNI","SURYODAY","SUTLEJTEX","SUULD","SUVEN","SUVIDHAA","SUYOG","SUZLON","SVLL","SVPGLOB","SWANCORP","SWANDEF","SWARAJENG","SWELECTES","SWIGGY","SWSOLAR","SYMPHONY","SYNCOMF","SYNGENE","SYRMA","SYSTMTXC","TAINWALCHM","TAJGVK","TAKE","TALBROAUTO","TANLA","TARACHAND","TARAPUR","TARC","TARIL","TARMAT","TARSONS","TASTYBITE","TATACAP","TATACHEM","TATACOMM","TATACONSUM","TATAELXSI","TATAINVEST","TATAPOWER","TATASTEEL","TATATECH","TATVA","TBOTEK","TBZ","TCI","TCIEXP","TCIFINANCE","TCPLPACK","TCS","TDPOWERSYS","TEAMGTY","TEAMLEASE","TECHM","TECHNOE","TECILCHEM","TEGA","TEJASNET","TEMBO","TERASOFT","TEXINFRA","TEXMOPIPES","TEXRAIL","TFCILTD","TFL","TGBHOTELS","THANGAMAYL","THEINVEST","THEJO","THELEELA","THEMISMED","THERMAX","THOMASCOOK","THOMASCOTT","THYROCARE","TI","TICL","TIGERLOGS","TIIL","TIINDIA","TIJARIA","TIL","TIMETECHNO","TIMKEN","TINNARUBR","TIPSFILMS","TIPSMUSIC","TIRUMALCHM","TIRUPATIFL","TITAGARH","TITAN","TMB","TMPV","TNPETRO","TNPL","TNTELE","TOKYOPLAST","TOLINS","TORNTPHARM","TORNTPOWER","TOTAL","TOUCHWOOD","TPHQ","TPLPLASTEH","TRACXN","TRANSRAILL","TRANSWORLD","TRAVELFOOD","TREEHOUSE","TREJHARA","TREL","TRENT","TRF","TRIDENT","TRIGYN","TRITURBINE","TRIVENI","TRU","TRUALT","TSFINV","TTKHLTCARE","TTKPRESTIG","TTL","TTML","TVSELECT","TVSHLTD","TVSMOTOR","TVSSCS","TVSSRICHAK","TVTODAY","TVVISION","UBL","UCAL","UCOBANK","UDS","UEL","UFBL","UFLEX","UFO","UGARSUGAR","UGROCAP","UJJIVANSFB","ULTRACEMCO","UMAEXPORTS","UMESLTD","UMIYA-MRO","UNICHEMLAB","UNIDT","UNIECOM","UNIENTER","UNIINFO","UNIMECH","UNIONBANK","UNIPARTS","UNITDSPR","UNITECH","UNITEDPOLY","UNITEDTEA","UNIVAFOODS","UNIVASTU","UNIVCABLES","UNIVPHOTO","UNOMINDA","UPL","URAVIDEF","URBANCO","URJA","USHAMART","USK","UTIAMC","UTKARSHBNK","UTTAMSUGAR","UYFINCORP","V2RETAIL","VADILALIND","VAIBHAVGBL","VAISHALI","VAKRANGEE","VALIANTLAB","VALIANTORG","VARDHACRLC","VARDMNPOLY","VARROC","VASCONEQ","VASWANI","VBL","VCL","VEDL","VEEDOL","VENKEYS","VENTIVE","VENUSPIPES","VENUSREM","VERANDA","VERTOZ","VESUVIUS","VETO","VGL","VGUARD","VHL","VHLTD","VIDHIING","VIJAYA","VIJIFIN","VIKASECO","VIKASLIFE","VIKRAMSOLR","VIKRAN","VIMTALABS","VINATIORGA","VINCOFE","VINDHYATEL","VINEETLAB","VINNY","VINYLINDIA","VIPCLOTHNG","VIPIND","VIPULLTD","VIRINCHI","VISAKAIND","VISASTEEL","VISHNU","VISHWARAJ","VIVIDHA","VLEGOV","VLSFINANCE","VMART","VMM","VMSTMT","VOLTAMP","VOLTAS","VPRPL","VRAJ","VRLLOG","VSSL","VSTIND","VSTL","VSTTILLERS","VTL","WAAREEENER","WAAREEINDO","WAAREERTL","WABAG","WALCHANNAG","WANBURY","WCIL","WEALTH","WEBELSOLAR","WEIZMANIND","WEL","WELCORP","WELENT","WELINV","WELSPUNLIV","WENDT","WESTLIFE","WEWIN","WEWORK","WHEELS","WHIRLPOOL","WILLAMAGOR","WINDLAS","WINDMACHIN","WINSOME","WIPL","WIPRO","WOCKPHARMA","WONDERLA","WORTHPERI","WSI","WSTCSTPAPR","XCHANGING","XELPMOC","XPROINDIA","XTGLOBAL","YAARI","YASHO","YATHARTH","YATRA","YESBANK","YUKEN","ZAGGLE","ZEEL","ZEELEARN","ZEEMEDIA","ZENITHEXPO","ZENITHSTL","ZENSARTECH","ZENTEC","ZFCVINDIA","ZIMLAB","ZODIAC","ZODIACLOTH","ZOTA","ZUARI","ZUARIIND","ZYDUSLIFE","ZYDUSWELL"
]

PATTERN_DATA = {"Inverse Head & Shoulders": {"type": "Bullish", "success": 89}, "Double Bottom": {"type": "Bullish", "success": 88}, "Bull Flag": {"type": "Bullish", "success": 85}, "Head & Shoulders Top": {"type": "Bearish", "success": 81}}

def calculate_support_resistance(df, window=20):
    try:
        df = df.copy()
        support = df['Low'].rolling(window=window).min().iloc[-1]
        resistance = df['High'].rolling(window=window).max().iloc[-1]
        return support, resistance
    except:
        return 0, 0

def fibonacci_levels(df):
    try:
        high, low = df['High'].max(), df['Low'].min()
        diff = high - low
        return {'0%': high, '23.6%': high - 0.236 * diff, '38.2%': high - 0.382 * diff, '50%': high - 0.5 * diff, '61.8%': high - 0.618 * diff, '100%': low}
    except:
        return {'0%': 0, '23.6%': 0, '38.2%': 0, '50%': 0, '61.8%': 0, '100%': 0}

def detect_patterns(df):
    try:
        patterns = []
        if len(df) < 20:
            return patterns
        close = df['Close'].values
        if len(close) >= 20:
            window1, window2 = close[-20:-10], close[-10:]
            if len(window1) > 0 and len(window2) > 0:
                left_min, right_min = window1.min(), window2.min()
                if left_min > 0 and abs(left_min - right_min) / left_min < 0.03:
                    patterns.append("Double Bottom")
        return patterns if patterns else ["No Strong Pattern"]
    except:
        return ["No Strong Pattern"]

def calculate_macd(df):
    try:
        df = df.copy()
        exp1, exp2 = df['Close'].ewm(span=12).mean(), df['Close'].ewm(span=26).mean()
        df['MACD'] = exp1 - exp2
        df['Signal'] = df['MACD'].ewm(span=9).mean()
        df['MACD_Hist'] = df['MACD'] - df['Signal']
        return df
    except:
        df['MACD'] = df['Signal'] = df['MACD_Hist'] = 0
        return df

def calculate_bollinger_bands(df, window=20):
    try:
        df = df.copy()
        df['BB_Middle'] = df['Close'].rolling(window).mean()
        bb_std = df['Close'].rolling(window).std()
        df['BB_Upper'] = df['BB_Middle'] + (bb_std * 2)
        df['BB_Lower'] = df['BB_Middle'] - (bb_std * 2)
        return df
    except:
        df['BB_Middle'] = df['BB_Upper'] = df['BB_Lower'] = df['Close']
        return df

def calculate_adx(df, window=14):
    try:
        df = df.copy()
        df['H-L'] = df['High'] - df['Low']
        df['H-PC'] = abs(df['High'] - df['Close'].shift(1))
        df['L-PC'] = abs(df['Low'] - df['Close'].shift(1))
        df['TR'] = df[['H-L', 'H-PC', 'L-PC']].max(axis=1)
        df['+DM'] = np.where((df['High'] - df['High'].shift(1)) > (df['Low'].shift(1) - df['Low']), np.maximum(df['High'] - df['High'].shift(1), 0), 0)
        df['-DM'] = np.where((df['Low'].shift(1) - df['Low']) > (df['High'] - df['High'].shift(1)), np.maximum(df['Low'].shift(1) - df['Low'], 0), 0)
        tr_smooth = df['TR'].rolling(window).mean().replace(0, 1e-10)
        plus_dm_smooth = df['+DM'].rolling(window).mean()
        minus_dm_smooth = df['-DM'].rolling(window).mean()
        df['+DI'] = 100 * (plus_dm_smooth / tr_smooth)
        df['-DI'] = 100 * (minus_dm_smooth / tr_smooth)
        dx = 100 * (abs(df['+DI'] - df['-DI']) / (df['+DI'] + df['-DI']).replace(0, 1e-10))
        df['ADX'] = dx.rolling(window).mean()
        return df
    except:
        df['ADX'] = df['+DI'] = df['-DI'] = 0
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
        if asset_type == "Stocks":
            yf_symbol = symbol + ".NS"
        elif asset_type == "Crypto":
            yf_symbol = symbol if "-" in symbol else symbol + "-USD"
        elif asset_type == "Forex":
            yf_symbol = symbol + "=X" if not symbol.endswith("=X") else symbol
        else:
            yf_symbol = symbol
        data = yf.download(yf_symbol, period=f"{days}d", interval="1d", progress=False)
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

# Market-specific analysis functions
def stock_specific_analysis(df, symbol):
    metrics = {}
    try:
        ticker = yf.Ticker(symbol + ".NS")
        info = ticker.info
        metrics['P/E Ratio'] = info.get('trailingPE', 'N/A')
        metrics['Market Cap'] = f"₹{info.get('marketCap', 0)/10000000:.2f} Cr" if info.get('marketCap') else 'N/A'
        metrics['Dividend Yield'] = f"{info.get('dividendYield', 0)*100:.2f}%" if info.get('dividendYield') else 'N/A'
        metrics['52W High'] = info.get('fiftyTwoWeekHigh', 'N/A')
        metrics['52W Low'] = info.get('fiftyTwoWeekLow', 'N/A')
        
        # Volume analysis
        avg_vol = df['Volume'].mean()
        current_vol = df['Volume'].iloc[-1]
        metrics['Volume Status'] = "High" if current_vol > avg_vol * 1.5 else "Normal"
        
        # Gap analysis
        if len(df) > 1:
            gap = ((df['Open'].iloc[-1] - df['Close'].iloc[-2]) / df['Close'].iloc[-2]) * 100
            metrics['Gap'] = f"{gap:.2f}%"
    except:
        pass
    return metrics

def crypto_specific_analysis(df, symbol):
    metrics = {}
    try:
        # 24/7 market - volatility analysis
        volatility = df['Close'].pct_change().std() * np.sqrt(365) * 100
        metrics['Annual Volatility'] = f"{volatility:.2f}%"
        
        # Price momentum
        price_change_7d = ((df['Close'].iloc[-1] - df['Close'].iloc[-7]) / df['Close'].iloc[-7]) * 100 if len(df) > 7 else 0
        price_change_30d = ((df['Close'].iloc[-1] - df['Close'].iloc[-30]) / df['Close'].iloc[-30]) * 100 if len(df) > 30 else 0
        metrics['7D Change'] = f"{price_change_7d:.2f}%"
        metrics['30D Change'] = f"{price_change_30d:.2f}%"
        
        # Volume trend
        recent_vol = df['Volume'].tail(7).mean()
        older_vol = df['Volume'].tail(30).head(23).mean()
        metrics['Volume Trend'] = "Increasing" if recent_vol > older_vol else "Decreasing"
        
        # Market sentiment (simplified)
        rsi = df['RSI'].iloc[-1]
        if rsi < 30:
            metrics['Sentiment'] = "Extreme Fear"
        elif rsi < 45:
            metrics['Sentiment'] = "Fear"
        elif rsi < 55:
            metrics['Sentiment'] = "Neutral"
        elif rsi < 70:
            metrics['Sentiment'] = "Greed"
        else:
            metrics['Sentiment'] = "Extreme Greed"
    except:
        pass
    return metrics

def forex_specific_analysis(df, symbol):
    metrics = {}
    try:
        # Trend strength
        sma_20 = df['SMA_20'].iloc[-1]
        sma_50 = df['SMA_50'].iloc[-1]
        current_price = df['Close'].iloc[-1]
        
        if current_price > sma_20 > sma_50:
            metrics['Trend'] = "Strong Uptrend"
        elif current_price < sma_20 < sma_50:
            metrics['Trend'] = "Strong Downtrend"
        else:
            metrics['Trend'] = "Sideways"
        
        # Daily range
        daily_range = ((df['High'].iloc[-1] - df['Low'].iloc[-1]) / df['Low'].iloc[-1]) * 100
        avg_range = ((df['High'] - df['Low']) / df['Low'] * 100).mean()
        metrics['Daily Range'] = f"{daily_range:.2f}%"
        metrics['Avg Range'] = f"{avg_range:.2f}%"
        
        # Session analysis (simplified)
        hour = datetime.now(INDIAN_TZ).hour
        if 5 <= hour < 14:
            metrics['Active Session'] = "Asian/European"
        elif 14 <= hour < 22:
            metrics['Active Session'] = "European/US"
        else:
            metrics['Active Session'] = "Asian"
        
        # Correlation hint
        if 'USD' in symbol:
            metrics['Note'] = "USD strength impacts this pair"
    except:
        pass
    return metrics

def commodity_specific_analysis(df, symbol):
    metrics = {}
    try:
        # Trend analysis
        price_change_30d = ((df['Close'].iloc[-1] - df['Close'].iloc[-30]) / df['Close'].iloc[-30]) * 100 if len(df) > 30 else 0
        price_change_90d = ((df['Close'].iloc[-1] - df['Close'].iloc[-90]) / df['Close'].iloc[-90]) * 100 if len(df) > 90 else 0
        metrics['30D Change'] = f"{price_change_30d:.2f}%"
        metrics['90D Change'] = f"{price_change_90d:.2f}%"
        
        # Volatility
        volatility = df['Close'].pct_change().std() * np.sqrt(252) * 100
        metrics['Volatility'] = f"{volatility:.2f}%"
        
        # Support/Resistance strength
        support, resistance = calculate_support_resistance(df)
        current_price = df['Close'].iloc[-1]
        distance_to_support = ((current_price - support) / support) * 100
        distance_to_resistance = ((resistance - current_price) / current_price) * 100
        metrics['Distance to Support'] = f"{distance_to_support:.2f}%"
        metrics['Distance to Resistance'] = f"{distance_to_resistance:.2f}%"
        
        # Seasonality hint
        month = datetime.now().month
        if symbol == "GC=F":  # Gold
            if month in [8, 9, 10, 11]:
                metrics['Seasonal Note'] = "Festive season - typically bullish"
        
    except:
        pass
    return metrics

def calculate_entry_exit_prices(df, overall_signal):
    try:
        current_price = df['Close'].iloc[-1]
        support, resistance = calculate_support_resistance(df)
        atr = (df['High'] - df['Low']).tail(14).mean()
        
        if 'BUY' in overall_signal:
            entry_price = current_price * 0.98
            exit_price = resistance if resistance > current_price else current_price * 1.05
            stop_loss = support if support < current_price else current_price * 0.95
        elif 'SELL' in overall_signal:
            entry_price = current_price * 1.02
            exit_price = support if support < current_price else current_price * 0.95
            stop_loss = resistance if resistance > current_price else current_price * 1.05
        else:
            entry_price = current_price
            exit_price = current_price
            stop_loss = current_price * 0.97
        
        return entry_price, exit_price, stop_loss
    except:
        current_price = df['Close'].iloc[-1]
        return current_price, current_price * 1.05, current_price * 0.95

def generate_market_specific_signals(df, market_type, market_metrics):
    try:
        signals = []
        confidence = 0
        current_price = df['Close'].iloc[-1]
        rsi = df['RSI'].iloc[-1]
        
        # Base technical signals
        support, resistance = calculate_support_resistance(df)
        if current_price < support * 0.98:
            signals.append("Price below support → Bullish")
            confidence += 20
        elif current_price > resistance * 1.02:
            signals.append("Price above resistance → Bearish")
            confidence += 20
        
        if rsi < 30:
            signals.append("RSI Oversold → Bullish")
            confidence += 25
        elif rsi > 70:
            signals.append("RSI Overbought → Bearish")
            confidence += 25
        
        if df['MACD'].iloc[-1] > df['Signal'].iloc[-1]:
            signals.append("MACD Bullish")
            confidence += 20
        else:
            signals.append("MACD Bearish")
            confidence += 20
        
        # Market-specific signals
        if market_type == "Stocks":
            if market_metrics.get('Volume Status') == "High":
                signals.append("High Volume → Confirms Move")
                confidence += 15
            if market_metrics.get('Gap'):
                gap_val = float(market_metrics['Gap'].replace('%', ''))
                if abs(gap_val) > 2:
                    signals.append(f"Significant Gap: {gap_val:.1f}%")
                    confidence += 10
        
        elif market_type == "Crypto":
            sentiment = market_metrics.get('Sentiment', '')
            if sentiment in ["Extreme Fear", "Fear"]:
                signals.append(f"Sentiment: {sentiment} → Potential Buy")
                confidence += 15
            elif sentiment in ["Extreme Greed", "Greed"]:
                signals.append(f"Sentiment: {sentiment} → Caution")
                confidence += 15
            
            if market_metrics.get('Volume Trend') == "Increasing":
                signals.append("Volume Increasing → Momentum")
                confidence += 10
        
        elif market_type == "Forex":
            trend = market_metrics.get('Trend', '')
            if trend == "Strong Uptrend":
                signals.append("Strong Uptrend → Bullish")
                confidence += 15
            elif trend == "Strong Downtrend":
                signals.append("Strong Downtrend → Bearish")
                confidence += 15
        
        elif market_type == "Commodities":
            dist_support = market_metrics.get('Distance to Support', '0%')
            dist_resistance = market_metrics.get('Distance to Resistance', '0%')
            try:
                dist_s = float(dist_support.replace('%', ''))
                dist_r = float(dist_resistance.replace('%', ''))
                if dist_s < 2:
                    signals.append("Near Support → Potential Bounce")
                    confidence += 15
                elif dist_r < 2:
                    signals.append("Near Resistance → Potential Reversal")
                    confidence += 15
            except:
                pass
        
        confidence = min(confidence, 100)
        buy_signals = sum(1 for s in signals if "Bullish" in s or "Buy" in s or "Bounce" in s)
        sell_signals = sum(1 for s in signals if "Bearish" in s or "Caution" in s or "Reversal" in s)
        
        if confidence >= 80:
            overall = "🟢 STRONG BUY" if buy_signals > sell_signals else "🔴 STRONG SELL" if sell_signals > buy_signals else "⚪ HOLD"
        else:
            overall = "🟡 BUY" if buy_signals > sell_signals else "🟠 SELL" if sell_signals > buy_signals else "⚪ HOLD"
        
        return overall, confidence, signals
    except Exception as e:
        st.error(f"Error generating signals: {e}")
        return "⚪ HOLD", 0, ["Error calculating signals"]

def render_charts(df, symbol):
    # Price Chart
    fig = go.Figure()
    fig.add_trace(go.Candlestick(x=df.index, open=df['Open'], high=df['High'], low=df['Low'], close=df['Close'], name='Price'))
    fig.add_trace(go.Scatter(x=df.index, y=df['SMA_20'], line=dict(color='orange', width=1), name='SMA 20'))
    fig.add_trace(go.Scatter(x=df.index, y=df['SMA_50'], line=dict(color='purple', width=1), name='SMA 50'))
    support, resistance = calculate_support_resistance(df)
    fig.add_hline(y=support, line_dash="dot", line_color="green", annotation_text="Support")
    fig.add_hline(y=resistance, line_dash="dot", line_color="red", annotation_text="Resistance")
    fib_levels = fibonacci_levels(df)
    for level in ['38.2%', '61.8%']:
        fig.add_hline(y=fib_levels[level], line_dash="dash", line_color="blue", annotation_text=f"Fib {level}")
    fig.update_layout(height=500, title=f"{symbol} Technical Analysis", xaxis_rangeslider_visible=False)
    st.plotly_chart(fig, use_container_width=True)
    
    # RSI
    fig_rsi = go.Figure()
    fig_rsi.add_trace(go.Scatter(x=df.index, y=df['RSI'], name='RSI', line=dict(color='blue')))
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

# Main App
st.set_page_config(page_title="AlphaPredict Pro", layout="wide")
st.title("📈 AlphaPredict Pro - Market-Specific Analysis")

# Create tabs for different markets
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Stocks", "₿ Crypto", "💱 Forex", "🥇 Commodities", "⭐ Watchlist"])

# STOCKS TAB
with tab1:
    st.header("Stock Market Analysis (NSE)")
    
    # High Confidence Suggestions Box
    with st.expander("🎯 High Confidence Stocks (>70%)", expanded=True):
        if st.button("🔍 Scan for High Confidence Stocks", key="scan_stocks"):
            st.caption("Analyzing all stocks for high-confidence opportunities...")
            high_conf_stocks = []
            progress_bar = st.progress(0)
            nse_stocks = get_nse_stocks()
            
            for idx, stock in enumerate(nse_stocks):
                try:
                    df_temp = get_asset_data("Stocks", stock, 180)
                    if not df_temp.empty:
                        df_temp = add_technical_indicators(df_temp)
                        metrics_temp = stock_specific_analysis(df_temp, stock)
                        overall, confidence, signals = generate_market_specific_signals(df_temp, "Stocks", metrics_temp)
                        if confidence > 70:
                            high_conf_stocks.append({
                                'Stock': stock,
                                'Signal': overall,
                                'Confidence': f"{confidence}%",
                                'Price': f"₹{df_temp['Close'].iloc[-1]:.2f}"
                            })
                except:
                    pass
                progress_bar.progress((idx + 1) / len(nse_stocks))
            
            progress_bar.empty()
            
            if high_conf_stocks:
                st.success(f"✅ Found {len(high_conf_stocks)} high-confidence stocks")
                df_suggestions = pd.DataFrame(high_conf_stocks)
                st.dataframe(df_suggestions, use_container_width=True, hide_index=True)
            else:
                st.info("No stocks with confidence > 70% at the moment")
        else:
            st.info("👆 Click the button above to scan all stocks for high-confidence opportunities")
    
    st.divider()
    col1, col2 = st.columns([1, 3])
    with col1:
        nse_stocks = get_nse_stocks()
        stock_symbol = st.selectbox("Select Stock", nse_stocks, key="stock_select")
        stock_days = st.selectbox("Period", [90, 180, 365], index=1, key="stock_days")
    
    df_stock = get_asset_data("Stocks", stock_symbol, stock_days)
    if not df_stock.empty:
        df_stock = add_technical_indicators(df_stock)
        stock_metrics = stock_specific_analysis(df_stock, stock_symbol)
        
        st.subheader("📊 Stock Fundamentals")
        cols = st.columns(4)
        for i, (key, val) in enumerate(stock_metrics.items()):
            cols[i % 4].metric(key, val)
        
        overall, confidence, signals = generate_market_specific_signals(df_stock, "Stocks", stock_metrics)
        entry_price, exit_price, stop_loss = calculate_entry_exit_prices(df_stock, overall)
        
        st.subheader("🎯 Trading Signal")
        col1, col2 = st.columns(2)
        col1.metric("Recommendation", overall)
        col2.metric("Confidence", f"{confidence}%")
        
        st.subheader("💰 Price Targets")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Entry Price", f"₹{entry_price:.2f}")
        col2.metric("Exit Target", f"₹{exit_price:.2f}")
        col3.metric("Stop Loss", f"₹{stop_loss:.2f}")
        col4.metric("Current Price", f"₹{df_stock['Close'].iloc[-1]:.2f}")
        
        with st.expander("📋 Signal Details"):
            for sig in signals:
                st.write(f"• {sig}")
        
        st.subheader("📈 Technical Charts")
        render_charts(df_stock, stock_symbol)

# CRYPTO TAB
with tab2:
    st.header("Cryptocurrency Analysis")
    
    with st.expander("🎯 High Confidence Crypto (>70%)", expanded=True):
        if st.button("🔍 Scan for High Confidence Crypto", key="scan_crypto"):
            st.caption("Analyzing cryptocurrencies for high-confidence opportunities...")
            high_conf_crypto = []
            progress_bar = st.progress(0)
            crypto_list = ["BTC-USD", "ETH-USD", "XRP-USD", "SOL-USD", "ADA-USD", "DOGE-USD", "DOT-USD", "MATIC-USD"]
            
            for idx, crypto in enumerate(crypto_list):
                try:
                    df_temp = get_asset_data("Crypto", crypto, 180)
                    if not df_temp.empty:
                        df_temp = add_technical_indicators(df_temp)
                        metrics_temp = crypto_specific_analysis(df_temp, crypto)
                        overall, confidence, signals = generate_market_specific_signals(df_temp, "Crypto", metrics_temp)
                        if confidence > 70:
                            high_conf_crypto.append({
                                'Crypto': crypto,
                                'Signal': overall,
                                'Confidence': f"{confidence}%",
                                'Price': f"${df_temp['Close'].iloc[-1]:.2f}"
                            })
                except:
                    pass
                progress_bar.progress((idx + 1) / len(crypto_list))
            
            progress_bar.empty()
            
            if high_conf_crypto:
                st.success(f"✅ Found {len(high_conf_crypto)} high-confidence cryptocurrencies")
                df_suggestions = pd.DataFrame(high_conf_crypto)
                st.dataframe(df_suggestions, use_container_width=True, hide_index=True)
            else:
                st.info("No cryptocurrencies with confidence > 70% at the moment")
        else:
            st.info("👆 Click the button above to scan all cryptocurrencies for high-confidence opportunities")
    
    st.divider()
    col1, col2 = st.columns([1, 3])
    with col1:
        crypto_list = ["BTC-USD", "ETH-USD", "XRP-USD", "SOL-USD", "ADA-USD", "DOGE-USD", "DOT-USD", "MATIC-USD"]
        crypto_symbol = st.selectbox("Select Crypto", crypto_list, key="crypto_select")
        crypto_days = st.selectbox("Period", [90, 180, 365], index=1, key="crypto_days")
    
    df_crypto = get_asset_data("Crypto", crypto_symbol, crypto_days)
    if not df_crypto.empty:
        df_crypto = add_technical_indicators(df_crypto)
        crypto_metrics = crypto_specific_analysis(df_crypto, crypto_symbol)
        
        st.subheader("₿ Crypto Metrics")
        cols = st.columns(4)
        for i, (key, val) in enumerate(crypto_metrics.items()):
            cols[i % 4].metric(key, val)
        
        overall, confidence, signals = generate_market_specific_signals(df_crypto, "Crypto", crypto_metrics)
        entry_price, exit_price, stop_loss = calculate_entry_exit_prices(df_crypto, overall)
        
        st.subheader("🎯 Trading Signal")
        col1, col2 = st.columns(2)
        col1.metric("Recommendation", overall)
        col2.metric("Confidence", f"{confidence}%")
        
        st.subheader("💰 Price Targets")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Entry Price", f"${entry_price:.2f}")
        col2.metric("Exit Target", f"${exit_price:.2f}")
        col3.metric("Stop Loss", f"${stop_loss:.2f}")
        col4.metric("Current Price", f"${df_crypto['Close'].iloc[-1]:.2f}")
        
        with st.expander("📋 Signal Details"):
            for sig in signals:
                st.write(f"• {sig}")
        
        st.subheader("📈 Technical Charts")
        render_charts(df_crypto, crypto_symbol)

# FOREX TAB
with tab3:
    st.header("Forex Analysis")
    
    with st.expander("🎯 High Confidence Forex (>70%)", expanded=True):
        if st.button("🔍 Scan for High Confidence Forex", key="scan_forex"):
            st.caption("Analyzing forex pairs for high-confidence opportunities...")
            high_conf_forex = []
            progress_bar = st.progress(0)
            forex_list = ["USDINR=X", "EURUSD=X", "GBPUSD=X", "USDJPY=X", "AUDUSD=X", "USDCAD=X"]
            
            for idx, forex in enumerate(forex_list):
                try:
                    df_temp = get_asset_data("Forex", forex, 180)
                    if not df_temp.empty:
                        df_temp = add_technical_indicators(df_temp)
                        metrics_temp = forex_specific_analysis(df_temp, forex)
                        overall, confidence, signals = generate_market_specific_signals(df_temp, "Forex", metrics_temp)
                        if confidence > 70:
                            high_conf_forex.append({
                                'Pair': forex,
                                'Signal': overall,
                                'Confidence': f"{confidence}%",
                                'Price': f"{df_temp['Close'].iloc[-1]:.4f}"
                            })
                except:
                    pass
                progress_bar.progress((idx + 1) / len(forex_list))
            
            progress_bar.empty()
            
            if high_conf_forex:
                st.success(f"✅ Found {len(high_conf_forex)} high-confidence forex pairs")
                df_suggestions = pd.DataFrame(high_conf_forex)
                st.dataframe(df_suggestions, use_container_width=True, hide_index=True)
            else:
                st.info("No forex pairs with confidence > 70% at the moment")
        else:
            st.info("👆 Click the button above to scan all forex pairs for high-confidence opportunities")
    
    st.divider()
    col1, col2 = st.columns([1, 3])
    with col1:
        forex_list = ["USDINR=X", "EURUSD=X", "GBPUSD=X", "USDJPY=X", "AUDUSD=X", "USDCAD=X"]
        forex_symbol = st.selectbox("Select Pair", forex_list, key="forex_select")
        forex_days = st.selectbox("Period", [90, 180, 365], index=1, key="forex_days")
    
    df_forex = get_asset_data("Forex", forex_symbol, forex_days)
    if not df_forex.empty:
        df_forex = add_technical_indicators(df_forex)
        forex_metrics = forex_specific_analysis(df_forex, forex_symbol)
        
        st.subheader("💱 Forex Metrics")
        cols = st.columns(4)
        for i, (key, val) in enumerate(forex_metrics.items()):
            cols[i % 4].metric(key, val)
        
        overall, confidence, signals = generate_market_specific_signals(df_forex, "Forex", forex_metrics)
        entry_price, exit_price, stop_loss = calculate_entry_exit_prices(df_forex, overall)
        
        st.subheader("🎯 Trading Signal")
        col1, col2 = st.columns(2)
        col1.metric("Recommendation", overall)
        col2.metric("Confidence", f"{confidence}%")
        
        st.subheader("💰 Price Targets")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Entry Price", f"{entry_price:.4f}")
        col2.metric("Exit Target", f"{exit_price:.4f}")
        col3.metric("Stop Loss", f"{stop_loss:.4f}")
        col4.metric("Current Price", f"{df_forex['Close'].iloc[-1]:.4f}")
        
        with st.expander("📋 Signal Details"):
            for sig in signals:
                st.write(f"• {sig}")
        
        st.subheader("📈 Technical Charts")
        render_charts(df_forex, forex_symbol)

# COMMODITIES TAB
with tab4:
    st.header("Commodities Analysis")
    
    with st.expander("🎯 High Confidence Commodities (>70%)", expanded=True):
        if st.button("🔍 Scan for High Confidence Commodities", key="scan_commodities"):
            st.caption("Analyzing commodities for high-confidence opportunities...")
            high_conf_commodity = []
            progress_bar = st.progress(0)
            commodity_list = ["GC=F", "SI=F", "CL=F", "NG=F", "HG=F"]
            commodity_names = {"GC=F": "Gold", "SI=F": "Silver", "CL=F": "Crude Oil", "NG=F": "Natural Gas", "HG=F": "Copper"}
            
            for idx, commodity in enumerate(commodity_list):
                try:
                    df_temp = get_asset_data("Commodities", commodity, 180)
                    if not df_temp.empty:
                        df_temp = add_technical_indicators(df_temp)
                        metrics_temp = commodity_specific_analysis(df_temp, commodity)
                        overall, confidence, signals = generate_market_specific_signals(df_temp, "Commodities", metrics_temp)
                        if confidence > 70:
                            high_conf_commodity.append({
                                'Commodity': commodity_names.get(commodity, commodity),
                                'Signal': overall,
                                'Confidence': f"{confidence}%",
                                'Price': f"${df_temp['Close'].iloc[-1]:.2f}"
                            })
                except:
                    pass
                progress_bar.progress((idx + 1) / len(commodity_list))
            
            progress_bar.empty()
            
            if high_conf_commodity:
                st.success(f"✅ Found {len(high_conf_commodity)} high-confidence commodities")
                df_suggestions = pd.DataFrame(high_conf_commodity)
                st.dataframe(df_suggestions, use_container_width=True, hide_index=True)
            else:
                st.info("No commodities with confidence > 70% at the moment")
        else:
            st.info("👆 Click the button above to scan all commodities for high-confidence opportunities")
    
    st.divider()
    col1, col2 = st.columns([1, 3])
    with col1:
        commodity_list = ["GC=F", "SI=F", "CL=F", "NG=F", "HG=F"]
        commodity_names = {"GC=F": "Gold", "SI=F": "Silver", "CL=F": "Crude Oil", "NG=F": "Natural Gas", "HG=F": "Copper"}
        commodity_symbol = st.selectbox("Select Commodity", commodity_list, format_func=lambda x: commodity_names.get(x, x), key="commodity_select")
        commodity_days = st.selectbox("Period", [90, 180, 365], index=1, key="commodity_days")
    
    df_commodity = get_asset_data("Commodities", commodity_symbol, commodity_days)
    if not df_commodity.empty:
        df_commodity = add_technical_indicators(df_commodity)
        commodity_metrics = commodity_specific_analysis(df_commodity, commodity_symbol)
        
        st.subheader("🥇 Commodity Metrics")
        cols = st.columns(4)
        for i, (key, val) in enumerate(commodity_metrics.items()):
            cols[i % 4].metric(key, val)
        
        overall, confidence, signals = generate_market_specific_signals(df_commodity, "Commodities", commodity_metrics)
        entry_price, exit_price, stop_loss = calculate_entry_exit_prices(df_commodity, overall)
        
        st.subheader("🎯 Trading Signal")
        col1, col2 = st.columns(2)
        col1.metric("Recommendation", overall)
        col2.metric("Confidence", f"{confidence}%")
        
        st.subheader("💰 Price Targets")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Entry Price", f"${entry_price:.2f}")
        col2.metric("Exit Target", f"${exit_price:.2f}")
        col3.metric("Stop Loss", f"${stop_loss:.2f}")
        col4.metric("Current Price", f"${df_commodity['Close'].iloc[-1]:.2f}")
        
        with st.expander("📋 Signal Details"):
            for sig in signals:
                st.write(f"• {sig}")
        
        st.subheader("📈 Technical Charts")
        render_charts(df_commodity, commodity_symbol)

# WATCHLIST TAB
with tab5:
    st.header("⭐ Watchlist & Performance Tracker")
    
    watchlist_file = "watchlist_tracker.xlsx"
    
    # Load or create watchlist
    try:
        watchlist_df = pd.read_excel(watchlist_file)
    except:
        watchlist_df = pd.DataFrame(columns=['Symbol', 'Market_Type', 'Entry_Price', 'Exit_Price', 'Stop_Loss', 'Date_Added', 'Current_Price', 'Status', 'Accuracy'])
    
    st.subheader("➕ Add to Watchlist")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        market_type = st.selectbox("Market Type", ["Stocks", "Crypto", "Forex", "Commodities"], key="wl_market")
        symbol = st.text_input("Symbol", placeholder="e.g., RELIANCE, BTC-USD", key="wl_symbol")
    
    with col2:
        entry_price = st.number_input("Entry Price", min_value=0.0, step=0.01, key="wl_entry")
        exit_price = st.number_input("Exit Price", min_value=0.0, step=0.01, key="wl_exit")
    
    with col3:
        stop_loss = st.number_input("Stop Loss", min_value=0.0, step=0.01, key="wl_stop")
        if st.button("➕ Add to Watchlist", type="primary"):
            if symbol and entry_price > 0:
                new_entry = pd.DataFrame([{
                    'Symbol': symbol,
                    'Market_Type': market_type,
                    'Entry_Price': entry_price,
                    'Exit_Price': exit_price,
                    'Stop_Loss': stop_loss,
                    'Date_Added': datetime.now(INDIAN_TZ).strftime('%Y-%m-%d %H:%M:%S'),
                    'Current_Price': 0.0,
                    'Status': 'Active',
                    'Accuracy': 'Pending'
                }])
                watchlist_df = pd.concat([watchlist_df, new_entry], ignore_index=True)
                watchlist_df.to_excel(watchlist_file, index=False)
                st.success(f"✅ {symbol} added to watchlist!")
                st.rerun()
            else:
                st.error("❌ Please enter symbol and entry price")
    
    st.divider()
    st.subheader("🔄 Update Watchlist Prices")
    
    if st.button("🔄 Refresh All Prices", key="refresh_watchlist"):
        if not watchlist_df.empty:
            progress = st.progress(0)
            for idx, row in watchlist_df.iterrows():
                try:
                    df_temp = get_asset_data(row['Market_Type'], row['Symbol'], 30)
                    if not df_temp.empty:
                        current_price = df_temp['Close'].iloc[-1]
                        watchlist_df.at[idx, 'Current_Price'] = current_price
                        
                        # Calculate accuracy
                        if current_price >= row['Exit_Price']:
                            watchlist_df.at[idx, 'Status'] = 'Target Hit'
                            watchlist_df.at[idx, 'Accuracy'] = 'Accurate'
                        elif current_price <= row['Stop_Loss']:
                            watchlist_df.at[idx, 'Status'] = 'Stop Loss Hit'
                            watchlist_df.at[idx, 'Accuracy'] = 'Inaccurate'
                        else:
                            watchlist_df.at[idx, 'Status'] = 'Active'
                            watchlist_df.at[idx, 'Accuracy'] = 'Pending'
                except:
                    pass
                progress.progress((idx + 1) / len(watchlist_df))
            
            watchlist_df.to_excel(watchlist_file, index=False)
            st.success("✅ Watchlist updated!")
            st.rerun()
    
    st.divider()
    st.subheader("📊 Watchlist Performance")
    
    if not watchlist_df.empty:
        # Calculate metrics
        total_trades = len(watchlist_df)
        accurate = len(watchlist_df[watchlist_df['Accuracy'] == 'Accurate'])
        inaccurate = len(watchlist_df[watchlist_df['Accuracy'] == 'Inaccurate'])
        pending = len(watchlist_df[watchlist_df['Accuracy'] == 'Pending'])
        accuracy_rate = (accurate / (accurate + inaccurate) * 100) if (accurate + inaccurate) > 0 else 0
        
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Trades", total_trades)
        col2.metric("Accurate", accurate)
        col3.metric("Inaccurate", inaccurate)
        col4.metric("Accuracy Rate", f"{accuracy_rate:.1f}%")
        
        st.divider()
        
        # Display watchlist with profit/loss
        display_df = watchlist_df.copy()
        display_df['P&L %'] = ((display_df['Current_Price'] - display_df['Entry_Price']) / display_df['Entry_Price'] * 100).round(2)
        display_df['Target %'] = ((display_df['Exit_Price'] - display_df['Entry_Price']) / display_df['Entry_Price'] * 100).round(2)
        
        st.dataframe(display_df, use_container_width=True, height=400)
        
        # Download button
        st.download_button(
            "⬇️ Download Watchlist",
            data=display_df.to_csv(index=False).encode('utf-8'),
            file_name=f"watchlist_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
        
        # Delete option
        st.divider()
        st.subheader("🗑️ Remove from Watchlist")
        if not watchlist_df.empty:
            symbol_to_delete = st.selectbox("Select symbol to remove", watchlist_df['Symbol'].tolist())
            if st.button("🗑️ Remove", type="secondary"):
                watchlist_df = watchlist_df[watchlist_df['Symbol'] != symbol_to_delete]
                watchlist_df.to_excel(watchlist_file, index=False)
                st.success(f"✅ {symbol_to_delete} removed!")
                st.rerun()
    else:
        st.info("📝 Your watchlist is empty. Add symbols above to start tracking!")

st.divider()
st.caption("✅ Market-specific analysis • Not financial advice • For educational use only")
