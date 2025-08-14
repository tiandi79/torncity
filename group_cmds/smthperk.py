# smthperk
import config as CFG
from common import *
from feishulib import get_perks_from_feishu
from platlib import load_perks_map

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show()
        if text.startswith("image:"):
            send_group_msg(groupid, '', qqid, 'image', text[6:])
        else:
            send_group_msg(groupid, text, qqid)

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
    cmd = "命令：smthperk"
    des = "功能：用来查询当前SMTH所有帮派的科技树情况。"
    ex = "例子：q# smthperk"
    mode = "类型：飞书"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show():
    data = get_perks_from_feishu()
    filename = load_perks_map(data)
    if filename:
        return f"image:{filename}"
        
