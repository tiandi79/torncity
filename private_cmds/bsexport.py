# bsexport
from common import *
import xlwt

async def run(groupid, qqid, card, params):
    result, msg = check_params(params)
    if result < 0:
        send_private_msg(msg, qqid, 'text')
    elif result == 1:
        ret = show(qqid)
        send_private_msg(ret, qqid, 'text')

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
    cmd = "命令：bsexport"
    des = "功能：导出当前YATA里的帮派成员BS数据"
    ex = "例子：bsexport"
    return cmd + '\n' + des + '\n' + ex

def show(qqid):
    ret = []
    ret.append(['ID', 'NAME', 'TOTAL', 'STR', 'DEF', 'SPD', 'DEX'])
    datas = get_bs_from_yata()
    for userid, data in datas.items():
        ret.append([userid, data['name'], data['stats_total'], data['stats_strength'], data['stats_defense'], data['stats_speed'], data['stats_dexterity']])            
    if len(ret) == 0:
        ret = "当前没有bs数据。\n"
    else:
        workbook = xlwt.Workbook()
        sheet = workbook.add_sheet('Sheet1')        
        for row_index, row in enumerate(ret):
            for col_index, value in enumerate(row):
                sheet.write(row_index, col_index, value)

        try:
            workbook.save(CFG.BSEXPORTFILE)
            ret = sendfiletoftp(CFG.BSEXPORTFILE, 'bs.xls')
            ret = f"导出成功，请点击下载：{ret}"
        except Exception as e:
            print(f"保存文件时出错: {e}")
            ret = '保存文件时出错.' 
    return ret