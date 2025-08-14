#ta 
import config as CFG
from common import *
from platlib import load_scatter_plt
from heart_task.update_pp import getmembers

async def run(groupid, qqid, card, params):
    result, msg, searchid = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = await show(card, searchid, groupid, qqid)
        if text.startswith("image:"):
            send_group_msg(groupid, '', qqid, 'image', text[6:])
        else:
            send_group_msg(groupid, text, qqid)

def check_params(params):
    ret = ''
    if params is None or len(params) == 0:
        ret = f"该命令必须指定-id"
        return -1, ret, 0
    elif "-h" in params:
        ret = help()
        return -2, ret, 0
    elif params[:3] != '-id':
        ret = f"该命令只支持 -id"
        return -1, ret, 0
    elif not (params[3:]).isdigit():                
        ret = f"请输入正确格式q# ta -id[factionid]，例如q# ta -id11796"
        return -1, ret, 0
    else:
        return 1, ret, params[3:]
    
def help():
    cmd = "命令：ta"
    des = "功能：查询指定帮派成员的活跃度，该命令必须指定-id参数"
    ex = "例子：q# ta -id11796"
    mode = "类型：缓存"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

async def show(card, searchid, groupid, qqid):
    userid = get_userid_from_card(card)
    fname = get_faction_from_userid(userid)
    factionid = get_factionid_by_fname(fname)

    if str(searchid) == str(factionid):
        return '查自己帮派请用useractivity命令'
    
    target_file = f"{CFG.TARGETMEMBERS_PATH}\membersinfo{searchid}.txt"
    
    members = get_membersinfo_from_userid(userid)
    target = ''

    if os.path.exists(target_file):
        modified_time = os.path.getmtime(target_file)
        islock = os.path.exists(CFG.TARGETLOCKFILE)
        target = ''
        current_time = time.time()
        if (current_time - modified_time > CFG.CACHETIME):
            if islock == False:
                send_group_msg(groupid, '正在生成对手数据。。。请稍等！', qqid)
                write_to_file(CFG.TARGETLOCKFILE, '0')
                processed_data = getmembers(searchid)
                if processed_data is None:
                    return '帮派ID错误'
                P(f"update {target_file} from API")   
                write_to_file(target_file, processed_data)
                target = processed_data
                try:
                    os.remove(CFG.TARGETLOCKFILE)
                    P(f"LOCK文件{CFG.TARGETLOCKFILE}删除成功。")
                except OSError as e:
                    P(f"删除LOCK文件时出错: {e}")
            else:
                return '对手数据正在生成中。。。请稍等！'
        else:
            target = get_membersinfo_from_factionid(searchid, True)
    else:
        islock = os.path.exists(CFG.TARGETLOCKFILE)
        if islock:
            return '对手数据正在生成中。。。请稍等！'
        else:
            send_group_msg(groupid, '正在生成对手数据。。。请稍等！', qqid)
            write_to_file(CFG.TARGETLOCKFILE, '0')
            processed_data = await getmembers(searchid)
            if processed_data is None:
                return '帮派ID错误'
            P(f"update {target_file} from API")   
            write_to_file(target_file, processed_data)
            target = processed_data
            try:
                os.remove(CFG.TARGETLOCKFILE)
                P(f"LOCK文件{CFG.TARGETLOCKFILE}删除成功。")
            except OSError as e:
                P(f"删除LOCK文件时出错: {e}")
        
    target_fname = get_fname_from_file(target_file)
    file = load_scatter_plt(members, '', target_fname, target, fname)
    #print(f"members:{members}")
    return f"image:{file}"
        