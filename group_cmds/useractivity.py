# useractivity
import config as CFG
from common import *
from platlib import load_scatter_plt

async def run(groupid, qqid, card, params):
    result, msg, searchid = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(card, searchid)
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
    elif len(params) > 0 and params[:3] != '-id':
        ret = f"该命令只支持 -id"
        return -1, ret, 0
    elif not (params[3:]).isdigit():                
        ret = f"请输入正确格式q# useractivity -id[userid]，例如q# useractivity -id3010356"
        return -1, ret, 0
    else:
        return 1, ret, params[3:]
    
def help():
    cmd = "命令：useractivity"
    des = "功能：查询帮派成员活跃度，可以通过-id参数查询指定ID"
    ex = "例子：q# useractivity或q# useractivity -id3010356"
    mode = "类型：缓存"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card, searchid):
    if searchid == 0:
        userid = get_userid_from_card(card)
    else:
        userid = searchid
    members = get_membersinfo_from_userid(userid)
    if members is None:
        return f"没有在SMTH里找到ID为{userid}的玩家。"
    fname = get_faction_from_userid(userid)
    filename = load_scatter_plt(members, userid, fname)
    return f"image:{filename}"