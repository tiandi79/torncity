# set
from common import *

async def run(groupid, qqid, card, params):
    result, msg, field, value = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(qqid, card, field, value)
        if text.startswith("image:"):
            send_group_msg(groupid, '', qqid, 'image', text[6:])
        else:
            send_group_msg(groupid, text, qqid)

def check_params(params):
    ret = ''
    if "-h" in params or len(params) == 0:
        ret = help()
        return -2, ret, '', 0
    elif params.startswith("combat_output"):
        pattern = r"^combat_output ([12])$"
        match = re.match(pattern, params)
        if not match:
            ret = "combat_output 的值错误！"
            return -1, ret, '', 0
        else:
            return 1, ret, 'combat_output', match.group(1)
    
def help():
    cmd = "命令：set"
    des = "功能：用来设置用户的变量配置, 当前可以使用的参数：combat_output"
    ex = "例子：q# set combat_output [1|2] 设置战斗输出描述，1为常规，2为简单"
    mode = "类型：无"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(qqid, card, field, value):
    userid = get_userid_from_card(card)
    update_user_setting(qqid, field, value, userid)
    return "OK."
