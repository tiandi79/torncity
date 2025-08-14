# feishulib
import time
import config as CFG
from common import *
from aliascmds import cmds
from platlib import load_hbar_plt

#获取OD险多维表格信息    
def get_odinsurance_infos():
    modified_time = 1
    if os.path.exists(CFG.ODINSURANCEFILE):
        modified_time = os.path.getmtime(CFG.ODINSURANCEFILE)

    current_time = time.time()
    if current_time - modified_time > CFG.CACHETIME:
        tat = get_tat(2)
        header = get_header(tat)
        table_id, rev = get_info_from_bitable(CFG.ODINSURANCETOKEN, header, 'OD保险数据总表')
        data = get_record_from_table(CFG.ODINSURANCETOKEN, table_id, header, 'ODINSURANCE')
        write_to_file(CFG.ODINSURANCEFILE, data)
        print('update ODINSURACEFILE from FEISHU')
        return data, current_time
    else:
        data = read_from_file(CFG.ODINSURANCEFILE)    
        print('read ODINSURACEFILE Cache file')  
        return data, modified_time

#获取OD险状态
def get_odinsurance(userid):
    odinfo, update_time = get_odinsurance_infos()
    userid = str(userid)
    if userid in odinfo:
        return odinfo[userid]
    return f"没有查到{userid}的有效投保记录。"

def get_record_from_table(token, table_id, header, filetype):
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{token}/tables/{table_id}/records"
    print(url)
    res = requests.get(url, headers = header)
    content_str = res.content.decode('utf-8')
    records = json.loads(content_str)
    if filetype == 'LTD':
        sflist = []
        if "data" in records:
            items = records['data']['items']
            for item in items:
                name = item['fields']['师父昵称'] + " [" + item['fields']['师父ID'] + "]"
                if "备注" in item['fields']:
                    name += " (" + item['fields']['备注'] + ")"
                sflist.append(name)
        
        return sflist
    elif filetype == 'ODINSURANCE':
        odlist = {}
        if "data" in records:
            items = records['data']['items']
            for item in items:
                year = 2000
                month = 0
                match = re.search(r'(\d{4}) 年 (\d{1,2}) 月', item['fields']['自动续保截止月(含)'][0]['text'])
                if match:
                    year = int(match.group(1))
                    month = int(match.group(2))
                current_date = datetime.datetime.now()

                if current_date.year < year or (current_date.year == year and current_date.month <= month):
                    if item['fields']['保险费'][0]['text'] == '免费参保': 
                        line = f"投保人：{item['fields']['投保人'][0]['text']} 保险费：免费\n"
                    else:
                        line = f"投保人：{item['fields']['投保人'][0]['text']} 保险费：2XAN\n"
                    dt_object = datetime.datetime.fromtimestamp(item['fields']['投保时间'] / 1000)
                    line += f"投保时间：{dt_object.strftime('%Y-%m-%d %H:%M:%S')}\n"
                    line += f"保险生效月：{item['fields']['保险生效月'][0]['text']}\n"
                    line += f"剩余保费数量：{item['fields']['剩余保费数量']}\n"
                    line += f"自动续保：{item['fields']['是否自动续保'][0]['text']}\n"
                    line += f"自动续保截止月(含)：{item['fields']['自动续保截止月(含)'][0]['text']}\n"
                    if 'OD次数' in item:
                        line += f"OD次数：{item['fields']['OD次数']}\n"
                    line += f"OD赔付信息：{item['fields']['OD赔付信息'][0]['text']}\n"
                    if item['fields']['投保人ID'] not in odlist:
                        odlist[item['fields']['投保人ID']] = line
                #print(line)
        return odlist

def get_info_from_bitable(token, header, sheetname):
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{token}/tables"
    res = requests.get(url, headers = header)
    content_str = res.content.decode('utf-8')
    bitable = json.loads(content_str)
    table_id = 0
    rev = 0
    if "data" in bitable:
        items = bitable['data']['items']
        for item in items:
            if item['name'] == sheetname:
                table_id = item['table_id']
                rev = item['revision']
                return table_id, rev
    return None, None

#获取师父多维表格信息    
def get_sflist_infos():
    modified_time = 1
    if os.path.exists(CFG.SFFILE):
        modified_time = os.path.getmtime(CFG.SFFILE)

    current_time = time.time()
    if current_time - modified_time > CFG.CACHETIME:
        tat = get_tat(2)
        header = get_header(tat)
        table_id, rev = get_info_from_bitable(CFG.SFLISTTOKEN, header, '师父队列')
        data = get_record_from_table(CFG.SFLISTTOKEN, table_id, header, 'LTD')
        write_to_file(CFG.SFFILE, data)
        print('update SFfile from FEISHU')
        return data
    else:
        data = read_from_file(CFG.SFFILE)    
        print('read SFcache file')  
        return data

#获取师傅排队位置
def get_sf_position(userid):
    ret = ''
    sflist = get_sflist_infos()
    ret = f"当前共有{len(sflist)}名师傅在排队领徒弟："
    mypos = -1
    mystr = ''
    for index, v in enumerate(sflist):
        if index < 2:
            ret += f"\n{index + 1}: {v}"
        elif index == 2:
            ret += f"\n{index + 1}: {v}\n......\n"
        pattern = r"\[(.*?)\]"
        match = re.search(pattern, v)
        if match and match.group(1) == userid:
            mypos = index
            mystr = f"{index + 1}: {v}\n"
    if mypos > -1:
        ret += mystr
    return ret

def get_perks_from_feishu():
    tat = get_tat()
    header = get_header(tat)
    values = get_sheet_meta(CFG.PERKSFILEID, header, None)

    key = list(values.keys())[0]
    ret = get_sheet(CFG.PERKSFILEID, key, header, "UnformattedValue")

    factions = []
    perks = []
    details = []
    for faction in ret[0][2:]:
        factions.append(faction[0]['text'])
    
    for i in range(2, len(ret)):
        if ret[i][1] == '':
            break
        if ret[i][1] == None:
            continue
        details.append(ret[i][2:])
        #perks.append(ret[i][1:][0].split('\n')[0])
        perks.append(ret[i][1:][0])

    details = [[row[i] for row in details] for i in range(len(details[0]))]
    ret = {'factions': factions, 'data': details, 'perks': perks}
    return ret

def showrw(rws, field, searchid, rel = 2, fname=''):
    data = rws['data']
    status = rws['status']
    count = len(rws['data'])
    value = 0
    name = ''
    msg = ''
    ret = {}
    for index, rw in enumerate(data):
        for members in rw:
            #跳过表格末尾人员不满的情况下的空行
            if members[0] == '':
                continue
            userid = members[0]
                
            if userid not in ret:
                ret[userid] = {}
                ret[userid]['name'] = members[1]
                ret[userid]['zdxqs'] = get_dxqs(status[index], members[2], members[3], members[5], members[6], members[7], members[8], members[9], members[10], members[11])
                ret[userid]['jgq'] = members[3] + members[5] + members[6] + members[7]
                ret[userid]['zdf'] = members[14]
            else:
                ret[userid]['zdxqs'] += get_dxqs(status[index], members[2], members[3], members[5], members[6], members[7], members[8], members[9], members[10], members[11])
                ret[userid]['jgq'] += members[3] + members[5] + members[6] + members[7]
                ret[userid]['zdf'] += members[14]

    if len(ret) > 0:
        for value in ret.values():
            value['cjcqs'] = value['zdxqs'] / count
            value['jgqbz'] = value['jgq'] / value['zdxqs'] if value['zdxqs'] != 0 else 0
            value['cjdf'] = value['zdf'] / count
            value['qjdf'] = value['zdf'] / value['zdxqs'] if value['zdxqs'] != 0 else 0

        if field == 'cjpm':
            filename = load_hbar_plt(ret, fname)
            if filename:
                msg = f"image:{filename}"
        else:
            ret = sort_feishu_data(ret, field, int(searchid), rel)

            for key in ret:
                name = ret[key]['name']
                value = ret[key][field]
                rank = ret[key]['rank']
                msg += f"{rank}：{name}[{key}]最近{CFG.RECENTLY}场{cmds[field]}：{round(value, 2)}\n"
            if len(msg) > 0:
                msg = msg[:-1]
    return msg

def sort_feishu_data(user_list, field, userid, rel = 2):
    sorted_list = dict(sorted(user_list.items(), key=lambda x: x[1][field], reverse=True))
    result_dict = {}
    rank = 1
    for key, value in sorted_list.items():
        value['rank'] = rank
        result_dict[key] = value
        rank += 1
    keys = list(result_dict.keys())
    if userid not in keys:
        P(f"{userid}不存在keys的列表中")
        return

    index = keys.index(userid)
    
    start_index = max(0, index - rel)
    end_index = min(len(keys), index + rel + 1)
    
    result_dict = {k: sorted_list[k] for k in keys[start_index:end_index]}
    return result_dict

def showmoney(rws, searchid):
    data = rws['data']
    if "title" in rws:
        title = rws['title']
    else:
        title = '最后一期'
    for index, rw in enumerate(data):
        for members in rw:
            #跳过表格末尾人员不满的情况下的空行
            if members[0] == int(searchid):
                return f"{members[1]}最近一场在{title[0]}的RW应发奖金金额为{members[21]:,.0f}"
    return '没有任何相关信息\n'

#获取帮战信息
def get_rw_infos(factionname, recent = CFG.RECENTLY, hasmoney = False):
    sname = get_sname_by_fname(factionname)
    factionid = get_factionid_by_fname(factionname)
    file = str(CFG.RWCACHEFILE) + str(factionid) + '.txt'
    modified_time = 1
    if os.path.exists(file):
        modified_time = os.path.getmtime(file)

    current_time = time.time()
    if current_time - modified_time > CFG.CACHETIME:
        groupid = ''
        if CFG.DEBUG_MODE:
            groupid = CFG.TEST_GROUP_ID
        else:
            groupid = CFG.BSU_GROUP_ID
        send_group_msg(groupid, '正在生成' + sname + '的对应数据。。。请稍等！', 0)
        data = get_rw_from_feishu(recent, sname, hasmoney)
        P(data, True)
        if data == None:
            send_group_msg(groupid, '获取数据失败，目标文件可能不存在。', 0)
            return data
            
        write_to_file(file, data)
        P(f"update {file} from FEISHU", True)
        return data
    else:
        data = read_from_file(file)    
        P(f"read {file} file", True)  
        return data
    
def get_rw_from_feishu(recent, sname, hasmoney):
    tat = get_tat()
    header = get_header(tat)
    values = get_sheet_meta(CFG.RWFILEID, header, sname, hasmoney)

    if values == None:
        return None

    sheets_list = {}
    for key in values:
        sheets_list[key] = values[key]
        if len(sheets_list) == recent:
            break

    ret = {'status':[], 'data':[], 'title':[]}
    for key in sheets_list:
        ret['data'].append(get_sheet(CFG.RWFILEID, key, header, "UnformattedValue", "!A27:V126"))
        ret['title'].append(sheets_list[key])
        if isreal(CFG.RWFILEID, key, header):
            ret['status'].append("真打")
        else:
            ret['status'].append("PY")

    return ret

def get_tat(flag = 1):
    if flag == 1:
        post_data = {
            "app_id": CFG.APPID,
            "app_secret": CFG.APPSECRET
        }
    elif flag == 2:
        post_data = {
            "app_id": CFG.APPID2,
            "app_secret": CFG.APPSECRET2
        }
    r = requests.post(CFG.ACCESS_TOKEN_API, data=post_data)
    P(r.json(), True)
    tat = r.json()["tenant_access_token"]
    return tat

def get_header(tat):
    return {"Content-Type": "application/json", "Authorization": "Bearer " + str(tat)}

def get_sheet(file_id, sheet_id, header, type = 'UnformattedValue', range = ''):
    url = f"{CFG.SHEET_API}/{file_id}/values/{sheet_id}{range}?valueRenderOption={type}"
    r = requests.get(url, headers = header)
    json_data = r.json()
    if json_data['code'] == 0 and json_data['msg'] == 'success':
        values = json_data['data']['valueRange']['values']
        return values
    
# 返回字典型,key是sheetid,value是sheet名称    
def get_sheet_meta(file_id, header, sname = None, hasmoney = False):
    url = f"{CFG.SHEET_API}/{file_id}/metainfo"
    r = requests.get(url, headers = header)
    json_data = r.json()

    if json_data['code'] == 0 and json_data['msg'] == 'success':
        kv = {}
        values = json_data['data']['sheets']
        for value in values:
            if sname is not None and sname in value['title']:
                if hasmoney:
                    if ischecked(file_id, value['sheetId'], header) and ismoneyed(file_id, value['sheetId'], header):
                        kv[value['sheetId']] = value['title']
                else:
                    if ischecked(file_id, value['sheetId'], header):
                        kv[value['sheetId']] = value['title']
            elif sname is None:
                kv[value['sheetId']] = value['title']
        return kv
    
def ischecked(file_id, sheetid, header, range = "!P6:P6"):
    # 判断是否已经填完
    values = get_sheet(file_id, sheetid, header, 'UnformattedValue', range)
    if values[0][0] == 1:
        return True
    return False

def ismoneyed(file_id, sheetid, header, range = "!V25:V25"):
    # 判断是否已经分完钱
    values = get_sheet(file_id, sheetid, header, 'UnformattedValue', range)
    if values[0][0] == 0:
        return False
    return True

def isreal(file_id, sheetid, header, range = "!L1:L1"):
    values = get_sheet(file_id, sheetid, header, 'UnformattedValue', range)
    if values[0][0] == '真打' or values[0][0] == 'PY转真打':
        return True
    return False

#获取等效枪数
def get_dxqs(status, dxqs, leave, hosp, assist, fail, dy500, dy1000, dy2500, dy2500up):
    if status == "真打":
        return int(dxqs)
    else:
        return int(leave + hosp + assist + fail * 0.5 + dy500 + dy1000 + dy2500 + dy2500up)
    
def get_en_infos(groupid, flag = 1):
    # 1为热力图， 2为热点图
    modified_time = 1
    if flag == 1:
        if os.path.exists(CFG.ENCACHEFILE):
            modified_time = os.path.getmtime(CFG.ENCACHEFILE)

        current_time = time.time()
        if current_time - modified_time > CFG.CACHETIME:
            send_group_msg(groupid, '正在生成数据。。。请稍等！', 0)
            data = get_en_from_feishu()
            write_to_file(CFG.ENCACHEFILE, data)
            P('update ENfile from FEISHU', True)
            return data
        else:
            data = read_from_file(CFG.ENCACHEFILE)    
            P('read ENcache file', True)  
            return data
    elif flag == 2:
        if os.path.exists(CFG.EN2CACHEFILE):
            modified_time = os.path.getmtime(CFG.EN2CACHEFILE)

        current_time = time.time()
        if current_time - modified_time > CFG.CACHETIME:
            send_group_msg(groupid, '正在生成数据。。。请稍等！', 0)
            data = get_en2_from_feishu()
            write_to_file(CFG.EN2CACHEFILE, data)
            P('update EN2file from FEISHU', True)
            return data
        else:
            data = read_from_file(CFG.EN2CACHEFILE)    
            P('read EN2cache file', True)  
            return data
        
def get_en_from_feishu():
    tat = get_tat()
    header = get_header(tat)
    values = get_sheet_meta(CFG.ENFILEID, header, None)

    key = list(values.keys())[0]
    ret = get_sheet(CFG.ENFILEID, key, header, "UnformattedValue")

    #print(ret)
    factionsline = ret[1]
    factions = []
    for field in factionsline:
        if field != None:
            factions.append(field)

    c = len(factions)
    result = [[0 for _ in range(7)] for _ in range(c)]
    for i in range(c):
        col = 3 + 6 * i
        for j in range(6, 106):
            if ret[j][col] == None:
                continue
            if ret[j][col] >= 13000:
                result[i][0] += 1
            elif ret[j][col] >= 11000:
                result[i][1] += 1
            elif ret[j][col] >= 9000:
                result[i][2] += 1
            elif ret[j][col] >= 7000:
                result[i][3] += 1
            elif ret[j][col] >= 5000:
                result[i][4] += 1
            elif ret[j][col] >= 3000:
                result[i][5] += 1
            else:
                result[i][6] += 1
    returnkv = {'factions': factions, 'data': result}
    return returnkv

def get_en2_from_feishu():
    tat = get_tat()
    header = get_header(tat)
    values = get_sheet_meta(CFG.ENFILEID, header, None)

    key = list(values.keys())[0]
    ret = get_sheet(CFG.ENFILEID, key, header, "UnformattedValue")

    #print(ret)
    factionsline = ret[1]
    factions = []
    for field in factionsline:
        if field != None:
            factions.append(field)

    c = len(factions)
    result = {}
    for i in range(c):
        col = 3 + 6 * i
        for j in range(6, 106):
            if ret[j][col] == None:
                continue
            en = ret[j][col]
            userid = ret[j][col -2]
            name = ret[j][col - 1]
            faction =  factions[i]
            rank = ret[j][col - 3] 
            if faction not in result:
                result[faction] = []  
            result[faction].append([userid, name, en, rank])

    return result