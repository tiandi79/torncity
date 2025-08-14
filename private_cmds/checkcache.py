# checkcache
from common import *

async def run(groupid, qqid, card, params):
    result, msg, filename = check_params(params)
    if result < 0:
        send_private_msg(msg, qqid, 'text')
    else:
        msg = show(filename)
        send_private_msg(msg, qqid, 'text')

def check_params(params):
    ret = ''
    if params is None or len(params) == 0:
        ret = f"该命令必须指定参数 -f"
        return -1, ret, 0
    elif "-h" in params:
        ret = help()
        return -2, ret, 0
    elif len(params) > 0 and params[:2] != '-f':
        ret = f"该命令只支持 -f"
        return -1, ret, 0
    else:
        return 1, ret, params[2:]
    
def help():
    cmd = "命令：checkcache"
    des = "功能：用来检测缓存文件的时间，格式为checkcache -f[文件名]"
    ex = "例子：命令：checkcache -fmembersinfo11796.txt"
    mod = "类型：BSU专属"
    return cmd + '\n' + des + '\n' + ex + '\n' + mod

def show(filename):
    text = f'找不到{filename}。'
    if os.path.exists(str(CFG.CACHE_FILE_PATH) + '/' + filename):
        filecache = os.path.getmtime(str(CFG.CACHE_FILE_PATH) + '/' + filename)
        dt_object = datetime.datetime.fromtimestamp(int(filecache))
        text = f"{filename}的最后修改时间：{dt_object}"
    return text