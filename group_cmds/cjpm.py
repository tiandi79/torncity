# cjpm
import config as CFG
from common import *
from feishulib import get_rw_infos, showrw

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
        ret = f"请输入正确格式q# cjpm -id[userid]，例如q# cjpm -id3010356"
        return -1, ret, 0
    else:
        return 1, ret, params[3:]
    
def help():
    cmd = "命令：cjpm"
    des = "功能：用来查询最近帮派成员RW的场均排名，可以通过-id参数查询指定帮派ID"
    ex = "例子：q# cjpm或q# cjpm -id11796"
    mode = "类型：飞书"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card, searchid):
    if searchid == 0:
        userid = get_userid_from_card(card)
        factionname = get_faction_from_userid(userid)
    else:
        factionname = get_fname_by_factionid(searchid)
    if factionname is None:
        msg = f"SMTH内找不到ID为{searchid}的帮派。"
        return msg
    else:
        rwdata = get_rw_infos(factionname, recent=CFG.RECENTLY, hasmoney=False)
        file_name = os.path.basename(__file__)
        field = os.path.splitext(file_name)[0]
        msg = showrw(rwdata, field, searchid, 2, factionname)
        return msg

