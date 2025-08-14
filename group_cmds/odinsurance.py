# odinsurance
from common import *
from feishulib import get_odinsurance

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
        ret = f"请输入正确格式q# odinsurance -id[userid]，例如q# odinsurance -id3010356"
        return -1, ret, 0
    else:
        return 1, ret, params[3:]
    
def help():
    cmd = "命令：odinsurance"
    des = "功能：用来查询当前用户OD险的状态，可以通过-id参数查询指定ID"
    ex = "例子：q# odinsurance"
    mode = "类型：飞书"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card, searchid):
    if searchid == 0:
        userid = get_userid_from_card(card)
    else:
        userid = searchid
    text = get_odinsurance(userid)
    return remove_last_enter(text)