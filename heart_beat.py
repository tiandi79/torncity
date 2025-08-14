import config as CFG
from common import *
import asyncio
import group_recive_parse as GRP
import private_recive_parse as PRP

def starttask():
    P('start ty')
    groupid = get_groupno()
    send_group_msg(CFG.TEST_GROUP_ID, '【系统】天眼重新加载完成。', 0)
    asyncio.create_task(heart(groupid))
    
def closetask():
    P('close ty')
    groupid = get_groupno()
    send_group_msg(CFG.TEST_GROUP_ID, '【系统】天眼正在关闭。。。', 0)

async def heart(groupid):
    while True:  
        P('heart_beat...', True)
        try:
            await heart_load_and_run(groupid, CFG.HEART_TASK_PATH, 'heart_module')
        except Exception as e:
            P(f"心跳发生错误: {e}")
        await asyncio.sleep(60)  

async def process(data):
    #P(data, True)
    if 'message_type' not in data:
        return
    
    qqid = data.get('user_id', '')
    mtype = data.get('message_type', '')
    card = data['sender'].get('card', '')
    text = data.get('raw_message', '')
    groupid = data.get('group_id', '')
    groupno = get_availble_group()

    if mtype == 'group' and groupid in groupno:
        await GRP.check_parse(groupid, qqid , card, text)
    elif mtype == 'private':
        await PRP.check_parse(qqid , card, text)
    