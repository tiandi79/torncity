# look
import config as CFG
from common import *
from combatlib import *

async def run(groupid, qqid, card, params):
    result, msg, searchid = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(card, searchid, qqid)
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
        ret = f"请输入正确格式q# look -id[userid]，例如q# look -id3010356"
        return -1, ret, 0
    else:
        return 1, ret, params[3:]
    
def help():
    cmd = "命令：look"
    des = "功能：用来查询帮派成员的战力综合情况，可以通过-id参数查询指定ID"
    ex = "例子：q# look或q# look -id3010356"
    mode = "类型：缓存，BSU专属"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card, searchid, qqid):
    userid = get_userid_from_card(card)
    sname = get_sname_by_fname(get_faction_from_userid(userid))

    if sname != 'BSU':
        return f"由于API权限限制，此命令为BSU专属命令。"
    
    if searchid == 0:
        searchid = userid
    
    data = get_bs_infos()
    if searchid in data:
        member = data[searchid]

        ret = f"{member['name']}[{member['id']}]: {member['stats_total']:,.0f}, {member['stats_strength']:,.0f}, {member['stats_speed']:,.0f}, {member['stats_defense']:,.0f}, {member['stats_dexterity']:,.0f}"
        memberinfo = get_membersinfo_from_userid(searchid)[searchid]
        age = memberinfo['age']
        age_desc = get_age_desc(age)
        position = ''
        if "position" in memberinfo.keys():
            position = get_position_cname(memberinfo['position'])
                    
        look_level = get_experience_level(member['stats_total'])
        str_level_desc = get_str_level(member['stats_strength'])
        spd_level_desc = get_spd_level(member['stats_speed'])
        def_level_desc = get_def_level(member['stats_defense'])
        dex_level_desc = get_dex_level(member['stats_dexterity'])
        nick = read_user_setting(qqid, 'nick', searchid)
        if nick is None or nick == '':
            ret = f"********** {CFG.FACTION_CNAME[sname]} {position} {member['name']}[{member['id']}] ********** \n这是一位{age_desc}，战力看起来好像{look_level}，出手似乎{str_level_desc}，{spd_level_desc}，\n{def_level_desc}，{dex_level_desc}。" 
        else:
            ret = f"********** {CFG.FACTION_CNAME[sname]} {position} 『{nick}』{member['name']}[{member['id']}] ********** \n这是一位{age_desc}，战力看起来好像{look_level}，出手似乎{str_level_desc}，{spd_level_desc}，\n{def_level_desc}，{dex_level_desc}。" 
        temporary = read_user_setting(qqid, 'temporary', searchid)
        melee = read_user_setting(qqid, 'melee', searchid)
        armor = read_user_setting(qqid, 'armor', searchid)
        if temporary is not None or melee is not None or armor is not None:
            ret += "\n身上穿著：\n"
            ret += f"  √{temporary}\n" if temporary is not None else ''
            ret += f"  √{melee}\n" if melee is not None else ''
            ret += f"  √{armor}\n" if armor is not None else ''
        
        return remove_last_enter(ret)
    else:
        return f"找不到{searchid}"