# wield
from common import *
from combatd import CombatD

async def run(groupid, qqid, card, params):
    result, msg, wieldname = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(card, wieldname, groupid, qqid)
        if text.startswith("image:"):
            send_group_msg(groupid, '', qqid, 'image', text[6:])
        else:
            send_group_msg(groupid, text, qqid)

def check_params(params):
    ret = ''
    if params is None or len(params) == 0:
        ret = f"请输入正确格式q# wield [装备名称]，例如q# wield HEG。通过sqmelee/sqarmor/sqtemporary命令来查询支持的装备"
        return -1, ret, 0
    elif "-h" in params:
        ret = help()
        return -2, ret, 0
    else:
        return 1, ret, params
    
def help():
    cmd = "命令：wield"
    des = "功能：装备武器/防具/临时武器，用于上墙。通过sqmelee/sqarmor/sqtemporary命令来查询支持的装备"
    ex = "例子：q# wield HEG"
    mode = "类型：无"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card, itemname, groupid, qqid):
    msg = f"没有此装备名称{itemname}"
    userid = get_userid_from_card(card)
    username = get_username_from_card(card)

    temporarys = CombatD().allowTemporary
    if any(itemname in temporary for temporary in temporarys):
        update_user_setting(qqid, 'temporary', itemname, userid)
        msg = f"{username}将{itemname}拿在了手上。"

    melees = CombatD().allowMelee
    if any(itemname in melee for melee in melees):
        update_user_setting(qqid, 'melee', itemname, userid)
        msg = f"{username}「唰」地一声把{itemname}握在手中。"

    armors = CombatD().allowArmor
    if any(itemname in armor for armor in armors):
        update_user_setting(qqid, 'armor', itemname, userid)
        msg = f"{username}穿上了{itemname}套装。"

    return msg