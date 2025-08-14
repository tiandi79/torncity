# sqtemporary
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
    cmd = "命令：sqtemporary"
    des = "功能：用来查询上墙功时支持的临时武器清单"
    ex = "例子：q# sqtemporary"
    mode = "类型：无"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show():
    temporarys = CombatD().allowTemporary
    cols = ['TemporaryName', 'Dam', 'Acc', 'Eff_To', 'Eff_BS', 'Eff_Val']
    ret = []
    for temporary in temporarys:
        temporary_name, temporary_stats = list(temporary.items())[0]
        dam = temporary_stats.get('dam', '')
        acc = temporary_stats.get('acc', '')
        eff_to = temporary_stats.get('eff_target', '')
        eff_bs = temporary_stats.get('eff_bs', '')
        eff_val = temporary_stats.get('eff_val', '')
        ret.append([temporary_name, dam, acc, eff_to, eff_bs, eff_val])
        
    ret = load_plt_table(cols, '目前支持的临时武器：', ret)
    return ret