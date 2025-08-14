# detectposton
from common import *

async def run(groupid, qqid, card, params):
    result, msg, userid = check_params(params)
    if result < 0:
        send_private_msg(msg, qqid, 'text')
    elif result:
        msg = show(result, userid, qqid, groupid)
        send_private_msg(msg, qqid, 'text')

def check_params(params):
    if params is None or len(params) == 0:
        return 1, '', 0
    elif "-h" in params:
        ret = help()
        return -2, ret, 0
    elif len(params) > 0 and params[:3] != '-id':
        ret = f"该命令只支持 -id"
        return -1, ret, 0
    elif not (params[3:]).isdigit():                
        ret = f"请输入正确格式detectposton -id[userid]，例如detectposton -id1"
        return -1, ret, 0
    else:
        return 2, '', int(params[3:])
    
def help():
    cmd = "命令：detectposton"
    des = "功能：用来监控指定用户的论坛新帖子，格式为detectposton -id[userid]"
    ex = "命令：detectposton -id1"
    return cmd + '\n' + des + '\n' + ex

def show(result, userid, qqid, groupid):
    if result == 1:
        ret = '当前监控的ID：'
        if os.path.exists(CFG.POSTFILE):
            data = read_from_file(CFG.POSTFILE)
            for userid, values in data.items():
                if values['status'] == 'on':
                    ret += str(userid) + ','
            if ret[-1] == ",":
                ret = ret[:-1]
    elif result == 2:
        data = {}
        if os.path.exists(CFG.POSTFILE):
            data = read_from_file(CFG.POSTFILE)
            if str(userid) in data:
                if data[str(userid)]['status'] == 'on':
                    ret = '该用户已经在监控中。'
                    return ret

        data[userid] = {'status':'on', 'lastposttime': int(time.time())}
        write_to_file(CFG.POSTFILE, data)
        P('update POSTFILE', True)
        ret = 'OK.'
        send_group_msg(groupid, f"【系统】已添加ID为{userid}的用户的论坛帖子监控", 0)
    return ret
            



            
