# stats_dexterity
import config as CFG
from common import *
from aliascmds import cmds

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(card)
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
    cmd = "命令：stats_dexterity"
    des = "功能：用来查询自己在帮派内的敏捷排名情况"
    ex = "例子：q# stats_dexterity"
    mode = "类型：YATA，BSU专属"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card):
    userid = get_userid_from_card(card)
    fname = get_faction_from_userid(userid)
    sname = get_sname_by_fname(fname)

    if sname != 'BSU':
        return f"由于API权限限制，此命令为BSU专属命令。"
    
    data = get_bs_infos()
    file_name = os.path.basename(__file__)
    field = os.path.splitext(file_name)[0]
    
    sorted_data = sort_and_slice_user_data(data, field, userid, 2, 'showyt')
    members = get_membersinfo_from_userid(userid)
    
    ret = ''
    if field in cmds:
        ret = f"{members[userid]['name']}在{sname}的{get_cmd_alias(field)}排名：\n"
    else:
        ret = f"{members[userid]['name']}在{sname}的{cmds}排名：\n"
    for item in sorted_data:
        ret += f"{item[3]}：{item[1]}[{item[0]}] {item[2]}\n"
    return remove_last_enter(ret)