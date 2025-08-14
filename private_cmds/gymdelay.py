# gymdelay
from common import *

async def run(groupid, qqid, card, params):
    result, msg, days, afterday = check_params(params)
    if result < 0:
        send_private_msg(msg, qqid, 'text')
    else:
        show(groupid, result, qqid, days, afterday)

def check_params(params):
    ret = ''
    if params is None or len(params) == 0:
        return 1, '', None, None
    elif "-h" in params:
        ret = help()
        return -2, ret, None, None
    else:
        pattern = r"^(\d+) (\d{8})$"
        match = re.match(pattern, params)
        if match:
            return 2, '', match.group(1), match.group(2)
        else:
            return -1, "格式错误，请用gymdelay [顺延天数] [指定某天后执行]，如'gymdelay 7 20241101'表示20241101这天之后帮派gym需要顺延7天", None, None
    
def help():
    cmd = "命令：gymdelay"
    des = "功能：用来设置节假日引起的帮派gym锻炼加成延迟，格式为gymdelay [顺延天数] [指定某天后执行]"
    ex = "例子：gymdelay 7 20241101 表示20241101这天之后帮派gym需要顺延7天"
    mod = "类型：BSU专属"
    return cmd + '\n' + des + '\n' + ex + '\n' + mod

def show(groupid, result, qqid, days, delaydate):
    if result == 1:
        delaytxt = read_from_file(CFG.BSU_GYMDELAYFILE)
        if delaytxt is None:
            ret = '当前没有顺延记录。'
        else:
            ret = '当前有以下需要顺延的记录：\n'
            for value in delaytxt:
                ret += f"{value[1]}之后需要顺延{value[0]}天。\n"
        send_private_msg(remove_last_enter(ret), qqid, 'text')
    elif result == 2:
        thisdata = [[int(days), delaydate]]
        delaytxt = read_from_file(CFG.BSU_GYMDELAYFILE)
        if delaytxt is None:
            write_to_file(CFG.BSU_GYMDELAYFILE, thisdata)
            send_private_msg('OK', qqid, 'text')
        else:
            delaytxt.append([int(days), delaydate])
            write_to_file(CFG.BSU_GYMDELAYFILE, delaytxt)
            send_private_msg('OK', qqid, 'text')
        ret = f"【系统】帮派gym加成切换将在{delaydate}之后顺延{days}天。"
        send_group_msg(groupid, ret, 0)