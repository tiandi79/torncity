# sqmelee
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
    cmd = "命令：sqmelee"
    des = "功能：用来查询上墙功时支持的武器清单"
    ex = "例子：q# sqmelee"
    mode = "类型：无"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show():
    weapons = CombatD().allowMelee
    cols = ['MeleeName', 'Dam', 'Acc', 'BonusType', 'BonusValue']
    ret = []
    for weapon in weapons:
        weapon_name, weapon_stats = list(weapon.items())[0]
        dam = weapon_stats.get('dam', '')
        acc = weapon_stats.get('acc', '')
        bonus = weapon_stats.get('bonus_type', '')
        bonus_val = weapon_stats.get('bonus_val', '')
        ret.append([weapon_name, dam, acc, bonus, bonus_val])
        
    ret = load_plt_table(cols, '目前支持的武器：', ret)
    return ret