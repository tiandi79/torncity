# chainreport
from common import *
from rwlib import get_chainreport

async def run(groupid, qqid, card, params):
    result, msg, searchid = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(groupid, searchid, card)
        if text.startswith("image:"):
            send_group_msg(groupid, '', qqid, 'image', text[6:])
        else:
            send_group_msg(groupid, text, qqid)

def check_params(params):
    ret = ''
    if "-h" in params:
        ret = help()
        return -2, ret, 0
    elif params is None or len(params) == 0:
          ret = f"该命令必须指定-id"
          return -1, ret, 0
    elif params[:3] != '-id':
        ret = f"该命令只支持 -id"
        return -1, ret, 0
    elif not (params[3:]).isdigit():                
        ret = f"请输入正确格式q# chainreport -id[chainid]，例如q# chainreport -id44279778"
        return -1, ret, 0
    else:
        return 1, ret, params[3:]
    
def help():
    cmd = "命令：chainreport"
    des = "功能：用来查询指定Chain的情况，此命令必须指定-id"
    ex = "例子：q# chainreport -id44279778"
    mode = "类型：即时"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(groupid, searchid, card):
    userid = get_userid_from_card(card)
    sname = get_sname_by_fname(get_faction_from_userid(userid))
    members = get_membersinfo_from_userid(userid)
    
    header = get_tornapi_header(sname)
    return get_chainreport(searchid, userid, members, header)