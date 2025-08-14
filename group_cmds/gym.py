# GYM 
import config as CFG
from common import *
import datetime
import time

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        msg = shownow()
        send_group_msg(groupid, msg, qqid)
    elif result == 2:
        msg = showplan(params)
        send_group_msg(groupid, msg, qqid)
          
def is_valid_date_format(date_string):
    # 使用正则表达式匹配YYYYMMDD格式的字符串
    pattern = r'^\d{4}\d{2}\d{2}$'
    if re.match(pattern, date_string):
        return True
    else:
        return False
    
def check_params(params):
    ret = ''
    if params is None or len(params) == 0:
          return 1, ret
    elif "-h" in params:
        ret = help()
        return -2, ret
    elif len(params) > 0 and params[:2] != '-d':
        ret = f"该命令只支持 -d"
        return -1, ret
    elif not is_valid_date_format(params[2:]):                
        ret = f"请输入正确格式q# gym -dYYYYMMDD，例如q# gym -d20241212"
        return -1, ret
    else:
        return 2, ret
    
def help():
    cmd = "命令：gym"
    des = "功能：用来查询当前锻炼科技加成情况，可以通过-d参数来预测将来的某天的锻炼科技加成。"
    ex = "例子：q# gym或q# gym -d20251212"
    mode = "类型：即时，BSU专属"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def shownow():
    gyms = get_from_url(CFG.FACTION_UPGRADE_API_URL)
    gyms = gyms['upgrades']
    ret = f"BSU的当前锻炼科技：\n"
            
    for gym in gyms.values():
        if gym['branch'] == 'Steadfast':
            if gym['name'].startswith("Strength"):
                ret += f"STR {gym['level']}%\n"
            if gym['name'].startswith("Speed"):
                ret += f"SPE {gym['level']}%\n"
            if gym['name'].startswith("Defense"):
                ret += f"DEF {gym['level']}%\n"
            if gym['name'].startswith("Dexterity"):
                ret += f"DEX {gym['level']}%\n"
            
    current_timestamp  = int(time.time())
    # 计算初始时间差
    nexttime = CFG.BSU_NEXT_GYM
    time_diff = nexttime - current_timestamp
    # 延迟时间计算
    gymdelay = read_from_file(CFG.BSU_GYMDELAYFILE)
    if gymdelay:
        date_format = "%Y%m%d"
        for everydelay in gymdelay:
            delay_object = datetime.datetime.strptime(everydelay[1], date_format)
            delay_timestamp = delay_object.timestamp()
            if current_timestamp >= delay_timestamp:
                nexttime = nexttime + 86400 * everydelay[0]

    while nexttime <= current_timestamp:
        nexttime += 1209600  # 加上14天的秒数

    # 计算时间差
    time_diff = nexttime - current_timestamp

    # 提取天数、小时数、分钟数和秒数
    days = time_diff // (24 * 60 * 60)
    hours = (time_diff % (24 * 60 * 60)) // (60 * 60)
    minutes = ((time_diff % (24 * 60 * 60)) % (60 * 60)) // 60
    seconds = ((time_diff % (24 * 60 * 60)) % (60 * 60)) % 60

    # 打印结果
    ret += f"下次切换时间：{days}天 {hours}小时 {minutes}分钟 {seconds}秒"
    return ret

def showplan(params):
    gyms = ['Dex+Spd', 'Str+Dex', 'Def+Str', 'Spd+Def']
    date_format = "%Y%m%d"
    date_object = datetime.datetime.strptime(params[2:], date_format)
    next_timestamp = date_object.timestamp()
    nexttime = CFG.BSU_NEXT_GYM
    gymdelay = read_from_file(CFG.BSU_GYMDELAYFILE)
    if gymdelay:
        for everydelay in gymdelay:
            delay_object = datetime.datetime.strptime(everydelay[1], date_format)
            delay_timestamp = delay_object.timestamp()

            if next_timestamp >= delay_timestamp:
                nexttime = nexttime + 86400 * everydelay[0]
    nextgyms = int(((next_timestamp - nexttime) // 1209600 + 1) % 4)
    ret = f"预计{params[2:]}当天的帮派gym加成为{gyms[nextgyms]}"
    return ret