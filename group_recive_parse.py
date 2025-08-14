#group_recive_parse
import config as CFG
from common import *
from pplib import cmd_load_in_pp

async def check_parse(groupid, qqid, card, text):
    if text.startswith(CFG.PREKEY):
        if not check_card(card):
            msg = "请先将名片修改为：游戏内名称[游戏内ID]"
            send_group_msg(groupid, msg, qqid)
        elif text == CFG.PREKEY:
            msg = '当前支持的命令：\n' + get_groupcmds_intro() + "\n--\n说明1：可以通过h参数来获得该命令的更多帮助，例q# 活跃 -h\n说明2：personalstats下的参数均可作为命令"
            send_group_msg(groupid, msg, qqid)
        else:
            cmd = get_cmd_from_input(text)
            if cmd:
                params = text[3 + len(cmd):]
                cmd = get_real_cmd(cmd)  
                P(f"cmd:{cmd}", True)
        
                if len(params) > 1:
                    params = params[1:] 
                P(f"{card}({qqid}) request for {cmd} with params [{params}]")
                result = await cmd_load_and_run(groupid, qqid, card, cmd, params, CFG.GROUP_CMDS_PATH, 'group_module')
                if result == False:
                    result = await cmd_load_in_pp(groupid, qqid, card, cmd, params)
                    if result == False:
                        msg = f"[{cmd}]命令错误。"
                        send_group_msg(groupid, msg, qqid)          
