# ocjoin
import config as CFG
from common import *
import time

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(card)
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
    cmd = "命令：ocjoin"
    des = "功能：用来快速加入当前帮派的OC，该命令会返回建议加入的前三个OC项目，只支持OC2.0。数据规则如下(N为当前最高等级)：\nN等级当前停止状态 >> N等级需要待补人员 >> N-1等级当前停止状态 >> N-1等级需要待补人员 >> 以此类推"
    ex = "例子：q# ocjoin"
    mode = "类型：即时，BSU专属"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(card):
    userid = get_userid_from_card(card)
    sname = get_sname_by_fname(get_faction_from_userid(userid))

    if sname != 'BSU':
        return f"由于API权限限制，此命令为BSU专属命令。"
    
    datas = get_from_url(CFG.FACTION_CRIME_API_URL)
    datas = datas['crimes']

    msg = f"当前共有{len(datas)}组OC在进行中"
    is_stops = []
    need_joins = []
    for data in datas:
        url = "https://www.torn.com/factions.php?step=your#/tab=crimes&crimeId=" + str(data['id'])
        if data['ready_at'] is None or data['ready_at'] < time.time():
                is_stops.append([data['id'], data['difficulty'], data['ready_at'], data['name']])

        if data['ready_at'] is not None and time.time() <= data['ready_at'] < time.time() + 43200:
            needmember = False
            for slot in data['slots']:
                if slot['user_id'] is None:
                    needmember = True
            if needmember:
                need_joins.append([data['id'], data['difficulty'], data['ready_at'], data['name']])

    msg += f"，其中有{len(is_stops)}组OC在停止状态"
    msg += f"，有{len(need_joins)}组OC即将无后补人员。推荐加入：\n"
    final_lists = is_stops + need_joins
    P(f"final:{final_lists}")
    final_lists = sorted(final_lists, key=lambda x: (-x[1], x[2] if x[2] is not None else 0))
    if len(final_lists) >= 3:
        final_lists = final_lists[:3]
    for final_list in final_lists:
        url = "https://www.torn.com/factions.php?step=your#/tab=crimes&crimeId=" + str(final_list[0])
        msg += f"等级{final_list[1]}：{final_list[3]}：{url}\n"

    return remove_last_enter(msg)