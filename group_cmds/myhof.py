# myhof
import config as CFG
from common import *
from platlib import load_rader_plt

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
        ret = f"请输入正确格式q# myhof -id[userid]，例如q# myhof -id3010356"
        return -1, ret, 0
    else:
        return 1, ret, params[3:]
    
def help():
    cmd = "命令：myhof"
    des = "功能：查询成员的全服排名，可以通过-id参数查询指定ID。最高属性前100为红色，前1000为橘色，前10000为黄色，其他为蓝色。"
    ex = "例子：q# myhof或q# myhof -id3010356"
    mode = "类型：即时"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card, searchid):
    if searchid == 0:
        userid = get_userid_from_card(card)
    else:
        userid = searchid
    members = get_membersinfo_from_userid(userid)
    if members is None:
        return f"没有在SMTH里找到ID为{userid}的玩家。"
    
    card = f"{members[userid]['name']}[{userid}]"

    file = load_rader_plt(card, userid)
    if file == None:
        return "发生未知错误！"
    else:
        return f"image:{file}"