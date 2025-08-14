# withdraw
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
    cmd = "命令：withdraw"
    des = "功能：用来查询当前帮派在线并且可以取钱的成员"
    ex = "例子：q# withdraw"
    mode = "类型：即时, BSU专属"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card):
    userid = get_userid_from_card(card)
    fname = get_faction_from_userid(userid)
    sname = get_sname_by_fname(fname)
    if sname != 'BSU':
        return f"由于API权限限制，此命令为BSU专属命令。"
    
    factionid = get_factionid_by_fname(fname)
    members = get_membersinfo_from_userid(userid)

    api_2_url = f"https://api.torn.com/v2/faction/{factionid}/members?key={CFG.APIKEY}&striptags=true"
    data = get_from_url(api_2_url)
    data = data['members']
    ret = f"当前{sname}在线可以取钱的玩家有：\n"
    nickskv = read_allusers_setting('nick', type = 'userid')
    for value in data:
        if value['last_action']['status'] in ['Online', 'Idle'] and value['status']['state'] in ['Okay']:
            key = str(value['id'])
            if key not in members:
                continue

            memberinfo  = members[key]
            if memberinfo['position'] in ['Martial Artist', 'Point Messenger', 'XanaX Messenger']:
                continue

            position = get_position_cname(memberinfo['position'])
            idle = "<发呆中>" if value['last_action']['status'] == 'Idle' else ""
            nick = nickskv[key] if key in nickskv else ''
            if nick == '':
                ret += f"{position} {memberinfo['name']}[{key}] {idle}\n"
            else:
                ret += f"{position} 『{nick}』{memberinfo['name']}[{key}] {idle}\n"
                
    image = text_to_image(ret, font_size=24, font_path=CFG.FONTPATH)
    image.save(CFG.TEXT2IMG)
    ret = f"image:{CFG.TEXT2IMG}"
    return ret