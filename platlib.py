#platlib
import random
import numpy as np
import squarify
import config as CFG
import matplotlib
import matplotlib.pyplot as plt
from common import get_from_url, get_sname_by_name

def load_chain_plt(userid, members, data, chainid):
    ret = data['chainreport']
    attackers_members = ret['attackers']
    matplotlib.use('Agg')
    plt.figure(figsize=(16, 10))
    plt.title(f"Chain ID:{chainid} 的出枪信息", fontsize=26, pad=20)
    plt.rcParams['font.sans-serif'] = 'Microsoft YaHei'
    plt.rcParams['axes.unicode_minus'] = False
    sorted_list = sorted(attackers_members, key=lambda x: x.get('attacks', {}).get('total', 0), reverse=True)
    values = []
    names = []
    colors = []
    soft_colors = [
            "#8B6AA3", "#E5A06E", "#5C9883", "#C47FB9", "#7FAB6F",
            "#E29680", "#6CAAAE", "#D9A26E", "#7584C6", "#D29CAE",
            "#7FAE8E", "#E69E8E", "#8AA9C6", "#DF9D7A", "#7680AE",
            "#E8A46B", "#809D91", "#E8A09D", "#8E9DB6", "#E8A98B",
            "#8B6AA3", "#E5A06E", "#5C9883", "#C47FB9", "#7FAB6F",
            "#E29680", "#6CAAAE", "#D9A26E", "#7584C6", "#D29CAE",
            "#7FAE8E", "#E69E8E", "#8AA9C6", "#DF9D7A", "#7680AE",
            "#E8A46B", "#809D91", "#E8A09D", "#8E9DB6", "#E8A98B"
    ]
    for value in sorted_list:
        if value['attacks']['total'] > 0:
            if str(value['id']) in members:
                names.append(members[str(value['id'])]['name'] + '(' + str(value['attacks']['total']) + ')')
            else:
                names.append(str(value['id']) + '(' + str(value['attacks']['total']) + ')')
            values.append(value['attacks']['total'])
            if str(value['id']) == userid:
                colors.append("#FFD700")
            else:
                colors.append(random.choice(soft_colors))
        
    total = sum(values)
    sizes = [value/total for value in values]
    threshold = 0.003
    names = [name if size >= threshold else '...' for name, size in zip(names, sizes)]
    squarify.plot(sizes = sizes, label = names, color = colors, alpha = 0.7)
    plt.axis("off")
    plt.savefig(CFG.CHAINLIST, bbox_inches='tight')
    return f"image:{CFG.CHAINLIST}"

def load_odrate_plt(members, searchid):
    matplotlib.use('Agg')
    plt.figure(figsize=(8, 6))
    rate = round(members[searchid]['overdosed'] / (members[searchid]['drugsused'] - members[searchid]['opitaken']), 6)
    plt.title(f"OD:{members[searchid]['overdosed']} xantaken:{members[searchid]['xantaken']} OD/drugused excluding OPI:{rate}", fontsize=16, pad=20)
    plt.rcParams['font.sans-serif'] = 'Microsoft YaHei'
    plt.rcParams['axes.unicode_minus'] = False

    for memberid, member in members.items():
        if member['drugsused'] - member['opitaken'] == 0:
            plt.scatter(member['xantaken'], 0, alpha=0.5, s = 20)
        else:
            plt.scatter(member['xantaken'], member['overdosed'] / (member['drugsused'] - member['opitaken']), alpha=0.5, s = 20)
        if searchid == memberid:
            plt.scatter(member['xantaken'], member['overdosed'] / (member['drugsused'] - member['opitaken']), color ='red', s = 60, zorder = 6, marker = 'p')
            plt.text(member['xantaken'], member['overdosed'] / (member['drugsused'] - member['opitaken']), member['name'], fontsize=16, ha='center', va='bottom', color='black')

    plt.grid(axis='y', linestyle='--', color='gray')  # 显示横向刻度线
    plt.xlabel('xantaken')
    plt.ylabel('OD/drugused excluding OPI')
    # 显示图形
    #plt.show()
    plt.savefig(CFG.ODRATE)
    return CFG.ODRATE

def load_perks_map(data):
    factions = data['factions']
    perks = data['perks']
    data = np.transpose(data['data'])
    matplotlib.use('Agg')
    plt.figure(figsize=(8, 10))
    plt.imshow(data, cmap='YlGn', interpolation='nearest')
    for i in range(len(perks)):
        for j in range(len(factions)):
            plt.text(j, i, f"{data[i, j]}", ha='center', va='center', color='black')

    plt.xticks(range(len(factions)), factions)
    plt.yticks(range(len(perks)), perks)

    plt.rcParams['font.sans-serif'] = 'Microsoft YaHei'
    plt.rcParams['axes.unicode_minus'] = False
    plt.suptitle("水木家族科技树", fontsize=16, y=0.94)
    #plt.show()
    plt.savefig(CFG.ALLPERKS, bbox_inches='tight')
    return CFG.ALLPERKS

def load_rader_plt(card, searchid):
    url = f"https://api.torn.com/v2/user/?selections=hof&key={CFG.APIKEY}&id={searchid}"
    ret = get_from_url(url)
    ret = ret['hof']
    fields = ['Attacks', 'Busts', 'Defends', 'Networth', 'Offences', 'Rank', 'Awards', 'Travel_time', 'Racing_skill']
    ranks = [ret['attacks']['rank'], ret['busts']['rank'], ret['defends']['rank'], ret['networth']['rank'], ret['offences']['rank'], \
              ret['rank']['rank'], ret['awards']['rank'], ret['travel_time']['rank'], ret['racing_skill']['rank']]

    mycolor = ''
    thisranks = [x for x in ranks if x != 0]
    minrank = min(thisranks)

    if minrank < 101:
        mycolor = 'red'
    elif minrank < 1001:
        mycolor = 'orange'
    elif minrank < 10001:
        mycolor = 'yellow'
    else:
        mycolor = 'skyblue'
            
    plt.rcParams['font.sans-serif'] = 'Microsoft YaHei'
    plt.rcParams['axes.unicode_minus'] = False
    plt.style.use('ggplot')
    matplotlib.use('Agg')

    for index, value in enumerate(ranks):
        if value == 0:
            del fields[index]
            del ranks[index]

    # 计算角度
    angles = np.linspace(0, 2*np.pi, len(fields), endpoint=False).tolist()

    fig, ax = plt.subplots(figsize=(7, 6), subplot_kw=dict(polar=True))
    ax.fill(angles, ranks, color=mycolor, alpha=0.25)
    ax.plot(angles, ranks, color=mycolor, marker='o')

    # 自定义圆形刻度
    max_y = int(max(ranks) * 1.1)
    min_y = min(ranks)
    y_cy = max_y - min_y
    custom_radial_ticks = [max_y, int(y_cy * 0.8), int(y_cy * 0.6), int(y_cy * 0.4), int(y_cy * 0.2), min_y]  # 自定义圆形刻度
    ax.set_rticks(custom_radial_ticks)  # 设置圆形刻度

    # 设置属性标签
    ax.set_xticks(angles)
    result_list = []
    for index, item in enumerate(fields):
        result_list.append(item + '(' + str(ranks[index]) + ')')
    ax.set_xticklabels(result_list)
    ax.set_yticklabels([])  # 隐藏刻度标签
    # 设置坐标轴范围
    ax.set_ylim(int(max(ranks) * 1.1), min(ranks))  # 根据等级数据设置坐标轴范围
    ax.set_title(f"{card}在Torn的排名:")
    # 调整X轴标签位置
    ax.set_rlabel_position(0)  # 将X轴标签位置往外移动
    print(fields)
    print(ranks)
    #plt.show()
    plt.savefig(CFG.HOFPNG)
    return CFG.HOFPNG

def load_plt_table(cols, title, data):
    matplotlib.use('agg')
    plt.subplots(figsize=(8, 3))  # 设置图片大小
    table = plt.table(cellText=data, colLabels=cols, cellLoc='center', loc='upper left')
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    # 调整列宽
    cell_dict = table.get_celld()
    for i in range(len(data) + 1):  # 调整前三列宽度
        cell_dict[(i, 0)].set_width(0.3)  # 调整第一列宽度
        cell_dict[(i, 1)].set_width(0.1)  # 调整第二列宽度
        cell_dict[(i, 2)].set_width(0.1)
        for j in range(0, len(cols)):
            cell_dict[(i, j)].set_height(0.1)

    plt.rcParams['font.sans-serif'] = 'Microsoft YaHei'
    plt.rcParams['axes.unicode_minus'] = False
    plt.subplots_adjust(top=1.5)  # 移动标题位置
    plt.title(title, fontsize=16, y=1.1) 
    plt.axis('off')
    plt.tight_layout()  # 自动调整子图参数，使之填充整个图像区域
    plt.savefig(CFG.TEXT2IMG)
    return f"image:{CFG.TEXT2IMG}"

def load_scatter_plt(members, searchid, fname, target = None, myname = None):
    # 散点图，用来显示活跃度
    data = []
    data2 = []
    for userid, member in members.items():
        lv = member["level"] if "level" in member else 0
        hy = member["useractivity"] / member["age"] if "level" in member else 0
        mylist = [lv, hy, userid]
        data.append(mylist)
    
    levels = [item[0] for item in data]
    activities = [item[1] for item in data]
    userid = [item[2] for item in data]

    if target is not None:
        for userid, member in target.items():
            lv = member["level"] if "level" in member else 0
            hy = member["useractivity"] / member["age"] if "level" in member else 0
            mylist = [lv, hy, userid]
            data2.append(mylist)
    
    levels2 = [item[0] for item in data2]
    activities2 = [item[1] for item in data2]
    userid2 = [item[2] for item in data2]
    
    # 设置颜色映射
    cmap = plt.get_cmap('jet')  # 使用'pink'颜色映射
    matplotlib.use('Agg')
    # 绘制散点图，根据活跃度设置颜色
    plt.figure(figsize=(10, 6))
    
    if target is not None:
        plt.scatter(levels, activities, color='blue')
        plt.scatter(levels2, activities2, color='red')
        plt.legend([myname, fname], labelcolor=['blue', 'red'])
    plt.title(f"{fname}的活跃度")
    if searchid != '':
        index = userid.index(searchid)
        card = members[searchid]['name']
        plt.scatter(levels, activities, c=activities, cmap=cmap)
        plt.scatter(levels[index], activities[index], color ='red', s = 100)
        plt.title(f"{card}[{searchid}]在{fname}的活跃度")

    # 添加颜色条
    #cbar = plt.colorbar()
    #cbar.set_label('活跃度')
    plt.rcParams['font.sans-serif'] = 'Microsoft YaHei'
    plt.rcParams['axes.unicode_minus'] = False
    # 添加标签和标题
    plt.xlabel('等级')
    plt.ylabel('日活跃度（秒）')
    
    # 显示图形
    #plt.show()
    plt.savefig(CFG.HYDPNG)
    return CFG.HYDPNG

def load_weeken_scatter_plt(data, myuserid):
    endata = {}
    for faction, factiondata in data.items():
        rank = []
        userid = []
        name = []
        en = []
        for value in factiondata:
            rank.append(value[3])
            userid.append(value[0])
            name.append(value[1])
            en.append(value[2])
        endata[faction] = {'rank': rank, 'userid': userid, 'name': name, 'en': en}

    matplotlib.use('Agg')
    # 绘制散点图，根据活跃度设置颜色
    plt.figure(figsize=(10, 6))
    plt.title(f"水木周能量")
    colors = ['blue', 'purple', 'green', 'yellow', 'orange', 'cyan', 'magenta', 'gray', 'pink', 'brown', 'lime', 'olive', 'teal', 'coral', 'navy', 'margoon', 'indigo', 'black']
    colors = colors[:len(data)]
    i = 0
    for faction, factiondata in endata.items():
        plt.scatter(factiondata['rank'], factiondata['en'], color=colors[i], alpha=0.5, label = faction, s = 20)
        i += 1

        if myuserid in factiondata['userid']:
            index = factiondata['userid'].index(myuserid)
            name = factiondata['name'][index]
            plt.scatter(factiondata['rank'][index], factiondata['en'][index], color ='red', s = 60, zorder = 6, marker = 'p')
            plt.title(f"{name}[{myuserid}]的周能量{factiondata['en'][index]}，在{faction}排名第{factiondata['rank'][index]}。")

    plt.rcParams['font.sans-serif'] = 'Microsoft YaHei'
    plt.rcParams['axes.unicode_minus'] = False
    plt.xticks([100, 80, 60, 40, 20, 1])
    # 添加标签和标题
    plt.xlabel('排名')
    plt.ylabel('周能量')
    plt.grid(axis='y', linestyle='--', color='gray')  # 显示横向刻度线
    plt.gca().invert_xaxis()
    plt.legend()
    # 显示图形
    #plt.show()
    plt.savefig(CFG.EN2PNG)
    return CFG.EN2PNG

def load_hbar_plt(data, fname):
    #横向堆叠图,用于场均出枪排名
    show_count = 20
    sorted_scores = sorted(data.items(), key=lambda x: x[1]['cjcqs'], reverse=True)
    for rank, (data, values) in enumerate(sorted_scores, start = 1):
        values['rank'] = rank

    dict = {}
    for userid, values in sorted_scores:
        if values['rank'] > show_count and values['cjcqs'] > 0:
            continue
        dict[userid] = values
    data = dict

    scores = [data[userid]["cjcqs"] for userid in data]
    ranks = [data[userid]["rank"] for userid in data]
    names = [data[userid]["name"] for userid in data]

    # 确定特定范围的索引
    top1_index = ranks.index(1)
    top2_6_indexes = [i for i, rank in enumerate(ranks) if 2 <= rank <= 5]
    top7_16_indexes = [i for i, rank in enumerate(ranks) if 6 <= rank <= 11]
    others_indexes = [i for i, rank in enumerate(ranks) if 12 <= rank]
    score_zero_indexes = [i for i, score in enumerate(scores) if score == 0]

    # 确定每个条形的高度
    bar_heights = np.arange(len(scores)-1, -1, -1)
    # 绘制堆叠条形图
    matplotlib.use('Agg')
    plt.figure(figsize=(10, 6))
    plt.barh(bar_heights, scores, color='gray')

    # 突出显示特定范围的排名
    plt.barh(bar_heights[top1_index], scores[top1_index], color='red', label='巅峰')
    plt.barh(bar_heights[top2_6_indexes], [scores[i] for i in top2_6_indexes], color='orange', label='好战')
    plt.barh(bar_heights[top7_16_indexes], [scores[i] for i in top7_16_indexes], color='yellow', label='精英')
    plt.barh(bar_heights[others_indexes], [scores[i] for i in others_indexes], color='gray', label='摸鱼')
    # 突出显示分数为0的人名
    plt.barh(bar_heights[score_zero_indexes], [scores[i] for i in score_zero_indexes], color='white', label='消极')

    # 添加人名标签
    #for i, userid in enumerate(data.keys()):
    for i, name in enumerate(names):
        plt.text(-1, bar_heights[i], name, ha='right', va='center')

    plt.rcParams['font.sans-serif'] = 'Microsoft YaHei'
    plt.rcParams['axes.unicode_minus'] = False
    plt.xlabel('显示前'+ str(show_count) + '位以及0枪人员')
    plt.gca().set_yticklabels([])
    plt.yticks([])
    plt.title(fname + '场均出枪数排名')
    plt.legend(loc='lower right')
    #plt.show()
    plt.savefig(CFG.CJCQSPNG)
    return CFG.CJCQSPNG


def load_heat_map(data):
    factions = data['factions']
    data = np.transpose(data['data'])
    matplotlib.use('Agg')
    plt.figure(figsize=(10, 6))
    # 设置阈值
    threshold = 40

    # 定义颜色列表，从淡黄色到深红色
    colors = ['#FFFFCC', '#FFCC99', '#FF9966', '#FF6633', '#FF3300', '#990b0b']

    # 创建自定义颜色映射方案
    cmap_custom = matplotlib.colors.LinearSegmentedColormap.from_list('custom_cmap', colors)

    # 获取数据的最大值
    data_max = np.max(data)

    # 分段设置颜色映射
    cmap_custom.set_over(colors[-1])  # 设置超过最大值的颜色

    # 绘制热点图，使用自定义的颜色映射方案
    plt.imshow(data, cmap=cmap_custom, interpolation='nearest', vmin=0, vmax=threshold, clim=(0, threshold))

    # 添加颜色条
    cbar = plt.colorbar()
    cbar.set_label('人数')
    cname = []
    for value in factions:
        cname.append(get_sname_by_name(value))

    plt.xticks(range(len(factions)), cname)
    plt.yticks(range(len(data)), ['>=13000', '>=11000', '>=9000', '>=7000', '>=5000', '>=3000', '>=0'])

    plt.rcParams['font.sans-serif'] = 'Microsoft YaHei'
    plt.rcParams['axes.unicode_minus'] = False
    plt.title("水木家族周能量消耗")
    #plt.show()
    plt.savefig(CFG.ENALLPNG)
    return CFG.ENALLPNG