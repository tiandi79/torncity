#combatlib
import joblib
import numpy as np
import config as CFG
from common import *
from combatd import CombatD

def get_last_fight_time(qqid):
    walllog = {}
    if os.path.exists(CFG.WALLLOG):
        walllog = read_from_file(CFG.WALLLOG)  
        if str(qqid) in walllog:
            last_time = int(walllog[str(qqid)])
            return last_time
    return 0

def showsq():
    nick = ''
    if os.path.exists(CFG.WALLFILE):
        member = read_from_file(CFG.WALLFILE)
        id = int(member['id'])
        name = member['name']
        position = member['position']
        fxlevel = member.get('fxlevel', 0)
        last_fight_time = member.get('last_fight_time', 0)
        nick = read_user_setting(0, 'nick', str(id))
        faction_name = member.get('faction_name', '')
    else:
        member = {'id': '000004', 'faction_name': 'Torn', 'position': '统治者', 'name': 'Duke', 'str': 10000, 'spd': 10000, 'def': 10000, 'dex': 10000, 'hp': 2000, 'fxlevel': 0, 'last_fight_time': 0, 'isnpc': 1}
        write_to_file(CFG.WALLFILE, member)
        id = int(member['id'])
        name = member['name']
        position = member['position']
        fxlevel = member['fxlevel']
        last_fight_time = member['last_fight_time']
        faction_name = member['faction_name']
    
    current_timestamp = int(time.time())
    if current_timestamp - last_fight_time >= CFG.FENXIN_TIME:
        fxlevel = 0

    if faction_name == 'None':
        faction_name = ''
    if nick is None or nick == '':
        if fxlevel == 0:
            return f"当前墙上:\n {faction_name} {position} {name}[{id}]", id, name
        else:
            return f"当前墙上:\n {faction_name} {position} {name}[{id}] 【分心{fxlevel}】", id, name
    else:
        if fxlevel == 0:
            return f"当前墙上:\n {faction_name} {position} 『{nick}』{name}[{id}]", id, name
        else:
            return f"当前墙上:\n {faction_name} {position} 『{nick}』{name}[{id}] 【分心{fxlevel}】", id, name
        
def do_fight(groupid, qqid, userid, text):
    current_timestamp = int(time.time())
    walllog = read_from_file(CFG.WALLLOG)
    if walllog is None:
        walllog = {}

    if str(qqid) in walllog:
        last_time = int(walllog[str(qqid)])
        diff = current_timestamp - last_time
        if diff < CFG.SQ_TIME:
            send_group_msg(groupid, f"你刚挑战过了，请先休息一会儿。", qqid)
            return
    walllog[str(qqid)] = int(time.time())
    write_to_file(CFG.WALLLOG, walllog)

    members = get_membersinfo_from_factionid(11796)

    target = read_from_file(CFG.WALLFILE)
    isnpc = 0
    if 'isnpc' in target:
        isnpc = 1
    
    me = {}
    use_ebs = 0

    #墙上是npc
    if isnpc == 1:
        #挑战者为BSU成员
        if userid in members:
            P("挑战者为BSU成员")
            data = get_bs_infos()
            me['str'] = data[userid]['stats_strength']
            me['spd'] = data[userid]['stats_speed']
            me['def'] = data[userid]['stats_defense']
            me['dex'] = data[userid]['stats_dexterity']
            me['name'] = data[userid]['name']
            me['faction_name'] = members[userid].get('faction_name', '')
            me['id'] = userid
            if 'position' in members[userid]:
                position = members[userid]['position']
            else:
                position = ''
            me['position'] = get_position_cname(position)
            if 'hp' in members[userid]:
                hp = members[userid]['hp']
            else:
                hp = 1000
            me['hp'] = hp
        else:
            #挑战者为非帮派人员
            P("挑战者为非帮派人员")
            ebs, name, faction_name, position, maxhp = get_ebs_from_userid(userid)
            if ebs == 0:
                send_group_msg(groupid, f"ebs为0，无法上墙。", qqid)
                return
            me['str'] = int(ebs/4)
            me['spd'] = int(ebs/4)
            me['def'] = int(ebs/4)
            me['dex'] = int(ebs/4)
            me['name'] = name
            me['faction_name'] = faction_name
            me['id'] = userid
            me['position'] = get_position_cname(position)
            me['hp'] = maxhp
            use_ebs = 1
    else:
        #墙上是玩家，双方都是BSU
        if str(target['id']) in members and userid in members:
            P('双方BSU成员')
            data = get_bs_infos()
            me['str'] = data[userid]['stats_strength']
            me['spd'] = data[userid]['stats_speed']
            me['def'] = data[userid]['stats_defense']
            me['dex'] = data[userid]['stats_dexterity']
            me['name'] = data[userid]['name']
            me['faction_name'] = members[userid].get('faction_name', '')
            me['id'] = userid
            if 'position' in members[userid]:
                position = members[userid]['position']
            else:
                position = ''
            me['position'] = get_position_cname(position)
            if 'hp' in members[userid]:
                hp = members[userid]['hp']
            else:
                hp = 1000
            me['hp'] = hp
        elif str(target['id']) not in members:
            P('墙上非BSU，挑战者使用EBS')
            #墙上非BSU，挑战者使用EBS
            ebs, name, faction_name, position, maxhp = get_ebs_from_userid(userid)
            if ebs == 0:
                send_group_msg(groupid, f"ebs为0，无法上墙。", qqid)
                return
            me['str'] = int(ebs/4)
            me['spd'] = int(ebs/4)
            me['def'] = int(ebs/4)
            me['dex'] = int(ebs/4)
            me['name'] = name
            me['faction_name'] = faction_name
            me['id'] = userid
            me['position'] = get_position_cname(position)
            me['hp'] = maxhp
            use_ebs = 1
        else:
            #墙上BSU，挑战者非BSU，双方使用EBS
            P('墙上BSU，挑战者非BSU，双方使用EBS')
            ebs, name, faction_name, position, maxhp = get_ebs_from_userid(userid)
            if ebs == 0:
                send_group_msg(groupid, f"ebs为0，无法上墙。", qqid)
                return
            me['str'] = int(ebs/4)
            me['spd'] = int(ebs/4)
            me['def'] = int(ebs/4)
            me['dex'] = int(ebs/4)
            me['name'] = name
            me['faction_name'] = faction_name
            me['id'] = userid
            me['position'] = get_position_cname(position)
            me['hp'] = maxhp
            use_ebs = 1
            ebs, name, faction_name, position, maxhp = get_ebs_from_userid(target['id'])
            target['str'] = int(ebs/4)
            target['spd'] = int(ebs/4)
            target['def'] = int(ebs/4)
            target['dex'] = int(ebs/4)
            
    combat_output = read_user_setting(qqid, 'combat_output')
    if combat_output == None:
        combat_output = 1

    combat = CombatD(combat_output, True)
    target_last_fight_time = 0
    fxlevel = 0
    if "last_fight_time" in target:
        target_last_fight_time = target['last_fight_time']
    else:
        target['last_fight_time'] = target_last_fight_time
    if "fxlevel" in target:
        fxlevel = target['fxlevel']
    else:
        target['fxlevel'] = fxlevel
    diff = current_timestamp - target_last_fight_time
    if diff >= CFG.FENXIN_TIME:
        fxlevel = 0

    temporary = read_user_setting(qqid, 'temporary')
    melee = read_user_setting(qqid, 'melee')
    armor = read_user_setting(qqid, 'armor')
    if temporary is not None:
        me['temporary'] = temporary
    if melee is not None:
        me['melee'] = melee
    if armor is not None:
        me['armor'] = armor
    me_o = me.copy()
    target_o = target.copy()
    msg, result = combat.fight(me, target, fxlevel)
    me = me_o
    target = target_o
    if use_ebs == 1:
        msg = "【估】" + msg

    res = send_private_msg(msg, CFG.ROBOTQQID).content.decode('utf-8')
    ret = json.loads(res)
    msgid = ret['data']['message_id']
            
    if result:
        text += f"\n{me['name']}挑战墙主{target['name']}成功，成为了新的墙主！"
        me['fxlevel'] = 0
        me['last_fight_time'] = current_timestamp
        write_to_file(CFG.WALLFILE, me)
        update_user_setting(qqid, 'walllevel', 1, userid)
        send_group_msg(groupid, text, qqid)
    else:
        text += f"\n{me['name']}挑战墙主{target['name']}失败！"
        target['fxlevel'] = fxlevel + 1
        target['last_fight_time'] = current_timestamp
        write_to_file(CFG.WALLFILE, target)
        send_group_msg(groupid, text, qqid)
    send_group_msg(groupid, '', qqid, 'forward', '', msgid)
    return

def get_age_desc(age):#炼气小卒,筑基神童,金丹独尊,元婴老怪,化神大能
    if age <= 365:
        return '炼气期小卒'
    elif age <= 730:
        return '筑基期神童'
    elif age <= 1095:
        return '金丹期天尊'
    elif age <= 3285:
        return '元婴期老怪'
    else:
        return '化神期大能'

def get_str_level(str):
    if str > 10000000000:
        return "极重"
    elif str > 1000000000:
        return "很重"
    elif str > 100000000:
        return "不轻"
    elif str > 10000000:
        return "稍重"
    elif str > 1000000:
        return "不重"
    elif str > 100000:
        return "很轻"
    else:
        return "极轻"
    
def get_def_level(defense):
    if defense > 10000000000:
        return "身体似乎浑然不动，宛如不可撼动的堡垒"
    elif defense > 1000000000:
        return "体态显现出无可动摇的稳定性"
    elif defense > 100000000:
        return "身形坚硬如铁"
    elif defense > 10000000:
        return "身形显现出可靠的抵抗力"
    elif defense > 1000000:
        return "身体似乎有一定的韧性"
    elif defense > 100000:
        return "身形似乎稍显脆弱"
    else:
        return "身形看上去纤弱"

def get_spd_level(spd):
    if spd > 10000000000:
        return "速度极快，如疾风一般"
    elif spd > 1000000000:
        return "行动快如闪电"
    elif spd > 100000000:
        return "动作迅速，反应快速"
    elif spd > 10000000:
        return "动作略显稚嫩"
    elif spd > 1000000:
        return "动作有点慢吞吞"
    elif spd > 100000:
        return "步履有些缓慢"
    else:
        return "行动迟缓"
    
def get_dex_level(dex):
    if dex > 10000000000:
        return "身法犹如游龙穿云，几乎所有攻击都无法触及他的身躯"
    elif dex > 1000000000:
        return "闪避之术已臻化境，似乎能预测敌人的每一次攻击路径"
    elif dex > 100000000:
        return "身法如影随形，连续的闪避动作令人眼花缭乱"
    elif dex > 10000000:
        return "身法虽然不算惊人，但在面对危险时能够迅速闪避"
    elif dex > 1000000:
        return "闪躲动作虽然欠妥，但在关键时刻还能勉强避免受伤"
    elif dex > 100000:
        return "身法稍显笨拙，在应对攻击时显得有些迟疑"
    else:
        return "身法略显不足，对敌人的攻击有些难以回避"
    
def get_experience_level(experience):
    look_level = ["不堪一击", "毫不足虑", "不足挂齿", "初学乍练", "初窥门径", "略知一二", "普普通通", "平平淡淡", "平淡无奇", "粗通皮毛", "半生不熟", "马马虎虎", "略有小成", "已有小成", "驾轻就熟", "心领神会", "了然於胸", "略有大成", \
                  "已有大成", "豁然贯通", "出类拔萃", "无可匹敌", "技冠群雄", "神乎其技", "出神入化" ,"傲视群雄", "登峰造极", "所向披靡", "一代宗师", "神功盖世", "举世无双", "惊世骇俗", "震古铄今", "深藏不露", "深不可测"]

    result = 10000
    i = 0
    if experience < result:
        return look_level[i]
    for i in range(1, 34):
        result = int(result * 1.63)
        if experience < result:
            return look_level[i]
    return look_level[34]

def get_ebs_from_userid(userid):
    USER_API_URL = f"https://api.torn.com/user/{userid}?selections=personalstats,profile&key=" + CFG.APIKEY
    ret = get_from_url(USER_API_URL)    
    if "personalstats" in ret:
        age = ret['age']
        xan = ret['personalstats']['xantaken']
        se = ret['personalstats']['statenhancersused']
        dr = ret['personalstats']['energydrinkused']
        ref = ret['personalstats']['refills']
        totalen = 720 * age + 20 * dr + 250 * xan + 150 * ref
        r = xan / age
        faction_name = ret['faction']['faction_name']
        position = ret['faction']['position']
        maxhp = ret['life']['maximum']

        bslist = []
        bslist.append([se, totalen, r])
        ebs = 0
        X = np.array(bslist, dtype=np.float64)
        name = ret['name']
        poly1 = joblib.load('model/poly1_model.pkl')
        model1 = joblib.load('model/linear1_regression_model.pkl')
        poly2 = joblib.load('model/poly2_model.pkl')
        model2 = joblib.load('model/linear2_regression_model.pkl')
        poly3 = joblib.load('model/poly3_model.pkl')
        model3 = joblib.load('model/linear3_regression_model.pkl')    
        if xan < 100:
            return 100000, name, faction_name, position, 500
        elif age <= 180:
            ebs = cal_ebs(X, model3, poly3)
        elif age <= 360:
            ebs = cal_ebs(X, model2, poly2)
        else:
            ebs = cal_ebs(X, model1, poly1)
        intbs = abs(int(ebs.item()))
        
        #bsstr = "{:,}".format(intbs)
        #print(f"ID:{userid} BS:{bsstr}")
        return intbs, name, faction_name, position, maxhp
    else:
        print('error')
        return 0, '', '', '', 0
    
def cal_ebs(mynp, model, poly):
    # 预测
    X_pred = np.array(mynp)
    X_pred_poly = poly.transform(X_pred)
    y_pred = model.predict(X_pred_poly)
    return y_pred