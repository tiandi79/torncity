# energyall
from common import *
from feishulib import get_en_infos
from platlib import load_heat_map

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        rwdata = get_en_infos(groupid, 1)
        text = showen(rwdata)
        if text.startswith("image:"):
            send_group_msg(groupid, '', qqid, 'image', text[6:])
        else:
            send_group_msg(groupid, text, qqid)

def showen(rws):
    filename = load_heat_map(rws)
    if filename:
        msg = f"image:{filename}"       
    return msg

def check_params(params):
    ret = ''
    if params is None or len(params) == 0:
          return 1, ret
    elif "-h" in params:
        ret = help()
        return -2, ret
    else:
        ret = "该命令不支持参数"
        return -1, ret
    
def help():
    cmd = "命令：energyall"
    des = "功能：用来查询当前SMTH所有帮派的周能量消耗热力图。"
    ex = "例子：q# energyall"
    mode = "类型：飞书"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode
