#sq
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
    cmd = "命令：sq"
    des = "功能：用来进行上墙动作，争夺墙主之位。"
    ex = "例子：q# sq"
    mode = f"说明：战斗计算参照官方，分心间隔为{CFG.FENXIN_TIME}秒，上墙CD为{CFG.SQ_TIME}秒，通过wield命令来进行装备调整，通过sqmelee/sqarmor/sqtemporary命令来查询支持的装备"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(groupid, card, qqid):
    userid = get_userid_from_card(card)
    text, wallid, name = showsq()
    if wallid != int(userid):
        do_fight(groupid, qqid, userid, text)
        return
    else:
        send_group_msg(groupid, f"自己打自己？好主意，不如自杀来得快些。", qqid)
        return
    
