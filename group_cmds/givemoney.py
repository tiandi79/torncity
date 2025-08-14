# givemoney
import config as CFG
from common import *
from feishulib import get_rw_infos, showrw, showmoney

async def run(groupid, qqid, card, params):
    result, msg, searchid = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        msg = show(card, searchid)
        send_group_msg(groupid, msg, qqid)

def check_params(params):
    ret = ''
    if params is None or len(params) == 0:
          return 1, ret, 0
    elif "-h" in params:
        ret = help()
        return -2, ret, 0
    elif len(params) > 0 and params[:3] != '-id':
        ret = f"该命令只支持 -id"
        return -1, ret, 0
    elif not (params[3:]).isdigit():                
        ret = f"请输入正确格式q# givemoney -id[userid]，例如q# givemoney -id3010356"
        return -1, ret, 0
    else:
        return 1, ret, params[3:]
    
def help():
    cmd = "命令：givemoney"
    des = "功能：用来查询最近一场的帮派RW的收入情况，可以通过-id参数查询指定ID"
    ex = "例子：q# givemoney或q# givemoney -id3010356"
    mode = "类型：飞书"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card, searchid):
    if searchid == 0:
        userid = get_userid_from_card(card)
    else:
        userid = searchid
    factionname = get_faction_from_userid(userid)
    if factionname is None:
        msg = f"找不到{userid}的玩家或者此玩家没有帮派。"
        return msg
    else:
        rwdata = get_rw_infos(factionname, recent=CFG.RECENTLY, hasmoney=True)
        if rwdata is None:
            msg = "找不到对应数据"
        else: 
            msg = showmoney(rwdata, userid)
        return msg