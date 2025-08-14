# pplib
import config as CFG
from common import *
from aliascmds import cmds

async def cmd_load_in_pp(groupid, qqid, card, cmd, params):
    userid = get_userid_from_card(card)
    members = get_membersinfo_from_userid(userid)
    if cmd in members[str(userid)]:
        pp_run(groupid, qqid, cmd, userid, params, members)
    else:
        return False

def pp_run(groupid, qqid, field, userid, params, members):
    result, msg, searchid = check_params(params, field)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        msg = show(field, userid, searchid, members)
        send_group_msg(groupid, msg, qqid)

def help(field):
    cmd = f"命令：{field}"
    des = f"功能：用来查询成员在所属帮派的{get_cmd_alias(field)}排名情况，可以通过-id参数查询指定ID"
    ex = f"例子：q# {field}或q# {field} -id3010356"
    mode = "类型：缓存"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def check_params(params, field):
    ret = ''
    if params is None or len(params) == 0:
          return 1, ret, 0
    elif "-h" in params:
        ret = help(field)
        return -2, ret, 0
    elif len(params) > 0 and params[:3] != '-id':
        ret = f"该查询只支持 -id"
        return -1, ret, 0
    elif not (params[3:]).isdigit():                
        ret = f"请输入正确格式q# {field} -id[userid]，例如q# {field} -id3010356"
        return -1, ret, 0
    else:
        return 1, ret, params[3:]
    
def show(field, userid, searchid, members):
    if searchid != 0:
        userid = searchid
    print(f"userid:{userid}")
    fname = get_faction_from_userid(userid)

    if fname is None:
        msg = f"找不到{userid}的玩家或者此玩家没有帮派。"
        return msg
    members = get_membersinfo_from_userid(userid)

    sname = get_sname_by_fname(fname)
     
    sorted_data = sort_and_slice_user_data(members, field, userid, 2, 'show')
    ret = ''
    if field in cmds:
        ret = f"{members[userid]['name']}在{sname}的{get_cmd_alias(field)}排名：\n"
    else:
        ret = f"{members[userid]['name']}在{sname}的{field}排名：\n"
    for item in sorted_data:
        ret += f"{item[3]}：{item[1]}[{item[0]}] {item[2]}\n"
    return remove_last_enter(ret)