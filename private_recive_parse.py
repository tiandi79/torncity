# private_recive_parse
import config as CFG
from common import *

async def check_parse(qqid, card, text):
    if text == 'help':
        ret = '当前支持的命令：\n' + get_privatecmds_intro()
        send_private_msg(ret, qqid, 'text')
    else:
        cmd, params = get_cmd_from_private_input(text)
        if cmd is not None:
            result = await cmd_load_and_run(get_groupno(), qqid, card, cmd, params, CFG.PRIVATE_CMDS_PATH, 'private_module')
            if result:
                P(f"({qqid}) request for {cmd} with params [{params}]")