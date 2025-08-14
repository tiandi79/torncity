# config.py
from pathlib import Path

# 获取当前脚本的路径
current_dir = Path(__file__).parent

# 公共
DEBUG_MODE = True  
ROBOTQQID = 99999   # 机器人QQ号
APIKEY = ""  # TORN API
FACTION_BASIC_API_URL = "https://api.torn.com/faction/?selections=basic&key=" + APIKEY
FACTION_UPGRADE_API_URL = "https://api.torn.com/faction/?selections=upgrades&key=" + APIKEY
FACTION_CRIME_API_URL = "https://api.torn.com/v2/faction/crimes?cat=available&offset=0"
FACTION_BS_URL = "https://yata.yt/api/v1/faction/members/?key=" + APIKEY
ITEMS_URL = "https://api.torn.com/v2/torn/items?sort=ASC"
SHEET_API = "https://open.feishu.cn/open-apis/sheets/v2/spreadsheets"
ACCESS_TOKEN_API = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal/"
FONTPATH = r'c:\windows\fonts\simhei.ttf'  #中文字体文件
TEST_GROUP_ID = 772056597
BSU_GROUP_ID = 798645562
PREKEY = 'q#'  # 触发前缀
CACHETIME = 43200 # 12小时
FENXIN_TIME = 360 #分心间隔
SQ_TIME = 300  # 上墙CD
XQ_TIME = 300 # 下墙CD
LOOT_TIME = 300
RECENTLY = 5  # 飞书RW文件读取sheet数量
HEART_TASK_PATH = current_dir / 'heart_task' # 心跳执行目录
CACHE_FILE_PATH = current_dir / 'cache_file'  # 缓存目录
GROUP_CMDS_PATH = current_dir / 'group_cmds'  # 群命令目录
PRIVATE_CMDS_PATH = current_dir / 'private_cmds'  # 私聊命令目录

# 配置及缓存文件 - ALL
FACTIONMEMBERS = CACHE_FILE_PATH / 'membersinfo'  # 帮派成员基础信息
RWCACHEFILE = CACHE_FILE_PATH / 'rwinfo'  # 飞书RW信息缓存文件
ENCACHEFILE = CACHE_FILE_PATH / 'eninfo.txt'  # 飞书en信息缓存文件
EN2CACHEFILE = CACHE_FILE_PATH / 'en2info.txt'  # 飞书en2信息缓存文件
WALLFILE = CACHE_FILE_PATH / 'wall.txt'  #上墙名单
WALLLOG = CACHE_FILE_PATH / 'wall.log'  #挑战时间名单
USERSETTINGS = CACHE_FILE_PATH / 'usersettings.txt'  #用户配置文件
ITEMDETAILSFILE = CACHE_FILE_PATH / 'itemdetails.txt'  # 装备明细文件
SFFILE = CACHE_FILE_PATH / 'sflist.txt'  #师傅列表信息
POSTFILE = CACHE_FILE_PATH / 'posts.txt'  #发帖信息表
ODINSURANCEFILE = CACHE_FILE_PATH / 'odinsurance.txt'  #OD险信息表
APPID = ""  #飞书应用ID
APPSECRET = "" #飞书应用SECRET
RWFILEID = '' #飞书RW文件ID
ENFILEID = '' #飞书能量文件ID
SFLISTTOKEN = '' #飞书师傅列表
ODINSURANCETOKEN = '' #OD险表

# 配置及缓存文件 - BSU
BSFILE = CACHE_FILE_PATH / 'bs.txt'  # 帮派BS缓存文件
TARGETMEMBERS_PATH = CACHE_FILE_PATH / 'target' # 对手帮派信息缓存文件目录
TARGETLOCKFILE = CACHE_FILE_PATH / 'targetmembersinfo.lock'  # 锁文件
OCSETTINGS = CACHE_FILE_PATH / 'ocsettings.txt'  #OC特定人员名单
OCFILE = CACHE_FILE_PATH / 'oc.xls'  #当前OC表
BSEXPORTFILE = CACHE_FILE_PATH / 'bs.xls'  #当前BS表
BSU_GYMDELAYFILE = CACHE_FILE_PATH / 'gymdelay.txt'  #BSU帮派gym推迟记录

# 临时图片文件
CJCQSPNG = CACHE_FILE_PATH / 'cjcqs.png'  # 场均排名图片文件路径
HYDPNG = CACHE_FILE_PATH / 'hyd.png'  # 活跃度图片文件路径
ENALLPNG = CACHE_FILE_PATH / 'enall.png'  # 能量消耗图片文件路径
EN2PNG = CACHE_FILE_PATH / 'enall2.png'  # 能量2图片文件路径
ALLPERKS = CACHE_FILE_PATH / 'factionperks.png'  # 家族科技树文件路径
HOFPNG = CACHE_FILE_PATH / 'hof.png'  # hof图片文件
CHAINLIST = CACHE_FILE_PATH / 'chainlist.png'  # Chain明细文件
ODRATE = CACHE_FILE_PATH / 'odrate.png'  # OD率文件
TEXT2IMG = CACHE_FILE_PATH / 'textimg.png'  # 文字转图片临时文件

# BSU专属
BSU_NEXT_GYM = 1719806100  # str17%,dex15%, DEX+SPD,STR+DEX,DEF+STR,SPD+DEF

# 其他
SMTH_FACTIONS = {
    '11796': {'name':'Bright Summit', 'fname': 'SMTH - Bright Summit', 'sname': 'BSU'},
    '20465': {'name':'Phoenix Nirvana', 'fname': 'SMTH - Phoenix Nirvana', 'sname': 'PN'},
    '36134': {'name':'Silver Hand', 'fname': 'SMTH - Silver Hand', 'sname': 'SVH'}, 
    '16335': {'name':'November Chopin', 'fname': 'SMTH - November Chopin', 'sname': 'Nov.'}, 
    '9356': {'name':'Party Animals', 'fname': 'SMTH - Party Animals', 'sname': 'PTA'},
    '27902': {'name':'Concord', 'fname': 'SMTH - Concord', 'sname': 'CCRC'},
    '10741': {'name':'Trisolary', 'fname': 'SMTH - Trisolary', 'sname': 'TTT'},
    '16424': {'name':'HoYoverse', 'fname': 'SMTH - HoYoverse', 'sname': 'MHY'},
    '14633': {'name':'Hermit Sage', 'fname': 'SMTH - Hermit Sage', 'sname': 'HS'}, 
    '2095': {'name':'Healing Pulse', 'fname': 'SMTH - Healing Pulse', 'sname': 'HP'},
  }
FACTION_POSIONS = {'Martial Artist': '帮众', 'Bright Messenger': '光明使', 'Guardian King': '护教法王', 'Mysterious Wind Messenger': '妙风使', 'Drifting Cloud Messenger': '流云使', 'Bright Moon Messenger': '辉月使', \
                   'Golden CFO': '金牌首席财务官', 'War Leader': '五散人', 'Leader' : '教主', 'Co-leader': '副教主', 'Point Messenger': '指引使', 'XIAOLAOBAN': '小老板', 'DALAO': '大佬', 'Xanax Messenger': '仙丹使'}
FACTION_CNAME = {'BSU': '明教'}

BSUCMDS = ['gym', 'ocdelaycheck', 'look', 'stats_total', 'stats_strength', 'stats_speed', 'stats_defense', 'stats_dexterity', 'online', 'crimes_rank']
