# rumor
from common import *

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_private_msg(msg, qqid, 'text')
    elif result == 1:
        text = show(msg)
        send_group_msg(groupid, text, 0)

def check_params(params):
    ret = ''
    if params is None or len(params) == 0 or "-h" in params:
        ret = help()
        return -2, ret
    else:
        return 1, params
    
def help():
    cmd = "命令：rumor"
    des = "功能：用来在群里发起谣言"
    ex = "例子：rumor 狼来了，则会在对应群里显示【谣言】某人：狼来了"
    return cmd + '\n' + des + '\n' + ex

def show(msg):
    return '【谣言】某人：' + msg