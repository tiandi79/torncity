# ltd
from common import *
from feishulib import get_sf_position

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(card)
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
    cmd = "命令：ltd"
    des = "功能：用来查询当前师傅队列的情况"
    ex = "例子：q# ltd"
    mode = "类型：飞书"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card):
    userid = get_userid_from_card(card)
    text = get_sf_position(userid)
    return remove_last_enter(text)