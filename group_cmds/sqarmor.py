# sqarmo
from common import *
from combatd import CombatD
from platlib import load_plt_table

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show()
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
    cmd = "命令：sqarmor"
    des = "功能：用来查询上墙功时支持的防具清单"
    ex = "例子：q# sqarmor"
    mode = "类型：无"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show():
    armors = CombatD().allowArmor
    cols = ['ArmorName', 'Armor', 'Cover', 'BonusType', 'BonusValue']
    ret = []
    for armor in armors:
        armor_name, armor_stats = list(armor.items())[0]
        arm = armor_stats['头部'].get('armor', '')
        cov = armor_stats['头部'].get('cover', '')
        bonus = armor_stats.get('bonus_type', '')
        bonus_val = armor_stats.get('bonus_val', '')
        ret.append([armor_name, arm, cov, bonus, bonus_val])

    ret = load_plt_table(cols, '目前支持的防具：', ret)
    return ret