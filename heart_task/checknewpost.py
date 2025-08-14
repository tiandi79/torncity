# checknewpost 
import config as CFG
from common import *

async def run(groupid):
    if os.path.exists(CFG.POSTFILE):
        data = read_from_file(CFG.POSTFILE)
        for userid, values in data.items():
            if values['status'] == "on":
                await checknewpost(groupid, userid, int(values['lastposttime']), data)

async def checknewpost(groupid, userid, lastposttime, data):
    url = f"https://api.torn.com/v2/user/{userid}/forumposts?key={CFG.APIKEY}&cat=plain&striptags=true&limit=1&sort=DESC"
    ret = get_from_url(url)
    if ret is None:
        P('API出错', True)
        pass
    else:
        P('checknewpost...', True)
        is_topic = False
        if ret['forumPosts'][0]['is_topic'] == True:
            is_topic = True
        thread_id = ret['forumPosts'][0]['thread_id']
        post_id = ret['forumPosts'][0]['id']
        name = ret['forumPosts'][0]['author']['username']
        if ret['forumPosts'][0]['created_time'] > lastposttime:
            data[userid]['lastposttime'] = int(time.time()) 
            write_to_file(CFG.POSTFILE, data)
            P('update POSTFILE', True)
            posttype = '帖子' if is_topic else '回复'
            msg = f"【通知】{name}发了新{posttype}：https://www.torn.com/forums.php#/p=threads&t={thread_id}&to={post_id}"
            send_group_msg(groupid, msg, 0)