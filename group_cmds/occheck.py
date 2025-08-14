# occheck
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
    cmd = "命令：occheck"
    des = "功能：用来查询当前帮派的OC情况，只支持OC2.0"
    ex = "例子：q# occheck"
    mode = "类型：即时，BSU专属"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card):
    userid = get_userid_from_card(card)
    sname = get_sname_by_fname(get_faction_from_userid(userid))

    if sname != 'BSU':
        return f"由于API权限限制，此命令为BSU专属命令。"
    
    header = get_tornapi_header(sname)
    
    datas = get_from_url(CFG.FACTION_CRIME_API_URL, header)
    datas = datas['crimes']
    members = get_membersinfo_from_userid(userid)
    member_ids = list(members.keys())
    itemmiss = {}
    positions = 0
    below = []
    succ = {1:70, 2:70, 3:70, 4:70, 5:70, 6:65, 7:60, 8:55, 9:50, 10:45}

    for data in datas:
        slots = data['slots']
        positions += len(slots)
        #slots = sorted(slots, key=lambda x: (x['user_id'] is None, x['user']['joined_at'] if x['user_id'] is not None else None))
        for slot in slots:
            userid = slot['user_id']
            item_requirement = slot['item_requirement']
            if item_requirement is not None:
                if item_requirement['is_available'] == False:
                    itemid = item_requirement['id']
                    if itemid not in itemmiss:
                        itemmiss[itemid] = []
                    if userid is not None:
                        itemmiss[itemid].append(userid)

            if userid is not None:              
                userid = str(userid)
                if userid in member_ids:
                    member_ids.remove(userid)
                if slot['success_chance'] < succ[data['difficulty']]:
                    below.append([userid, slot['success_chance'], data['difficulty'], data['name']])

    msg = f"当前OC2.0共有{len(datas)}组OC在进行中，共有{positions}({round(positions/len(members)*100, 2)}%)个坑位，空闲人员名单({len(member_ids)}人)：\n"
    i = 0
    for member_id in member_ids:
        msg += f"{members[member_id]['name']}[{member_id}],"
        i +=1
        if i == 4:
            i = 0
            msg += "\n"

    if len(itemmiss) > 0:
        msg += f"\n\n其中成员缺失道具信息如下：\n"
        items = get_from_url(CFG.ITEMS_URL, header)
        items = items['items']
        for k,v in itemmiss.items():
            if len(v) > 0:
                itemname = get_itemname(k, items)
                msg += f"{itemname}: "
                for vv in v:
                    cardname = members[str(vv)]['name'] + "[" + str(vv) + "]"
                    msg += cardname + ' '
                msg += "\n"    

    if len(below) > 0:
        msg += f"\n其中成功率较低的成员如下：\n"
        for value in below:
            msg += F"{members[value[0]]['name']}[{value[0]}] 等级：{value[2]} 名称：{value[3]} 成功率：{value[1]}\n"
    
    msg = remove_last_enter(msg)
    image = text_to_image(msg, font_size=24, font_path=CFG.FONTPATH)
    image.save(CFG.TEXT2IMG)
    return f"image:{CFG.TEXT2IMG}"

def get_itemname(itemid, items):
    for item in items:
        if itemid == item['id']:
            return item['name']
    return "无法识别的道具"