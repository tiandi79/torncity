# overseas
import config as CFG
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
    cmd = "命令：overseas"
    des = "功能：用来查询当前在海外的帮派成员"
    ex = "例子：q# overseas"
    mode = "类型：即时"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card):
    userid = get_userid_from_card(card)
    fname = get_faction_from_userid(userid)
    factionid = get_factionid_by_fname(fname)
    api_2_url = f"https://api.torn.com/v2/faction/{factionid}/members?key={CFG.APIKEY}&striptags=true"
    data = get_from_url(api_2_url)
    data = data['members']

    ret = fname + "目前在海外的人员：\n"
    for value in data:
        if value['status']['state'] in ['Okay', 'Jail', 'Fallen'] or value['status']['description'].startswith('In hospital'):
            continue
        else:
            ret += f"{value['name']}: {value['status']['state']}[{value['status']['description']}]\n"
    image = text_to_image(ret, font_size=24, font_path=CFG.FONTPATH)
    image.save(CFG.TEXT2IMG)
    ret = f"image:{CFG.TEXT2IMG}"
    return ret