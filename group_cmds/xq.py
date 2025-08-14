# xq
from common import *
from combatlib import *

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        show(groupid, card, qqid)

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
    cmd = "命令：xq"
    des = "功能：用来进行下墙动作，只有墙主可以使用该命令。"
    ex = "例子：q# sq"
    mode = f"类型：无"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(groupid, card, qqid):
    userid = get_userid_from_card(card)
    text, wallid, name = showsq()
    if wallid == int(userid):
        current_timestamp = int(time.time())
        diff = current_timestamp - get_last_fight_time(qqid)
        if diff < CFG.XQ_TIME:
            text = "你先在墙上站会儿吧。"
        else:
            text = name + "哈哈大笑一声：在座的各位都是弱鸡，遁了！\n"
            member = {'id': '000004', 'faction_name': 'Torn', 'position': '统治者', 'name': 'Duke', 'str': 10000, 'spd': 10000, 'def': 10000, 'dex': 10000, 'hp': 2000, 'fxlevel': 0, 'last_fight_time': 0, 'isnpc': 1}
            write_to_file(CFG.WALLFILE, member)
            msg, wallid, name = showsq()
            text += msg
    else:
        text = '你以为你是谁啊？！\n' + text
    send_group_msg(groupid, text, qqid)