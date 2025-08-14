# samecard
from common import *

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_group_msg(groupid, msg, qqid)
    elif result == 1:
        text = show(groupid)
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
    cmd = "命令：samecard"
    des = "功能：用来查询当前QQ群名片重名的情况"
    ex = "例子：q# samecard"
    mode = "类型：即时"
    return cmd + '\n' + des + '\n' + ex + '\n' + mode

def show(groupid):
    url = "http://127.0.0.1:3000/get_group_member_list"
    res = requests.post(url, json={
        'group_id': groupid,
    })
    content_str = res.content.decode('utf-8')
    qqinfos = json.loads(content_str)
        
    if qqinfos['status'] != 'ok':
        ret = '查询错误!'
    else:
        qqinfos = qqinfos['data']
        card_dict = {}
        ret = ''

        for d in qqinfos:
            pattern = r"\[(\d+)\]"
            match = re.search(pattern, d['card'])
            if match:
                card_content = match.group(1)
                if card_content not in card_dict:
                    card_dict[card_content] = []
                card_dict[card_content].append(d)

        has_flag = False
        for content, dicts in card_dict.items():
            if len(dicts) > 1:
                has_flag = True
                for value in dicts:
                    ret += f"QQ: {value['user_id']}，昵称：{value['nickname']}，名片：{value['card']}\n"
        if has_flag == False:
            ret = '当前没有发现六耳。'
        else:
            ret = '当前逮住以下几只六耳：\n' + ret
    return remove_last_enter(ret)