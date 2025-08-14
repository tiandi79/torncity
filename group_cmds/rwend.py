# rwend
from common import *
from rwlib import *

async def run(groupid, qqid, card, params):
    result, msg, diff = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(diff)
        if text.startswith("image:"):
            send_group_msg(groupid, '', qqid, 'image', text[6:])
        else:
            send_group_msg(groupid, text, qqid)

def check_params(params):
    ret = ''
    if params is None or len(params) == 0:
          return 1, ret, 0
    elif "-h" in params:
        ret = help()
        return -2, ret, 0
    elif len(params) > 0 and params[:2] != '-p':
        ret = f"该命令只支持 -p"
        return -1, ret, 0
    elif not (params[2:]).isdigit():                
        ret = f"请输入正确格式q# rwend -p[计划分差]，例如q# rwend -p6500"
        return -1, ret, 0
    else:
        return 1, ret, params[2:]
    
def help():
    cmd = "命令：rwend"
    des = "功能：用来计算当前RW的结束时间，格式 q# rwend -p[计划分差]，计划分差为非必填项，默认取当前双方分数差"
    ex = "例子：q# rwend或q# rwend -p6500"
    mode = "类型：即时"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(diff):
    ret = calrwend(int(diff))
    return ret