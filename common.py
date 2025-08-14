# common
import aiohttp
import config as CFG
import datetime
import time
import requests
import os
import glob
import json
import re
import importlib.util
from aliascmds import cmds
from PIL import Image, ImageDraw, ImageFont
from ftplib import FTP, error_perm

def remove_last_enter(inputstring):
    if inputstring[-1] == "\n":
        return inputstring[:-1]
    else:
        return inputstring
    
def sort_and_slice_user_data(user_list, field, userid, rel, type):
    if type == 'show':
        sorted_users = sorted(user_list.items(), key=lambda x: x[1][field], reverse=True)
        result = []
        index = -1
        for i, (uid, data) in enumerate(sorted_users):
            if uid == userid:
                index = i
                break
        if index != -1:
            start = max(0, index - rel)
            end = min(index + rel + 1, len(sorted_users))
            sliced_users = sorted_users[start:end]
            for i, (uid, data) in enumerate(sliced_users):
                rank = sorted_users.index((uid, data)) + 1
                if field == 'crimes_rank':
                    field = 'nnb'
                result.append((uid, data['name'], data[field], rank))
        return result
    elif type == 'showyt':
        if field == 'crimes_rank':
            sorted_users = sorted(user_list.items(), key=lambda x: x[1][field], reverse=False)
        else:
            sorted_users = sorted(user_list.items(), key=lambda x: x[1][field], reverse=True)
        result = []
        index = -1
        for i, (uid, data) in enumerate(sorted_users):
            if uid == userid:
                index = i
                break
        if index != -1:
            start = max(0, index - rel)
            end = min(index + rel + 1, len(sorted_users))
            sliced_users = sorted_users[start:end]
            for i, (uid, data) in enumerate(sliced_users):
                rank = sorted_users.index((uid, data)) + 1
                if field == 'crimes_rank':
                    result.append((uid, data['name'], data['nnb'], rank))
                else:
                    result.append((uid, data['name'], "", rank))
        return result

def read_user_setting(qqid, field, userid = None):
    if os.path.exists(CFG.USERSETTINGS):
        usersettings = read_from_file(CFG.USERSETTINGS)  
        if userid is not None:
            for usersetting in usersettings.values():
                if 'userid' in usersetting and usersetting['userid'] == userid and field in usersetting:
                    return usersetting[field]
            return None
        if str(qqid) in usersettings:
            usersetting = usersettings[str(qqid)]
            if field in usersetting:
                return usersetting[field]
            
def update_user_setting(qqid, field, value, userid):
    if os.path.exists(CFG.USERSETTINGS):
        usersettings = read_from_file(CFG.USERSETTINGS)
        if str(qqid) in usersettings:
            usersettings[str(qqid)][field] = value
            usersettings[str(qqid)]['userid'] = userid
        else:
            usersetting = {'userid': userid, field : value}
            usersettings[str(qqid)] = usersetting
        write_to_file(CFG.USERSETTINGS, usersettings)
    else:
        usersettings = {}
        usersetting = {'userid': userid, field : value}
        usersettings[str(qqid)] = usersetting
        write_to_file(CFG.USERSETTINGS, usersettings)

def read_allusers_setting(field, type = 'qqid'):
    if os.path.exists(CFG.USERSETTINGS):
        usersettings = read_from_file(CFG.USERSETTINGS)
        ret = {}
        for user, values in usersettings.items():
            if field in values:
                if type == 'qqid':
                    ret[user] = values[field]
                elif type == 'userid' and 'userid' in values:
                    ret[values['userid']] = values[field]
        return ret

def get_position_cname(position):
    if position in CFG.FACTION_POSIONS.keys():
        return CFG.FACTION_POSIONS[position]
    return ""

#获取BS信息    
def get_bs_infos():
    modified_time = 1
    if os.path.exists(CFG.BSFILE):
        modified_time = os.path.getmtime(CFG.BSFILE)

    current_time = time.time()
    if current_time - modified_time > CFG.CACHETIME:
        data = get_bs_from_yata()
        write_to_file(CFG.BSFILE, data)
        P('update BSfile from YATA')
        return data
    else:
        data = read_from_file(CFG.BSFILE)    
        P('read BScache file')  
        return data
    
def get_bs_from_yata():
    ret = get_from_url(CFG.FACTION_BS_URL, headers = None, json = False)
    content_str = ret.content.decode('utf-8')
    members = json.loads(content_str)
    members = members["members"]
    return members

def single_len(string):
    tab_len = string.count('\t')*4
    cn_len = len(re.findall(r'[\u4e00-\u9fa5]', string))*2
    other_len = len(re.findall(r'[^\t\u4e00-\u9fa5]', string))
    return tab_len + cn_len + other_len

def text_to_image(text, font_size=24, image_width=600, font_path=None, image_height=200, background_color=(255, 255, 255), text_color=(0, 0, 0)):
    row_size = 2
    column_size = 10
    # 加载字体
    font = ImageFont.truetype(font_path, font_size) if font_path else ImageFont.load_default()

    # 计算文本行数和行高
    lines = text.split('\n')
    row_num = len(lines)
    line_max = max(lines, key = single_len)
    left, top, right, bottom = font.getbbox(line_max)
    
    image_height = (bottom + row_size) * row_num + 10
    image_width = column_size * 2 + right

    # 创建空白图像
    image = Image.new("RGB", (image_width, image_height), background_color)
    draw = ImageDraw.Draw(image)
    draw.text((10, 10), text, font=font, fill=text_color)
    
    return image

def get_fname_by_factionid(factionid):
    if str(factionid) in CFG.SMTH_FACTIONS:
        return CFG.SMTH_FACTIONS[str(factionid)]['fname']
        
def get_sname_by_fname(fname):
    for faction in CFG.SMTH_FACTIONS.values():
        if faction['fname'] == fname:
            return faction['sname']
        
def get_sname_by_name(name):
    for faction in CFG.SMTH_FACTIONS.values():
        if faction['name'] == name:
            return faction['sname']
        
def get_factionid_by_fname(fname):
    for id, faction in CFG.SMTH_FACTIONS.items():
        if faction['fname'] == fname:
            return id

def get_userid_from_card(input_string):
    pattern = r"\[(\d+)\]"
    match = re.search(pattern, input_string)
    if match:
        value = match.group(1)
        return value
    else:
        return None
    
def get_username_from_card(input_string):
    match = re.search(r'\s*([^\[\]]+)\s*\[', input_string)
    if match:
        result = match.group(1).strip()
        return result
    else:
        return None

def get_membersinfo_from_userid(userid):
    file_pattern = os.path.join(CFG.CACHE_FILE_PATH, 'membersinfo*.txt')
    txt_files = glob.glob(file_pattern)
    for file in txt_files:
        content = read_from_file(file)
        if userid in content:
            return content
    return None

def get_fname_from_file(file):
    if os.path.exists(file):
        content = read_from_file(file)
        for value in content.values():
            print(f"value:{value}")
            return value['faction_name']
    else:
        return None

def get_membersinfo_from_factionid(factionid, target = False):
    if target == True:
        file = os.path.join(CFG.TARGETMEMBERS_PATH, 'membersinfo' + str(factionid) + '.txt')
    else:
        file = os.path.join(CFG.CACHE_FILE_PATH, 'membersinfo' + str(factionid) + '.txt')
    content = read_from_file(file)
    return content

def get_faction_from_userid(userid):
    file_pattern = os.path.join(CFG.CACHE_FILE_PATH, 'membersinfo*.txt')
    txt_files = glob.glob(file_pattern)
    for file in txt_files:
        content = read_from_file(file)
        if userid in content:
            return content[userid]['faction_name']
    return None

def get_real_cmd(cmd):
    for key, val in cmds.items():
        if val == cmd:
            return key
    else:
        return cmd

def get_cmd_alias(cmd):
    for key, val in cmds.items():
        if key == cmd:
            return val
    else:
        return cmd

def get_groupcmds_intro():
    cmds_intro = ''
    for filename in os.listdir(CFG.GROUP_CMDS_PATH):
        if filename.endswith(".py"):
            file = filename[:-3]
            cmd_alias = get_cmd_alias(file)
            cmds_intro += cmd_alias + ' '
    return cmds_intro

def get_privatecmds_intro():
    cmds_intro = ''
    for filename in os.listdir(CFG.PRIVATE_CMDS_PATH):
        if filename.endswith(".py"):
            file = filename[:-3]
            cmds_intro += file + ' '
    return cmds_intro

async def cmd_load_and_run(groupid, qqid, card, cmd, params, path, module_name):
    filename = cmd + '.py'
    if filename in os.listdir(path):
        task_path = os.path.join(path, filename)
                    
        spec = importlib.util.spec_from_file_location(module_name, task_path)
        if spec is not None:
            task_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(task_module)
 
            await task_module.run(groupid, qqid, card, params)
            return True
        else:
            P(f"Failed to load module for file: {filename}")
            return False
    else:
        return False

async def heart_load_and_run(groupid, path, module_name):
    for filename in os.listdir(path):
        if filename.endswith(".py"):
            task_path = os.path.join(path, filename)
                    
            spec = importlib.util.spec_from_file_location(module_name, task_path)
            if spec is not None:
                task_module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(task_module)
 
                await task_module.run(groupid)
            else:
                P(f"Failed to load module for file: {filename}")

def get_groupno():
    if CFG.DEBUG_MODE:
        return CFG.TEST_GROUP_ID
    else:
        return CFG.BSU_GROUP_ID

def get_cmd_from_input(input_string):
    #pattern = r"^q#\s(\S+)(?:\s([\w]+))*(?:\s(-[\w]+))*$"
    pattern = r'^q#\s(\S+)(?:\s*.*?)$'
    match = re.match(pattern, input_string)
    if match:
        return match.group(1)
    else:
        return False
    
def get_cmd_from_private_input(input_string):
    pattern = r'^(\S+)(?:\s(.*))?$'
    match = re.match(pattern, input_string)
    if match:
        return match.group(1), match.group(2)
    else:
        return None, None

def check_card(input_string):
    pattern = r"\[\d+\]"
    match = re.search(pattern, input_string)
    if match:
        return True
    else:
        return False
    
def get_availble_group():
    if CFG.DEBUG_MODE:
        groupno = CFG.TEST_GROUP_ID
    else:
        groupno = CFG.BSU_GROUP_ID
    return [groupno]

def P(msg, debug = False):
    current_time = datetime.datetime.now().strftime("%Y-%m-%d:%H:%M:%S")
    if debug == False or (debug and CFG.DEBUG_MODE):
        print(f"{current_time}: {msg}")

def get_tornapi_header(faction):
    header = None
    if faction == 'BSU':
        header = {'accept': 'application/json','Authorization': 'ApiKey ' + CFG.APIKEY}
    return header

def get_from_url(url, headers = None, json = True):
    res = requests.get(url, headers = headers)
    if res.status_code == 200:
        if json:
            try:
                json_data = res.json()
                return json_data
            except json.JSONDecodeError as e:
                print("Error decoding JSON:", e)
        else:
            return requests.get(url)
        
async def async_get_from_url(url, headers = None):
    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers = headers) as response:
            data = await response.text()
            json_data = json.loads(data)  # 将数据转换为 JSON
            return json_data
        
def read_from_file(file_path):
    if os.path.exists(file_path):
        with open(file_path, 'r') as file:
            data = file.read()
        parsed_data = json.loads(data)
        return parsed_data
    else:
        return None
    
def write_to_file(file_path, data):
    json_data = json.dumps(data)
    with open(file_path, 'w') as file:
        file.write(json_data)

def sendfiletoftp(localfilepath, remotefile):
    ftp_host = 'www.tiandiyoyo.com'
    ftp_user = ''
    ftp_password = ''

    # 本地文件路径
    local_file_path = localfilepath
    # 远程FTP路径
    remote_file_path = remotefile

    # 连接到FTP服务器
    ftp = FTP(ftp_host)
    ftp.login(user=ftp_user, passwd=ftp_password)

    # 以二进制模式打开本地文件并上传到FTP服务器
    with open(local_file_path, 'rb') as file:
        try:
            ftp.cwd('www.tiandiyoyo.com/torn')
            ftp.storbinary(f'STOR {remote_file_path}', file)
            print(f"文件 '{local_file_path}' 已成功上传到FTP服务器上的路径 '{remote_file_path}'")
            ftp.quit()
            return "https://www.tiandiyoyo.com/torn/" + remotefile
        except error_perm as e:
            print(f"文件上传失败: {e}")
            ftp.quit()
            return f"文件上传失败: {e}"

def send_group_msg(groupid, text, qqid, type = 'text', file = '', message_id = 0):    
    url = "http://127.0.0.1:3000/send_group_msg"
    ret = None
    if type == 'text':
        ret = requests.post(url, json={
            'group_id': groupid,
            'message': [{
                'type': 'text',
                'data': {
                    'text': f"{text}\n"
                }
            },{
                'type': 'at',
                'data': {
                    "qq": f"{qqid}"
                }
            }
            ]
        })
    elif type == 'image':
        ret = requests.post(url, json={
            'group_id': groupid,
            'message': [{
                'type': 'image',
                'data': {
                    'file': f"{file}"
                }
            }
            ]
        })
    elif type == 'forward':
        ret = requests.post(url, json={
            'group_id': groupid,
            'message': [{
                'type': 'node',
                'data': {
                    'id': message_id
                }
            }
            ]
        })
    return ret

def send_private_msg(text, qqid, type = 'text', file = ''):   
    url = "http://127.0.0.1:3000/send_private_msg"
    ret = None
    if type == 'text':
        ret = requests.post(url, json={
            'user_id': qqid,
            'group_id': CFG.TEST_GROUP_ID,
            'message': [{
                'type': 'text',
                'data': {
                    'text': f"{text}\n"
                }
            }]
        })
    elif type == 'image':
        ret = requests.post(url, json={
            'user_id': qqid,
            'message': [{
                'type': 'image',
                'data': {
                    'file': f"{file}"
                }
            }
            ]
        })
    return ret