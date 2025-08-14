import random
import math

class CombatD:
    guard_msg = []
    winner_msg = []
    catch_hunt_msg = []
    allowTemporary = []
    simple_output = False
    third_mode = False
    me = {}
    mebusy = False
    meTemporary = ''
    meArmor = ''
    meMelee = ''
    target = {}
    targetbusy = False
    targetTemporary = ''
    targetArmor = ''
    targetMelee = ''
    levelrate = 0.7

    DEBUG_MODE = True

    def __init__(self, simple_output = 0, third_mode = False):
        self.guard_msg = ['$N注视著$n的行动，企图寻找机会一击成功。', '$N正盯著$n的一举一动，随时准备发动攻势。', '$N以守为攻，想要找出$n的破绽。', '$N眼睛眨也不眨地盯着$n，伺机出手。']
        self.winner_msg = ['$N哈哈大笑，说道：承让了！', '$N双手一拱，笑著说道：承让！', '$N胜了这招，向後跃开三尺，笑道：承让！', '$n脸色微变，说道：佩服，佩服！', '$n向後退了几步，说道：这场比试算我输了，佩服，佩服！', '$n向後一纵，躬身做揖说道：阁下武艺不凡，果然高明！']
        self.catch_hunt_msg = ['$N和$n仇人相见分外眼红，立刻打了起来！', '$N对著$n大喝：「可恶，又是你！」', '$N和$n一碰面，二话不说就打了起来！', '$N一见到$n，愣了一愣，大叫：「我宰了你！」', '$N喝道：「$n，我们的帐还没算完，看招！」']
        self.allowTemporary = [{'HEG':{'dam':90, 'acc':116, 'dam_type':'炸伤'}}, \
                               {'Tear Gas':{'dam':0, 'acc':200, 'dur':120, 'msg':'$n的敏捷明显下降了！', 'dam_type': '无伤', 'eff_target': 'target', 'eff_bs': 'dex', 'eff_val' :['*-2/3']}}, \
                               {'Smoke Grenade':{'dam':0, 'acc':200, 'dur':120, 'msg':'$n的速度明显下降了！', 'dam_type': '无伤', 'eff_target': 'target', 'eff_bs': 'spd', 'eff_val' :['*-2/3']}}, \
                                {'Epinephrine':{'dam':0, 'acc':200, 'dur':120, 'msg':'$N的力量明显提升了！', 'dam_type': '无伤', 'eff_target': 'me', 'eff_bs': 'str', 'eff_val' :['*5']}}, \
                                {'Melatonin':{'dam':0, 'acc':200, 'dur':120, 'msg':'$N的速度明显提升了！', 'dam_type': '无伤', 'eff_target': 'me', 'eff_bs': 'spd', 'eff_val' :['*5']}}, \
                                {'Serotonin':{'dam':0, 'acc':200, 'dur':120, 'msg':'$N的防御明显提升了！', 'dam_type': '恢复', 'eff_target': 'me', 'eff_bs': 'def', 'eff_val' :['*3']}}, \
                                {'Tyrosine':{'dam':0, 'acc':200, 'dur':120, 'msg':'$N的敏捷明显提升了！', 'dam_type': '无伤', 'eff_target': 'me', 'eff_bs': 'dex', 'eff_val' :['*5']}} \
                                    ]
        self.allowArmor = [{'Riot': {'头部': {'armor': 35, 'cover': 99.61}, '颈部': {'armor': 45, 'cover': 79.06}, '胸口': {'armor': 45, 'cover': 100}, '胃部': {'armor': 45, 'cover': 102.12}, '左臂': {'armor': 45, 'cover': 100.78}, \
                          '右臂': {'armor': 45, 'cover': 100.78}, '小腹': {'armor': 45, 'cover': 199.9}, '左腿': {'armor': 45, 'cover': 114.63}, '右腿': {'armor': 45, 'cover': 114.63}, '左手': {'armor': 45, 'cover': 121.6}, '右手': {'armor': 45, 'cover': 121.6}, \
                            '左脚': {'armor': 45, 'cover': 139.96}, '右脚': {'armor': 45, 'cover': 139.96}, '後心': {'armor': 45, 'cover': 100}, 'bonus_type':'Impregnable', 'bonus_val': 0.3}}, \
                            {'Dune': {'头部': {'armor': 44, 'cover': 64.83}, '颈部': {'armor': 44, 'cover': 83.93}, '胸口': {'armor': 44, 'cover': 100}, '胃部': {'armor': 44, 'cover': 112.28}, '左臂': {'armor': 44, 'cover': 100.42}, \
                          '右臂': {'armor': 44, 'cover': 100.42}, '小腹': {'armor': 44, 'cover': 109.05}, '左腿': {'armor': 44, 'cover': 110.93}, '右腿': {'armor': 44, 'cover': 110.93}, '左手': {'armor': 44, 'cover': 121.6}, '右手': {'armor': 44, 'cover': 121.6}, \
                            '左脚': {'armor': 44, 'cover': 112.1}, '右脚': {'armor': 44, 'cover': 112.1}, '後心': {'armor': 45, 'cover': 100}, 'bonus_type':'Insurmountable', 'bonus_val': 0.45}}, \
                            {'Marauder': {'头部': {'armor': 40, 'cover': 100}, '颈部': {'armor': 52, 'cover': 60.57}, '胸口': {'armor': 52, 'cover': 100}, '胃部': {'armor': 52, 'cover': 100.52}, '左臂': {'armor': 52, 'cover': 100.5}, \
                          '右臂': {'armor': 52, 'cover': 100.5}, '小腹': {'armor': 52, 'cover': 100}, '左腿': {'armor': 52, 'cover': 106.22}, '右腿': {'armor': 52, 'cover': 106.22}, '左手': {'armor': 52, 'cover': 105.5}, '右手': {'armor': 52, 'cover': 105.5}, \
                            '左脚': {'armor': 52, 'cover': 120.99}, '右脚': {'armor': 52, 'cover': 120.99}, '後心': {'armor': 52, 'cover': 100}, 'bonus_type':'Imperviable', 'bonus_val': 0.25}}, \
                            {'Sentinel': {'头部': {'armor': 53, 'cover': 74.24}, '颈部': {'armor': 53, 'cover': 95.91}, '胸口': {'armor': 53, 'cover': 100}, '胃部': {'armor': 53, 'cover': 104.71}, '左臂': {'armor': 53, 'cover': 100.55}, \
                          '右臂': {'armor': 53, 'cover': 100.55}, '小腹': {'armor': 53, 'cover': 100}, '左腿': {'armor': 53, 'cover': 105.63}, '右腿': {'armor': 53, 'cover': 105.63}, '左手': {'armor': 53, 'cover': 100}, '右手': {'armor': 53, 'cover': 100}, \
                            '左脚': {'armor': 53, 'cover': 120.84}, '右脚': {'armor': 53, 'cover': 120.84}, '後心': {'armor': 53, 'cover': 100}, 'bonus_type':'Immutable', 'bonus_val': 0.5}}, \
                            {'Vanguard': {'头部': {'armor': 48, 'cover': 39.6}, '颈部': {'armor': 48, 'cover': 83.53}, '胸口': {'armor': 48, 'cover': 100}, '胃部': {'armor': 48, 'cover': 100}, '左臂': {'armor': 48, 'cover': 100.73}, \
                          '右臂': {'armor': 48, 'cover': 100.73}, '小腹': {'armor': 48, 'cover': 134.46}, '左腿': {'armor': 48, 'cover': 106.11}, '右腿': {'armor': 48, 'cover': 106.11}, '左手': {'armor': 48, 'cover': 100.13}, '右手': {'armor': 48, 'cover': 100.13}, \
                            '左脚': {'armor': 48, 'cover': 125.2}, '右脚': {'armor': 48, 'cover': 125.2}, '後心': {'armor': 48, 'cover': 100}, 'bonus_type':'Irrepressible', 'bonus_val': 0.5}}, \
                            {'Delta': {'头部': {'armor': 49, 'cover': 27.13}, '颈部': {'armor': 49, 'cover': 88.81}, '胸口': {'armor': 49, 'cover': 100}, '胃部': {'armor': 49, 'cover': 108.59}, '左臂': {'armor': 49, 'cover': 100.5}, \
                          '右臂': {'armor': 49, 'cover': 100.5}, '小腹': {'armor': 49, 'cover': 113.4}, '左腿': {'armor': 49, 'cover': 110.89}, '右腿': {'armor': 49, 'cover': 110.89}, '左手': {'armor': 49, 'cover': 130.7}, '右手': {'armor': 49, 'cover': 130.7}, \
                            '左脚': {'armor': 49, 'cover': 129.06}, '右脚': {'armor': 49, 'cover': 129.06}, '後心': {'armor': 49, 'cover': 100}, 'bonus_type':'Invulnerable', 'bonus_val': 0.5}}, \
                             {'EOD': {'头部': {'armor': 55, 'cover': 100}, '颈部': {'armor': 55, 'cover': 142.9}, '胸口': {'armor': 55, 'cover': 100}, '胃部': {'armor': 55, 'cover': 123.94}, '左臂': {'armor': 55, 'cover': 100.5}, \
                          '右臂': {'armor': 55, 'cover': 100.5}, '小腹': {'armor': 55, 'cover': 200}, '左腿': {'armor': 55, 'cover': 123.77}, '右腿': {'armor': 55, 'cover': 123.77}, '左手': {'armor': 55, 'cover': 116.88}, '右手': {'armor': 55, 'cover': 116.88}, \
                            '左脚': {'armor': 55, 'cover': 120.13}, '右脚': {'armor': 55, 'cover': 120.13}, '後心': {'armor': 49, 'cover': 100}, 'bonus_type':'Impassable', 'bonus_val': 0.3}}, \
                           ]
        self.allowMelee = [{'Macana':{'dam':62, 'acc':70, 'dam_type':'刺伤', 'bonus_type': 'Rage', 'bonus_val':0.05}}, \
                           {'Kodachi':{'dam':67, 'acc':51, 'dam_type':'砍伤', 'bonus_type': 'Parry', 'bonus_val':0.5}}, \
                            {'Axe':{'dam':39, 'acc':57, 'dam_type':'砍伤', 'bonus_type': 'Empower', 'bonus_val':0.5}},\
                             {'Claymore Sword':{'dam':62, 'acc':54, 'dam_type':'割伤', 'bonus_type': 'Bleed', 'bonus_val': 0.2}},\
                           {'Diamond Bladed Knife':{'dam':65, 'acc':67, 'dam_type':'刺伤', 'bonus_type': 'Penetrate', 'bonus_val':0.25}}, \
                            {'Metal Nunchaku':{'dam':66, 'acc':65, 'dam_type':'瘀伤', 'bonus_type': 'Powerful', 'bonus_val':0.15}}, \
                            {'Samurai Sword':{'dam':63, 'acc':57, 'dam_type':'割伤', 'bonus_type': 'Quicken', 'bonus_val':0.5}}, \
                            {'Flail':{'dam':76, 'acc':33, 'dam_type':'震伤', 'bonus_type': 'Wind-up', 'bonus_val': 1.25}}]
        if int(simple_output) == 2:
            self.simple_output = True
        if third_mode:
            self.third_mode = True
    
    def D(self, msg):
        if self.DEBUG_MODE:
            print(msg)

    def damage_msg(self, damage, type):
        if self.simple_output:
            return f"造成{damage}点伤害。"
        
        if damage == 0:
            return '结果没有造成任何伤害。'
        elif type in ['砍伤', '割伤']:
            if damage < 100: 
                return '结果只是轻轻地划破$n的皮肉。'
            elif damage < 200: 
                return '结果在$n$l划出一道细长的血痕。'
            elif damage < 500: 
                return '结果「嗤」地一声划出一道伤口！'
            elif damage < 1000:
                return '结果「嗤」地一声划出一道血淋淋的伤口！'
            elif damage < 2000:
                return '结果「嗤」地一声划出一道又长又深的伤口，溅得$N满脸鲜血！'
            else:
                return '结果只听见$n一声惨嚎，$w已在$n$l划出一道深及见骨的可怕伤口！！'
        elif type in ['刺伤']:
            if damage < 100: 
                return '结果只是轻轻地刺破$n的皮肉。'
            elif damage < 200: 
                return '结果在$n$l刺出一个创口。'
            elif damage < 500: 
                return '结果「噗」地一声刺入了$n$l寸许！'
            elif damage < 1000:
                return '结果「噗」地一声刺进$n的$l，使$n不由自主地退了几步！'
            elif damage < 2000:
                return '结果「噗嗤」地一声，$w已在$n$l刺出一个血肉模糊的血窟窿！'
            else:
                return '结果只听见$n一声惨嚎，$w已在$n的$l对穿而出，鲜血溅得满地！！'
        elif type in ['瘀伤']:
            if damage < 100: 
                return '结果只是轻轻地碰到，比拍苍蝇稍微重了点。'
            elif damage < 200: 
                return '结果在$n的$l造成一处瘀青。'
            elif damage < 500: 
                return '结果一击命中，$n的$l登时肿了一块老高！'
            elif damage < 1000:
                return '结果一击命中，$n闷哼了一声显然吃了不小的亏！'
            elif damage < 2000:
                return '结果「砰」地一声，$n退了两步！'
            else:
                return '结果只听见「砰」地一声巨响，$n像一捆稻草般飞了出去！！'
        elif type in ['抓伤']:
            if damage < 100: 
                return '结果只是轻轻地抓到，比抓痒稍微重了点。'
            elif damage < 200: 
                return '结果在$n的$l抓出几条血痕。'
            elif damage < 500: 
                return '结果一抓命中，$n的$l被抓得鲜血飞溅！'
            elif damage < 800:
                return '结果「嗤」地一声，$l被抓得深可见骨！'
            elif damage < 1200:
                return '结果一抓命中，$n的$l被抓得血肉横飞！'
            elif damage < 1800:
                return '结果这一下「嗤」地一声抓得$n连晃好几下，差一点摔倒！'
            elif damage < 2400:
                return '结果$n哀号一声，$l被抓得筋断骨折！！'
            else:
                return '结果只听见$n一声惨嚎，$l被抓出五个血窟窿！鲜血溅得满地！！'
        else:
            if type == None:
                type = "伤害"
            if damage < 100: 
                return '结果只是勉强造成一处轻微' + type + '!'
            elif damage < 200: 
                return '结果造成轻微的' + type + '!'
            elif damage < 500: 
                return '结果造成一处' + type + '!'
            elif damage < 800:
                return '结果造成一处严重' + type + '!'
            elif damage < 1200:
                return '结果造成颇为严重的' + type + '!'
            elif damage < 1800:
                return '结果造成相当严重的' + type + '!'
            elif damage < 2400:
                return '结果造成极其严重的' + type + '!'
            else:
                return '结果造成非常可怕的严重' + type + '!'
    
    def eff_status_msg(self, ratio):
        if ratio == 100:
            return '精神饱满，正处于巅峰状态。'
        elif ratio > 95:
            return '似乎只受了点轻伤，但无伤大体。'
        elif ratio > 90:
            return '看起来可能受了几处皮肉伤。'
        elif ratio > 80:
            return '受了几处创伤，不过似乎并不碍事。'
        elif ratio > 60:
            return '受伤不轻，正在流着血。'
        elif ratio > 40:
            return '气息粗重，动作散乱，已经在走下坡路了。'
        elif ratio > 30:
            return '已经眼神散乱，正在勉力支撑著不倒下去。'
        elif ratio > 20:
            return '遍体鳞伤，只剩下最后一口气了。'
        elif ratio > 5:
            return '瞳空放大，已经奄奄一息，命在旦夕了。'
        else:
            return '满身鲜血，已经有如风中残烛，随时都可能断气。'

    def status_msg(self, ratio):
        if ratio == 100:
            return '看起来精神饱满，正处于巅峰状态。'
        elif ratio > 95:
            return '似乎有些疲惫，但是仍然十分有活力。'
        elif ratio > 90:
            return '看起来可能有些不济。'
        elif ratio > 80:
            return '动作似乎开始有点不太灵光，但是仍然有条不紊。'
        elif ratio > 60:
            return '气喘嘘嘘，脸色惨白。'
        elif ratio > 40:
            return '似乎十分疲惫，看来需要好好休息了。'
        elif ratio > 30:
            return '已经一副头重脚轻的模样，正在勉力支撑著不倒下去。'
        elif ratio > 20:
            return '看起来已经力不从心了。'
        elif ratio > 5:
            return '摇头晃脑、歪歪斜斜地站都站不稳，眼看就要倒在地上。'
        else:
            return '已经陷入半昏迷状态，随时都可能摔倒晕去。'

    def initfight(self, me ,target, level):
        self.me = me
        self.me['maxhp'] = me['hp']
        self.target = target
        self.target['maxhp'] = target['hp']
        if level > 0:
            self.target['str'] = int(target['str'] * self.levelrate ** level)
            self.target['spd'] = int(target['spd'] * self.levelrate ** level)
            self.target['def'] = int(target['def'] * self.levelrate ** level)
            self.target['dex'] = int(target['dex'] * self.levelrate ** level)

        self.me['str_o'] = self.me['str']
        self.me['def_o'] = self.me['def']
        self.me['dex_o'] = self.me['dex']
        self.me['spd_o'] = self.me['spd']
        self.me['maxhp_o'] = self.me['maxhp']
        self.target['str_o'] = self.target['str']
        self.target['def_o'] = self.target['def']
        self.target['dex_o'] = self.target['dex']
        self.target['spd_o'] = self.target['spd']
        self.target['maxhp_o'] = self.target['maxhp']

        if 'temporary' in self.me:
            self.meTemporary = self.me['temporary']
        else:
            self.meTemporary = list(random.choice(self.allowTemporary).keys())[0]
            self.me['temporary'] = self.meTemporary
        if 'temporary' in self.target:
            self.targetTemporary = self.target['temporary']
        else:
            self.targetTemporary = list(random.choice(self.allowTemporary).keys())[0]
            self.target['temporary'] = self.targetTemporary

        if 'armor' in self.me:
            self.meArmor = self.me['armor']
        else:
            self.meArmor = list(random.choice(self.allowArmor).keys())[0]
            self.me['armor'] = self.meArmor
        if 'armor' in self.target:
            self.targetArmor = self.target['armor']
        else:
            self.targetArmor = list(random.choice(self.allowArmor).keys())[0]
            self.target['armor'] = self.targetArmor
            
        if 'melee' in self.me:
            self.meMelee = self.me['melee']
        else:
            self.meMelee = list(random.choice(self.allowMelee).keys())[0]
            self.me['melee'] = self.meMelee
        if 'melee' in self.target:
            self.targetMelee = self.target['melee']
        else:
            self.targetMelee = list(random.choice(self.allowMelee).keys())[0]
            self.target['melee'] = self.targetMelee

        self.add_eff_by_melee()
        self.add_eff_by_armor()

        self.D(f"finish init me: {self.me}")
        self.D(f"finish init target: {self.target}")
        self.D(f"fenxin: {level}")
        
    def add_eff_by_melee(self):
        result = self.weapon_in_list(self.me['melee'], self.allowMelee)
        if result['bonus_type'] == 'Empower':
            bonus_val = result['bonus_val']
            self.me['str'] = int(self.me['str'] + self.me['str_o'] * bonus_val)
            self.D(f"set me str to {self.me['str']}")
        if result['bonus_type'] == 'Quicken':
            bonus_val = result['bonus_val']
            self.me['spd'] = int(self.me['spd'] + self.me['spd_o'] * bonus_val)
            self.D(f"set me spd to {self.me['spd']}")

        result = self.weapon_in_list(self.target['melee'], self.allowMelee)
        if result['bonus_type'] == 'Empower':
            bonus_val = result['bonus_val']
            self.target['str'] = int(self.target['str'] + self.target['str_o'] * bonus_val)
            self.D(f"set target str to {self.target['str']}")
        if result['bonus_type'] == 'Quicken':
            bonus_val = result['bonus_val']
            self.target['spd'] = int(self.target['spd'] + self.target['spd_o'] * bonus_val)
            self.D(f"set target spd to {self.target['spd']}")

    def add_eff_by_armor(self):
        result = self.armor_in_list(self.me['armor'], self.allowArmor)
        if result['bonus_type'] == 'Imperviable':
            bonus_val = result['bonus_val']
            self.me['maxhp'] = int(self.me['maxhp_o'] +  self.me['maxhp_o'] * bonus_val)
            self.me['hp'] = self.me['maxhp']
            self.D(f"set me maxhp to {self.me['maxhp']}")
        if result['bonus_type'] == 'Immutable':
            bonus_val = result['bonus_val']
            self.me['def'] = int(self.me['def_o'] + self.me['def_o'] * bonus_val)
            self.D(f"set me def to {self.me['def']}")
        if result['bonus_type'] == 'Irrepressible':
            bonus_val = result['bonus_val']
            self.me['dex'] = int(self.me['dex_o'] + self.me['dex_o'] * bonus_val)
            self.D(f"set me dex to {self.me['dex']}")

        result = self.armor_in_list(self.target['armor'], self.allowArmor)
        if result['bonus_type'] == 'Imperviable':
            bonus_val = result['bonus_val']    
            self.target['maxhp'] = int(self.target['maxhp_o'] + self.target['maxhp_o'] * bonus_val)
            self.target['hp'] = self.target['maxhp']
            self.D(f"set target maxhp to {self.target['maxhp']}")
        if result['bonus_type'] == 'Immutable':
            bonus_val = result['bonus_val']
            self.target['def'] = int(self.target['def_o'] + self.target['def_o'] * bonus_val)
            self.D(f"set target def to {self.target['def']}")
        if result['bonus_type'] == 'Irrepressible':
            bonus_val = result['bonus_val']
            self.target['dex'] = int(self.target['dex_o'] + self.target['dex_o'] * 0.5)
            self.D(f"set target dex to {self.target['dex']}")
        return ''

    def fight(self, me, target, fxlevel = 0):
        self.initfight(me, target, fxlevel)       
        damage_type = None
        attack_msg = None
        i = 0
        result = False

        fight_msg = f"{self.me['name']}[{self.meTemporary}|{self.meMelee}|{self.meArmor}]向{self.target['name']}[{self.targetTemporary}|{self.targetMelee}|{self.targetArmor}]发起挑战！ \n\n"
        while self.me['hp'] > 0 and self.target['hp'] > 0 and i < 25:
            i += 1
            self.D(f"******************************* round {i} ********************************")
            if i % 2 == 1:
                if not self.mebusy:
                    if i == 1:
                        fight_msg += self.do_attack(self.me, self.target, self.meTemporary, self.targetMelee, 1, attack_msg, damage_type) + "\n"
                    else:
                        rage = self.check_rage(self.meMelee) 
                        if rage > 0:
                            self.D(f"me rage :{rage}")
                            if self.simple_output:
                                fight_msg += self.insteadof("$N触发了Rage技能！\n", self.me, self.target , '', 1)
                            else:
                                fight_msg += self.insteadof("$N触发了Rage技能，愤怒地挥舞着$w向$n发动连续的猛烈攻击！\n", self.me, self.target , '', 1)
                            for _ in range(2, rage):
                                fight_msg += self.do_attack(self.me, self.target, self.meMelee, self.targetMelee, 1, attack_msg, 'noparry') + "\n"
                            continue

                        windup = self.check_windup(self.meMelee, self.me)
                        if windup == 1:
                            if self.simple_output:
                                fight_msg += self.insteadof("$N触发了Wind-up技能！\n", self.me, self.target , '', 1)
                            else:
                                windmsg = random.choice(self.guard_msg) + "\n\n"
                                fight_msg += self.insteadof(windmsg, self.me, self.target , '', 1)
                            self.me['Wind-up'] = 1
                            continue
                        elif windup == 2:
                            fight_msg += self.do_attack(self.me, self.target, self.meMelee, self.targetMelee, 1, attack_msg, 'Wind-up') + "\n"
                            del self.me['Wind-up']
                            continue

                        fight_msg += self.do_attack(self.me, self.target, self.meMelee, self.targetMelee, 1, attack_msg, damage_type) + "\n"
            else:
                if not self.targetbusy:
                    if i == 2:
                        fight_msg += self.do_attack(self.target, self.me, self.targetTemporary, self.meMelee, 2, attack_msg, damage_type) + "\n"
                    else:
                        rage = self.check_rage(self.targetMelee) 
                        if rage > 0:
                            self.D(f"target rage :{rage}")
                            if self.simple_output:
                                fight_msg += self.insteadof("$N触发了Rage技能！\n", self.target  ,self.me, '', 2)
                            else:
                                fight_msg += self.insteadof("$N触发了Rage技能，愤怒地挥舞着$w向$n发动连续的猛烈攻击！\n", self.target  ,self.me, '', 2)
                            for _ in range(2, rage):
                                fight_msg += self.do_attack(self.target, self.me, self.targetMelee, self.meMelee, 2, attack_msg, 'noparry') + "\n"
                            continue
                        
                        windup = self.check_windup(self.targetMelee, self.target)
                        if windup == 1:
                            if self.simple_output:
                                fight_msg += self.insteadof("$N触发了Wind-up技能！\n", self.target  ,self.me, '', 2)
                            else:
                                windmsg = random.choice(self.guard_msg) + "\n\n"
                                fight_msg += self.insteadof(windmsg, self.target , self.me, '', 1)
                            self.target['Wind-up'] = 1
                            continue
                        elif windup == 2:
                            fight_msg += self.do_attack(self.target, self.me, self.targetMelee, self.meMelee, 2, attack_msg, 'Wind-up') + "\n"
                            del self.target['Wind-up']
                            continue

                        fight_msg += self.do_attack(self.target, self.me, self.targetMelee, self.meMelee, 2, attack_msg, damage_type) + "\n"
        
        if self.target['hp'] <= 0:
            winmsg = random.choice(self.winner_msg)
            winmsg = self.insteadof(winmsg, self.me, self.target , '', 1)
            result = True
        elif self.me['hp'] <= 0:
            winmsg = random.choice(self.winner_msg)
            winmsg = self.insteadof(winmsg, self.target, self.me, '', 2)
            result = False
        else:
            # 平局
            if self.me['hp'] >= self.target['hp']:
                winmsg = random.choice(self.winner_msg)
                winmsg = self.insteadof(winmsg, self.me, self.target , '', 1)
                result = True
            else:
                winmsg = random.choice(self.winner_msg)
                winmsg = self.insteadof(winmsg, self.target, self.me, '', 2)
                result = False

        if self.simple_output:
            
            if result == False:
                if self.third_mode:
                    winmsg = self.me['name'] + "败了。"
                else:
                    winmsg = "你败了。"
            else:
                if self.third_mode:
                    winmsg = self.me['name'] + "赢了。"
                else:
                    winmsg = "你赢了。"

        fight_msg += winmsg
        print(f"final hp:{self.me['name']} {self.me['hp']} VS {self.target['name']} {self.target['hp']}")
        return fight_msg, result

    def do_attack(self, attacker, victim, meweapon, targetweapon, attack_type, attack_msg, damtype):
        """
        执行攻击操作。

        参数:
            self (object): 类的实例对象。
            attacker (dict): 攻击者的信息。
            victim (dict): 受害者的信息。
            meweapon (dict): 攻击者使用的武器。
            targetweapon (dict): 受害者使用的武器。
            attack_type (int): 攻击类型。1发起方为攻击者，2为发起方为被攻击对象
            attack_msg (str): 攻击消息。
            damtype (str): 伤害类型。

        返回:
            str: 此次攻击对应的描述，包含被攻击者受伤信息

        """
        actions = self.reset_actions(meweapon)
        action = random.choice(actions)
        critical_hit = self.is_critical()
        limb = random.choice(self.select_limb(critical_hit))
        action['action'] = self.insteadof(action['action'], attacker, victim ,limb, attack_type)
        self.D(f"{attacker['name']} hit {victim['name']} at {limb} by {meweapon}")
        if self.simple_output:
            result = action['action'] + "，"
        else:
            result = action['action'] + "!\n"
        # 对方闪避成功
        if not self.chance_this_hit(attacker, victim, meweapon):
            dodge_msg = random.choice(self.reset_dodge_actions(meweapon))
            dodge_msg = self.insteadof(dodge_msg, attacker, victim, limb, attack_type)
            damage = 0
            if self.simple_output:
                result += dodge_msg
            else:
                result += dodge_msg + "\n"
        elif self.parry_this_hit(attacker, victim, meweapon, targetweapon, damtype):
            # 对方招架成功
            parry_msg = random.choice(self.reset_parry_actions(targetweapon))
            parry_msg = self.insteadof(parry_msg, attacker, victim, limb, attack_type)
            damage = 0
            if self.simple_output:
                result += parry_msg
            else:
                result += parry_msg + "\n"
        else:
            if action['damage_type'] == '恢复':
                # Serotonin 恢复固定25%
                weapon = self.weapon_in_list(meweapon, self.allowTemporary)
                self.do_eff(weapon, attack_type)
                if not self.simple_output:
                    result += self.insteadof(weapon['msg'], attacker, victim, limb, attack_type) + "\n"
                else:
                    result += self.insteadof(weapon['msg'], attacker, victim, limb, attack_type)
                hp = attacker['hp']
                max_hp = attacker['maxhp']
                hp = max_hp if int(hp * 1.25) > max_hp else int(hp * 1.25)
                attacker['hp'] = hp
                if attack_type == 1:
                    if not self.third_mode:
                        result += "你的气血看上去恢复了一些。\n"
                    else:
                        result += attacker['name'] + "的气血看上去恢复了一些。\n"
                else:
                    result += attacker['name'] + "的气血看上去恢复了一些。\n"
            elif action['damage_type'] == '无伤':
                # 无伤情况下的属性增减
                weapon = self.weapon_in_list(meweapon, self.allowTemporary)
                self.do_eff(weapon, attack_type)
                if not self.simple_output:
                    result += self.insteadof(weapon['msg'], attacker, victim, limb, attack_type) + "\n"
                else:
                    result += self.insteadof(weapon['msg'], attacker, victim, limb, attack_type)
            else:
                # 造成伤害
                damage_bonus = 1
                if action['damage_type'] == 'Wind-up':
                    damage_bonus = 1.25
                damage = self.get_damage(attacker, victim, meweapon, limb, damage_bonus)
                if attack_type == 1:
                    self.target['hp'] -= damage
                else:
                    self.me['hp'] -= damage
   
                damage_msg = self.damage_msg(damage, action['damage_type'])
                damage_msg = self.insteadof(damage_msg, attacker, victim, limb, attack_type)
                if self.simple_output:
                    result += damage_msg
                else:
                    result += damage_msg + "\n"

                if not self.simple_output:
                    ratio = victim['hp'] / victim['maxhp'] * 100
                    if attack_type == 2 and self.third_mode == False:
                        result += "（你" + self.status_msg(ratio) + "）\n"
                    else:                  
                        result += "（" + victim['name'] + self.status_msg(ratio) + "）\n"

                #Bleed判定
                weapon = self.weapon_in_list(meweapon, self.allowMelee)
                if weapon and weapon['bonus_type'] == 'Bleed':
                    rate = weapon['bonus_val']
                    if random.randint(1, 100) <= rate * 100:
                        if 'Bleed' not in victim:
                            if attack_type == 2 and self.third_mode == False:
                                result += "你开始逐渐流血了！\n"
                            else:                  
                                result += victim['name'] + "开始逐渐流血了！\n"
                            victim['Bleed'] = 1
                            victim['bleedtime'] = 9
                        else:
                            victim['Bleed'] += 1
                            victim['bleedtime'] = 9

        #DOT 无视闪避/招架/伤害
        if 'bleedtime' in victim:
            if victim['bleedtime'] == 9 and victim['Bleed'] == 1:
                victim['bleedtime'] -= 1
                return result
            elif victim['bleedtime'] > 0:
                if attack_type == 2 and self.third_mode == False:
                    result += "你血流不止，似乎有点严重！\n"                       
                else:                  
                    result += victim['name'] + "血流不止，似乎有点严重！\n"
                damage = int(damage * 5 * victim['bleedtime'] / 100)
                victim['bleedtime'] -= 1
                if attack_type == 1:
                    self.target['hp'] -= damage
                else:
                    self.me['hp'] -= damage
            else:
                if attack_type == 2 and self.third_mode == False:
                    result += "你终于止血了！\n"                       
                else:                  
                    result += victim['name'] + "终于止血了！\n"
                del victim['bleedtime']
                del victim['Bleed']
        
        self.D(f"me: {self.me}")
        self.D(f"target {self.target}")
        self.D(result)
        return result

    def do_eff(self, weapon, attack_type):
        if weapon['eff_target'] is not None and weapon['eff_target'] == 'target':
            armor_eff = 1
            if attack_type == 1:
                eff_target = 'target'
                if self.target['armor'] == 'Delta':
                    armor_eff = 2
            else:
                eff_target = 'me'
                if self.me['armor'] == 'Delta':
                    armor_eff = 2
            self.D(f"do eff: {eff_target}")
            if weapon['eff_bs'] is not None:
                eff_bs = weapon['eff_bs']
                eff_val = weapon['eff_val']
                self.D(f"eff_bs : {eff_bs}, eff_val: {eff_val}")
                obj = getattr(self, eff_target)
                objbs = obj[eff_bs]
                objbs_o = obj[eff_bs + '_o']
                obj[eff_bs] = self.cal_eff(objbs, objbs_o, eff_val) * armor_eff
                setattr(self, eff_target, obj)
        elif weapon['eff_target'] is not None and weapon['eff_target'] == 'me':
            if attack_type == 1:
                eff_target = 'me'
            else:
                eff_target = 'target'
            self.D(f"do eff: {eff_target}")
            if weapon['eff_bs'] is not None:
                eff_bs = weapon['eff_bs']
                eff_val = weapon['eff_val']
                self.D(f"eff_bs : {eff_bs}, eff_val: {eff_val}")
                obj = getattr(self, eff_target)
                objbs = obj[eff_bs]
                objbs_o = obj[eff_bs + '_o']
                obj[eff_bs] = self.cal_eff(objbs, objbs_o, eff_val)
                setattr(self, eff_target, obj)

    def cal_eff(self, bs, bs_o, eff_val, level = 0):
        return bs + int(eval(str(bs_o) + eff_val[level]))

    def get_damage(self, attacker, victim, weapon, limb, bonus):
        basic_damage = 0
        nolimbrate = False
        is_melee = False
        armor_bonus_by_weapon = 1
        damage_bonus = bonus
        if weapon is not None:
            result = self.weapon_in_list(weapon, self.allowTemporary)
            if result:
                weapon_dam = result.get('dam', 0)
                basic_damage = 7 * math.log10(attacker['str'] * attacker['str'] / 100) + 27 * math.log10(attacker['str'] / 10) + 30
                self.D(f"unarmed basic damage: {basic_damage}")
                basic_damage = basic_damage * weapon_dam / 10    
                nolimbrate = True
                self.D(f"temp weapon basic damage: {basic_damage}")
            else:
                result = self.weapon_in_list(weapon, self.allowMelee)
                is_melee = True
                weapon_dam = result.get('dam', 0)
                bonus_val = result.get('bonus_val', 0)
                basic_damage = 7 * math.log10(attacker['str'] * attacker['str'] / 100) + 27 * math.log10(attacker['str'] / 10) + 30
                self.D(f"unarmed basic damage: {basic_damage}")
                basic_damage = basic_damage * weapon_dam / 10
                self.D(f"melee weapon basic damage: {basic_damage}")
                if result['bonus_type'] == 'Penetrate':
                    armor_bonus_by_weapon -= bonus_val
                    self.D(f"Penetrate: {armor_bonus_by_weapon}")
                if result['bonus_type'] == 'Powerful':
                    damage_bonus += bonus_val
                    basic_damage = basic_damage * damage_bonus
                    self.D(f"Powerful: {basic_damage}")
        else:
            basic_damage = 7 * math.log10(attacker['str'] * attacker['str'] / 100) + 27 * math.log10(attacker['str'] / 10) + 30
            self.D(f"unarmed basic damage: {basic_damage}")
        rate = 0
        limbrate = 0
        ratio = victim['def'] / attacker['str']
        if ratio <= 1 / 32:
            rate = 0
        elif ratio <= 1:
            rate = 50 / math.log(32) * math.log(ratio) + 50
        elif ratio <= 14:
            rate = 50 / math.log(14) * math.log(ratio) + 50
        else:
            rate = 100
        self.D(f"def/str rate：{rate}")
        if limb in ["头部", "颈部", "後心"]:
            limbrate = 3.5
        elif limb in ["胸口", "胃部", "小腹"]:
            limbrate = 2
        elif limb in ["左臂", "右臂", "左腿", "右腿"]:
            limbrate = 1
        elif limb in ["左手", "右手", "左脚", "右脚"]:
            limbrate = 0.7
        if nolimbrate:
            limbrate = 1
        self.D(f"limbrate: {limbrate}")
        act_damage = basic_damage * (100 - rate) * limbrate / 100
        self.D(f"act_damage: {act_damage}")
        armor = victim['armor']
        if armor == 'EOD' and random.randint(1, 100) <= 30:
            act_damage = 0
            self.D(f"EOD 0")
            return act_damage

        if armor is not None:
            result = self.armor_in_list(armor, self.allowArmor)
            if result:
                armor_arm = result[limb].get('armor', 0)
                armor_cov = result[limb].get('cover', 0)
                self.D(f"arm: {armor_arm}, cov: {armor_cov}")
                if random.randint(1, 100) <= armor_cov:
                    act_damage = act_damage * (100 - armor_arm * armor_bonus_by_weapon) / 100
                    self.D(f"damage after armor：{act_damage}")
                    if is_melee and armor == 'Riot':
                        act_damage = act_damage * (100 - 30) / 100
                        self.D(f"damage after Riot：{act_damage}")
                    elif armor == 'Dune' and victim['hp'] / victim['maxhp'] < 0.25:
                        act_damage = act_damage * (100 - 45) / 100
                        self.D(f"damage after Dune：{act_damage}")
                else:
                    self.D(f"armor not cover")
        self.D(f"final damage: {int(act_damage)}")
        return int(act_damage)

    def insteadof(self, msg, attacker, victim, limb, attack_type):
        #第三方观战模式
        if self.third_mode == True:
            if attack_type == 1:
                msg = msg.replace("$N", attacker['name'])
                msg = msg.replace("$n", victim['name'])
                msg = msg.replace("$l", limb)
                msg = msg.replace("$w", attacker['melee'])
            else:
                msg = msg.replace("$N", attacker['name'])
                msg = msg.replace("$n", victim['name'])
                msg = msg.replace("$l", limb)
                msg = msg.replace("$w", attacker['melee'])
        else:
        #对战模式
            if attack_type == 1:
                msg = msg.replace("$N", "你")
                msg = msg.replace("$n", victim['name'])
                msg = msg.replace("$l", limb)
                msg = msg.replace("$w", attacker['melee'])
            else:
                msg = msg.replace("$N", attacker['name'])
                msg = msg.replace("$n", "你")
                msg = msg.replace("$l", limb)
                msg = msg.replace("$w", attacker['melee'])
        return msg
    
    def parry_this_hit(self, attacker, victim, meweapon, targetweapon, damtype):
        if self.weapon_in_list(meweapon, self.allowTemporary):
            #print(f"{meweapon} 不允许parry")
            return False
        elif damtype == 'noparry':
            return False
        else:
            weapon = self.weapon_in_list(targetweapon, self.allowMelee)
            if weapon['bonus_type'] == 'Parry':
                if random.randint(1, 100) <= weapon['bonus_val'] * 100:
                    return True
                else:
                    return False
            
    def check_rage(self, weapon):
        result = self.weapon_in_list(weapon, self.allowMelee)
        if result['bonus_type'] == 'Rage' and random.randint(1, 100) <= result['bonus_val'] * 100:
            return random.randint(1, 8)
        else:
            return 0
        
    def check_windup(self, weapon, attacker):
        result = self.weapon_in_list(weapon, self.allowMelee)
        if result['bonus_type'] != 'Wind-up':
            return 0
        elif 'Wind-up' not in attacker or attacker['Wind-up'] == 0: 
            return 1
        else:
            return 2
    
    def chance_this_hit(self, attacker, victim, weapon):
        rate = 0
        w_rate = 0
        self.D(f"change_hit check no weapon: {attacker['spd'] / victim['dex']}")
        if weapon is not None:
            result = self.weapon_in_list(weapon, self.allowTemporary)
            if result:
                weapon_spd = result.get('spd', 0)
                weapon_acc = result.get('acc', 50)
                attacker_spd = attacker['spd'] + weapon_spd
                ratio = attacker_spd / victim['dex']
                w_rate = weapon_acc - 50
            else:
                result = self.weapon_in_list(weapon, self.allowMelee)
                weapon_spd = result.get('spd', 0)
                weapon_acc = result.get('acc', 50)
                attacker_spd = attacker['spd'] + weapon_spd
                ratio = attacker_spd / victim['dex']
                w_rate = weapon_acc - 50
        else:
            ratio = attacker['spd'] / victim['dex']
        self.D(f"ratio {ratio} attspd {attacker['spd']}, vicdex {victim['dex']}")
        if ratio <= 1 / 64:
            rate = 0
        elif ratio <= 1:
            rate = 50 / 7 * (8 * math.sqrt(ratio) - 1)
        elif ratio <= 64:
            rate = 100 - 50 / 7 * (8 * math.sqrt(1 / ratio) - 1)
        else:
            rate = 100
        self.D(f"rate: {rate}")
        rate = rate + w_rate
        self.D(f"final rate: {rate}")
        if random.randint(1, 100) <= rate:
            return True
        else:
            return False

    def is_critical(self):
        basic = 12
        if random.randint(1, 100) <= basic:
            return True
        else:
            return False
        
    def reset_actions(self, weapon):
        actions = []
        if weapon == None:
            if self.simple_output:
                actions = [{'action':'$N挥拳攻击$n的$l', 'damage_type':'瘀伤'}]
            else:
                actions = [{'action':'$N挥拳攻击$n的$l', 'damage_type':'瘀伤'}, {'action':'$N往$n的$l一抓', 'damage_type':'抓伤'}, {'action':'$N往$n的$l狠狠地踢了一脚', 'damage_type':'瘀伤'},\
                        {'action':'$N提起拳头往$n的$l捶去', 'damage_type':'瘀伤'}, {'action':'$N对准$n的$l用力挥出一拳', 'damage_type':'瘀伤'}]
        else:
            result = self.weapon_in_list(weapon, self.allowTemporary)
            if result:
                if 'eff_target' in result and result['eff_target'] == 'me':
                    actions = [{'action':'$N使用了一个' + str(weapon), 'damage_type':result['dam_type']}]
                else:
                    actions = [{'action':'$N向$n扔了一个' + str(weapon), 'damage_type':result['dam_type']}]
                    return actions
            
            result = self.weapon_in_list(weapon, self.allowMelee)
            if result:
                actions = [{'action':'$N挥动$w，斩向$n的$l', 'damage_type':result['dam_type']}, {'action':'$N用$w往$n的$l砍去', 'damage_type':result['dam_type']}, {'action':'$N的$w朝著$n的$l劈将过去', 'damage_type':result['dam_type']}, \
                           {'action':'$N挥舞$w，对准$n的$l一阵乱砍', 'damage_type':result['dam_type']}]
                return actions
        return actions
    
    def weapon_in_list(self, weapon, alllist):
        for item in alllist:
            if weapon in item:
                return item[weapon]
        return None
    
    def armor_in_list(self, armor, alllist):
        for item in alllist:
            if armor in item:
                return item[armor]
        return None

    def select_limb(self, critical = False):
        limbs = []
        if critical:
            limbs = ["头部", "颈部", "後心"]
        else:
            limbs = ["胸口", "胃部", "小腹", "左手", "右手", "左臂", "右臂", "左腿", "右腿", "左脚", "右脚"]
        return limbs
    
    def reset_dodge_actions(self, weapon):
        actions = []
        if self.simple_output:
            actions = ['但是被$n躲开了。']
        else:
            actions = ['但是和$l偏了几寸。', '但是被$n机灵地躲开了。', '但是$n身子一侧，闪了开去。', '但是被$n及时避开。', '但是$n已有准备，不慌不忙的躲开。']
        return actions
    
    def reset_parry_actions(self, weapon):
        if self.simple_output:
            actions = ['但是被$n格开了。']
        else:
            actions = ['只听见「锵」一声，被$n格开了。', '结果「当」地一声被$n挡开了。', '但是被$n用手中的' + weapon + '架开。', '但是$n身子一侧，用手中的' + weapon + '格开。']
        return actions
