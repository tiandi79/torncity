# pytrade
from common import *
from rwlib import *

async def run(groupid, qqid, card, params):
    result, msg, rwid, myfactionid, mypercent = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(groupid, rwid, myfactionid, mypercent)
        if text.startswith("image:"):
            send_group_msg(groupid, '', qqid, 'image', text[6:])
        else:
            send_group_msg(groupid, text, qqid)

def check_params(params):
    ret = ''
    if "-h" in params:
        ret = help()
        return -2, ret, 0, 0, 0
    else:
        pattern = rf"^(\d+)\s\-f(\d+)\s(\b\d+\b)$"
        match = re.match(pattern, params[3:])
        if not match:
            msg = "请输入正确格式：q# pytrade -id[RWID] -f[帮派ID] [帮派百分比]\n例如q# pytrade -id17112 -f11796 60 表示编号17112的RW奖励，11796的帮派拿60%，对手拿剩余的40%。"
            return -1, msg, 0, 0, 0
        else:
            return 1, '', match.group(1), int(match.group(2)), int(match.group(3))
    
def help():
    cmd = "命令：pytrade"
    des = "功能：用来计算指定RWID的箱子分配情况，格式为q# pytrade -id[RWID] -f[帮派ID] [帮派百分比]"
    ex = "例子：q# pytrade -id17112 -f11796 60 表示编号17112的RW奖励，11796的帮派拿60%，对手拿剩余的40%。"
    mode = "类型：即时"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(groupid, rwid, myfactionid, mypercent):
    ret, rwkv, allmoney, myname, yourname, mymoney, yourmoney = get_rwreport(rwid, myfactionid)
    text = pytrade(rwkv, allmoney, mypercent, myname, yourname, mymoney, yourmoney)
    if text == None:
        return ret
    else:
        return text