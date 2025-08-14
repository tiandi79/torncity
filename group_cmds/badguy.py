# badguy
from common import *

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(card)
        if text.startswith("image:"):
            send_group_msg(groupid, '', qqid, 'image', text[6:])
        else:
            send_group_msg(groupid, text, qqid)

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
    cmd = "命令：badguy"
    des = "功能：用来查询当前帮派没有PI以及DP的成员"
    ex = "例子：q# badguy"
    mode = "类型：缓存"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card):
    userid = get_userid_from_card(card)
    members = get_membersinfo_from_userid(userid)
    fname = get_faction_from_userid(userid)
    ret = ''
    for name, member in members.items():
        if member['property'] != "Private Island" or member['donator'] == 0:
            ret += f"{member['name']}[{name}]: property: {member['property']} | donator: {member['donator']}\n"
        
    if ret == '':
        ret = f"{fname}当前没有混子。"
    else:
        ret = f"{fname}当前存在的混子有：\n" + ret

    return remove_last_enter(ret)