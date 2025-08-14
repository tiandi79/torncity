# weeken
from common import *
from feishulib import get_en_infos
from platlib import load_weeken_scatter_plt

async def run(groupid, qqid, card, params):
    result, msg, searchid = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(groupid, card, searchid)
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
        ret = f"请输入正确格式q# weeken -id[userid]，例如q# weeken -id3010356"
        return -1, ret, 0
    else:
        return 1, ret, params[3:]
    
def help():
    cmd = "命令：weeken"
    des = "功能：用来查询当前SMTH所有帮派的周能量消耗热点图。可以通过-id参数查询指定ID"
    ex = "例子：q# weeken"
    mode = "类型：飞书"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(groupid, card, searchid):
    if searchid == 0:
        userid = get_userid_from_card(card)
    else:
        userid = searchid
    ret = get_en_infos(groupid, 2)
    filename = load_weeken_scatter_plt(ret, int(userid))
    msg = ''
    if filename:
        msg = f"image:{filename}"
    return msg