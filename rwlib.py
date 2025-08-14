# rwlib
import datetime
import config as CFG
import matplotlib
import matplotlib.pyplot as plt
import copy
from common import *
import time
from platlib import load_chain_plt

def get_chainreport(id, userid, members, header):
    file = ''
    url = f"https://api.torn.com/v2/faction/{id}/chainreport"
    datas = get_from_url(url, header)
    file = load_chain_plt(userid, members, datas, id)
    return file

def fieldformat(q, p):
    t = q * p
    return f"X {q} ({t:,.0f})"

def dicttolist(awarditems, awarditems_new, tradeinfo):
    mylist = []
    amount1 = 0
    amount2 = 0
    q1 = 0
    q2 = 0
    amount3 = 0
    amount4 = 0
    q3 = 0
    q4 = 0
    for key, value in awarditems.items():
        keys = list(value.keys())
        change1 = ''
        change2 = ''
        if key in tradeinfo:
            change1 = '+' + str(tradeinfo[key][keys[0]]) if tradeinfo[key][keys[0]] > 0 else str(tradeinfo[key][keys[0]])
            change2 = '+' + str(tradeinfo[key][keys[1]]) if tradeinfo[key][keys[1]] > 0 else str(tradeinfo[key][keys[1]])
        l = [key, fieldformat(value[keys[0]], value[keys[2]]), fieldformat(value[keys[1]], value[keys[2]]), \
             fieldformat(awarditems_new[key][keys[0]], awarditems_new[key][keys[2]]) + ' ' + change1, fieldformat(awarditems_new[key][keys[1]], awarditems_new[key][keys[2]]) + ' ' + change2, '{:,.0f}'.format(value[keys[2]])]
        q1 += value[keys[0]]
        q2 += value[keys[1]]
        amount1 += value[keys[0]] * value[keys[2]]
        amount2 += value[keys[1]] * value[keys[2]]
        q3 += awarditems_new[key][keys[0]]
        q4 += awarditems_new[key][keys[1]]
        amount3 += awarditems_new[key][keys[0]] * value[keys[2]]
        amount4 += awarditems_new[key][keys[1]] * value[keys[2]]
        mylist.append(l)
    mylist.append(['', "X " + str(q1) + " (" + '{:,.0f}'.format(amount1) + ")", "X" + str(q2) + " (" + '{:,.0f}'.format(amount2) + ")", "X " + str(q3) + " (" + '{:,.0f}'.format(amount3) + ")", "X" + str(q4) + " (" + '{:,.0f}'.format(amount4) + ")", ''])
    return mylist

def print_status(awards):
    total0 = 0
    total1 = 0
    name0 = ''
    name1 = ''
    for award, data in awards.items():
        keys_list = list(data.keys())
        itemtotal0 = data['tt'] * data[keys_list[0]]
        itemtotal1 = data['tt'] * data[keys_list[1]]
        total0 += itemtotal0
        total1 += itemtotal1
        name0 = keys_list[0]
        name1 = keys_list[1]
        print(f"{award}: {keys_list[0]} X {data[keys_list[0]]}({itemtotal0:,.0f}) , {keys_list[1]} X {data[keys_list[1]]}({itemtotal1:,.0f}) , TT: {data['tt']:,.0f}")
    print(f"{name0} total: {total0:,.0f}, {name1} total: {total1:,.0f}")

def pytrade(rwkv, allmoney, mypercent, myname, yourname, mymoney, yourmoney):
    allowcy = 50000000  #浮动上限
    max_recieve_heavey = 2 / 5  #我方重箱子接收比例
    #print(rwkv)
    myplanmoney = int(allmoney * mypercent / 100)
    yourplanmoney = allmoney - myplanmoney
    if abs(mymoney - myplanmoney) <= allowcy:
        print('按双方目前箱子数量以及PY结果，不需要交易。')
    else:
        awarditems = {'Heavy Arms Cache': {myname:0, yourname:0, 'tt':0}, 'Armor Cache': {myname:0, yourname:0, 'tt':0}, 'Medium Arms Cache': {myname:0, yourname:0, 'tt':0}, 'Melee Cache': {myname:0, yourname:0, 'tt':0}, 'Small Arms Cache': {myname:0, yourname:0, 'tt':0}}
        for faction, factionitems in rwkv.items():
            for itemid, item in factionitems.items():
                awarditems[item['name']][faction] = item['quantity']
                awarditems[item['name']]['tt'] = item['TT']
        print_status(awarditems)

        print(f"实际收入：{myname}: {mymoney:,.0f}")
        print(f"实际收入：{yourname}: {yourmoney:,.0f}")
        print(f"双方箱子合计收入：{allmoney:,.0f}")
        myplanmoney = int(allmoney * mypercent / 100)
        yourplanmoney = allmoney - myplanmoney

        print(f"我方预期收入: {myplanmoney:,.0f}({mypercent}%)")
        print(f"对方预期收入: {yourplanmoney:,.0f}({(100-mypercent)}%)")
        isendu = mymoney - myplanmoney
        awarditems_new = copy.deepcopy(awarditems)
        if isendu > 0:
            isendu += allowcy
            for itemname, data in awarditems_new.items():
                while isendu > 0 and data[myname] > 0:
                    if data["tt"] <= isendu:
                        data[myname] -= 1
                        data[yourname] += 1
                        isendu -= data["tt"]
                    else:
                        break
        else:
            usendme = -isendu
            usendme += allowcy
            heavy_count = 0
            for itemname, data in awarditems_new.items():
                while usendme > 0 and data[yourname] > 0:
                    if itemname == 'Heavy Arms Cache':
                        heavy_count += 1
                        if heavy_count > int(data[yourname] * max_recieve_heavey):
                            break
                    if data["tt"] <= usendme:
                        data[yourname] -= 1
                        data[myname] += 1
                        usendme -= data["tt"]
                    else:
                        break

        print_status(awarditems_new)

        tradeinfo = {}
        for key, value in awarditems_new.items():
            if value[myname] > awarditems[key][myname]:
                if key not in tradeinfo:
                    tradeinfo[key] = {}
                tradeinfo[key][myname] = value[myname] - awarditems[key][myname]
                tradeinfo[key][yourname] = awarditems[key][myname] - value[myname]
                tradeinfo[key]['tt'] = value['tt']
            elif value[myname] < awarditems[key][myname]:
                if key not in tradeinfo:
                    tradeinfo[key] = {}
                tradeinfo[key][myname] = value[myname] - awarditems[key][myname]
                tradeinfo[key][yourname] = awarditems[key][myname] - value[myname]
                tradeinfo[key]['tt'] = value['tt']
        print("以下是交易信息：")
        print_status(tradeinfo)
        tradeinfolist = dicttolist(awarditems, awarditems_new, tradeinfo)
        print(tradeinfolist)
        cols = ['', myname, yourname, myname, yourname, '']
        tradeinfolist.insert(0, cols)
        titlelist = [['Name', 'Before', 'After', 'TT']]
        matplotlib.use('agg')
        plt.subplots(figsize=(10, 6))  # 设置图片大小
        titletable = plt.table(cellText=titlelist, cellLoc='center', loc='upper left')
        titletable.auto_set_font_size(False)
        titletable.set_fontsize(9)
        cell_dict = titletable.get_celld()
        cell_dict[(0, 0)].set_width(0.15)  
        cell_dict[(0, 0)].set_height(0.13)
        cell_dict[(0, 1)].set_width(0.38)
        cell_dict[(0, 1)].set_height(0.13)
        cell_dict[(0, 2)].set_width(0.38)
        cell_dict[(0, 2)].set_height(0.13)
        cell_dict[(0, 3)].set_width(0.12)   
        cell_dict[(0, 3)].set_height(0.13) 

        table = plt.table(cellText=tradeinfolist, cellLoc='center', loc='upper left', bbox = [0.02, -0.1, 1.03, 0.95])
        table.auto_set_font_size(False)
        table.set_fontsize(9)
        
        # 调整列宽
        cell_dict = table.get_celld()
        for i in range(len(tradeinfolist)):  
            cell_dict[(i, 0)].set_width(0.15)  
            cell_dict[(i, 1)].set_width(0.19) 
            cell_dict[(i, 2)].set_width(0.19)
            cell_dict[(i, 3)].set_width(0.19)
            cell_dict[(i, 4)].set_width(0.19)
            cell_dict[(i, 5)].set_width(0.12)

        plt.rcParams['font.sans-serif'] = 'Microsoft YaHei'
        plt.rcParams['axes.unicode_minus'] = False
        #plt.subplots_adjust(top=1.1)  # 移动标题位置
        plt.title(f"{myname} {mypercent}% VS {yourname} {(100 - mypercent)}%", fontsize=16, y=1.20) 
        plt.title(f"Total Amount: {allmoney:,.0f}\nExpected Amount Of {myname}: {myplanmoney:,.0f}\nExpected Amount Of {yourname}: {yourplanmoney:,.0f}\n", fontsize=10, loc='left', x=0.02, y=0.95)
        plt.axis('off')
        #plt.tight_layout()  # 自动调整子图参数，使之填充整个图像区域
        plt.tight_layout(rect=[0, 0, 0.98, 0.98]) 
        plt.savefig(CFG.TEXT2IMG)
        #plt.show()
        ret = f"image:{CFG.TEXT2IMG}"
        return ret
    
def calrwend(diff):
    url = f"https://api.torn.com/v2/faction/wars?key={CFG.APIKEY}"
    res = get_from_url(url)
    print(f"res:{res}")
    msg = '当前RW信息如下：\n'
    if "wars" in res:
        start_at = res['wars']['ranked']['start']
        target = res['wars']['ranked']['target']
        msg += f"RWID：{res['wars']['ranked']['war_id']}\n"
        msg += f"{res['wars']['ranked']['factions'][0]['name']} VS {res['wars']['ranked']['factions'][1]['name']}\n"
        dt_object = datetime.datetime.fromtimestamp(start_at)
        start_at_str = dt_object.strftime('%Y-%m-%d %H:%M:%S')
        msg += f"开始时间：{start_at_str}\n"
        msg += f"目标分差：{target}\n"
        if diff == 0:
            diff = abs(res['wars']['ranked']['factions'][0]['score'] - res['wars']['ranked']['factions'][1]['score'])
            msg += f"当前分差：{diff}\n"
        else:
            msg += f"计划分差：{diff}\n"

    if diff == 0:
        msg += '分差为0，无法计算。'
        return msg
          
    start_time = start_at + 86400
    dt_object = datetime.datetime.fromtimestamp(start_time)
    start_time_str = dt_object.strftime('%Y-%m-%d %H:%M:%S')
    msg += f"缩圈时间：{start_time_str}\n"
    s_time = time.time() - start_time

    if s_time > 0:
        hours_passed = s_time // 3600 + 1
        P(f"hours_passed:{hours_passed}", True)
        score = target / (1 - 0.01 * hours_passed)
        sq_score = score * 0.01
    else:
        sq_score = target * 0.01
        score = target
    msg += f"缩圈分值：{round(sq_score)}\n"
    msg += f"初始分值：{round(score)}\n"    
    need_housrs = (score - diff) / sq_score
    days = int(need_housrs // 24)
    hours = int(need_housrs % 24)
    minutes = int((need_housrs % 1) * 60)
    if minutes > 0:
        hours += 1
    if hours == 24:
        hours = 0
        days += 1

    future_time = datetime.datetime.fromtimestamp(start_time) + datetime.timedelta(days=days, hours=hours, minutes=minutes)
    future_time_formatted = future_time.strftime("%Y-%m-%d %H:00:00")

    msg += f"预计缩圈{days}天{hours}小时（{future_time_formatted}）后RW结束。"
    return msg

def get_rwreport(rwid, myfactionid = None):
    pricelist = {}
    myname = ''
    yourname = ''
    mymoney = 0
    yourmoney = 0
    ret = ''

    url = f"https://api.torn.com/torn/?selections=items&key={CFG.APIKEY}"
    res = get_from_url(url)
    for i in range(1118, 1123):
        pricelist[str(i)] = res['items'][str(i)]['market_value']

    url = f"https://api.torn.com/torn/{rwid}?selections=rankedwarreport&key={CFG.APIKEY}"
    res = get_from_url(url)
    if 'rankedwarreport' not in res:
        ret = "没有查询到此RWID的信息。\n"
        return ret, None, 0, None, None, 0, 0
    
    res = res['rankedwarreport']['factions']
    fids = list(res.keys())
    print(fids)
    if myfactionid is not None and str(myfactionid) not in fids:
        ret = f"编号{rwid}的信息里没有{myfactionid}。\n"
        return ret, None, 0, None, None, 0, 0
    
    ret += f"RW#{rwid}查询结果：\n"
    rwkv = {}
    allmoney = 0
    
    for factionid, details in res.items():
        ret += f"********************* {details['name']}({factionid})\n"
        #print(details['rewards']['items'])
        if details['name'] not in rwkv:
            rwkv[details['name']] = {}
        if myfactionid is None:
            if myname == '':
                myname = details['name']
            else:
                yourname = details['name']
        else:
            if int(factionid) == int(myfactionid):
                myname = details['name']
            else:
                yourname = details['name']
        total = 0
        for itemid, item in details['rewards']['items'].items():
            ttstr = f"{pricelist[itemid]:,.0f}"
            itemtotal = pricelist[itemid] * item['quantity']
            itemtotalstr = f"{itemtotal:,.0f}"
            ret += f"{item['name']} X {item['quantity']}, TT: {ttstr}, Total: {itemtotalstr}\n"
            rwkv[details['name']][itemid] = {'name' :item['name'], 'quantity': item['quantity'], 'TT': pricelist[itemid], 'ttstr': ttstr, 'Total': itemtotal, 'totalstr': itemtotalstr}
            total += itemtotal
        totalstr = f"{total:,.0f}"
        ret += f"Faction Total : {totalstr}\n"

        if myfactionid is None:
            if mymoney == 0:
                mymoney = total
            else:
                yourmoney = total
        else:
            if int(factionid) == int(myfactionid):
                mymoney = total
            else:
                yourmoney = total
        
        allmoney += total
    
    return ret, rwkv, allmoney, myname, yourname, mymoney, yourmoney