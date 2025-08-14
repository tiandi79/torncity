# rwreport
from common import *
from rwlib import get_rwreport

async def run(groupid, qqid, card, params):
    result, msg, searchid = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(groupid, searchid)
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
        ret = f"请输入正确格式q# rwreport -id[rwid]，例如q# rwreport -id17112"
        return -1, ret, 0
    else:
        return 1, ret, params[3:]
    
def help():
    cmd = "命令：rwreport"
    des = "功能：用来查询指定RW的箱子奖励情况，此命令必须指定-id"
    ex = "例子：q# rwreport -id17112"
    mode = "类型：即时"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(groupid, searchid):
    ret, rwkv, allmoney, myname, yourname, mymoney, yourmoney = get_rwreport(searchid)
    if allmoney == 0:
        return remove_last_enter(ret)
    else:
        image = text_to_image(ret, font_size=24, font_path=CFG.FONTPATH)
        image.save(CFG.TEXT2IMG)
        return f"image:{CFG.TEXT2IMG}"