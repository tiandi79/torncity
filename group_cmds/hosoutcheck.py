# hosoutcheck
import config as CFG
from common import *

async def run(groupid, qqid, card, params):
    result, msg, aftermin = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(card, aftermin)
        if text.startswith("image:"):
            send_group_msg(groupid, '', qqid, 'image', text[6:])
        else:
            send_group_msg(groupid, text, qqid)

def check_params(params):
    ret = ''
    if params is None or len(params) == 0:
          return 1, ret, 0
    elif "-h" in params:
        ret = help()
        return -2, ret, 0
    elif len(params) > 0 and params[:2] != '-m':
        ret = f"该命令只支持 -m"
        return -1, ret, 0
    elif not (params[2:]).isdigit():                
        ret = f"请输入正确格式q# hosoutcheck -m[minute]，例如q# hosoutcheck -m5，表示检查5分钟内即将出院的成员"
        return -1, ret, 0
    else:
        return 1, ret, int(params[2:])
    
def help():
    cmd = "命令：hosoutcheck"
    des = "功能：用来查询帮派即将出院的成员，可以通过-m参数查询指定时间内出院，默认为15分钟"
    ex = "例子：q# hosoutcheck"
    mode = "类型：即时"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card, aftermin):
    userid = get_userid_from_card(card)
    fname = get_faction_from_userid(userid)
    factionid = get_factionid_by_fname(fname)
    sname = get_sname_by_fname(fname)
    api_2_url = f"https://api.torn.com/v2/faction/{factionid}/members?key={CFG.APIKEY}&striptags=true"
    data = get_from_url(api_2_url)
    data = data['members']

    if aftermin == 0:
        aftermin = 15

    i = 0
    ret = ''
    for value in data:
        if value['status']['state'] == 'Hospital':
            now = time.time()
            outtime = value['status']['until']
            if outtime - now < 60 * aftermin:
                ret += f"Name : {value['name']}, Des : {value['status']['description']}\n"
                i +=1
    if i == 0:
        ret = f"{sname}当前没有{aftermin}分钟内出院的成员。"
    else:
        ret = f"{sname}有以下人员即将在{aftermin}分钟内出院：\n" + ret
        image = text_to_image(ret, font_size=24, font_path=CFG.FONTPATH)
        image.save(CFG.TEXT2IMG)
        ret = f"image:{CFG.TEXT2IMG}"
    return remove_last_enter(ret)