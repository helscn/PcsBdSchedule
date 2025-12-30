from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.graphics import renderPDF
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.barcode import qr
from reportlab.lib.units import mm
import os
import re
import json
import requests
from datetime import datetime
from functools import lru_cache
from typing import Dict, Any

# 设置中文字体
def setup_chinese_font():
    """注册中文字体"""
    font_paths = {
        "SimHei":"C:/Windows/Fonts/simhei.ttf",  # 黑体
        "SimSun":"C:/Windows/Fonts/simsun.ttc",  # 宋体
        "SimKai":"C:/Windows/Fonts/simkai.ttf"  # 楷体
    }
    
    for font_name, font_path in font_paths.items():
        if os.path.exists(font_path):
            pdfmetrics.registerFont(TTFont(font_name, font_path))
setup_chinese_font()


def create_qrcode(data,size:float=24.0):
    # 创建二维码对象
    qr_code = qr.QrCodeWidget(data)
    bounds = qr_code.getBounds()
    qr_width = bounds[2] - bounds[0]
    qr_height = bounds[3] - bounds[1]
    drawing=Drawing(size*mm, size*mm, transform=[size*mm/qr_width,0,0,size*mm/qr_height,0,0])
    drawing.add(qr_code)
    return drawing

def load_config(config_path:str, default_config:dict, save_default:bool=False):
    # 从配置文件中读取配置
    if not os.path.exists(config_path):
        if save_default:
            try:
                with open(config_path, 'w', encoding='utf-8') as f:
                    json.dump(default_config, f, ensure_ascii=False, indent=4)
            except Exception as e:
                print(f"错误: 保存默认配置文件 {config_path} 时发生错误: {e}")
        return default_config
    def deep_merge(default_config: Dict[str, Any], user_config: Dict[str, Any]) -> Dict[str, Any]:
        result = default_config.copy()
        for key, value in user_config.items():
            if (key in result and 
                isinstance(result[key], dict) and 
                isinstance(value, dict)):
                result[key] = deep_merge(result[key], value)
            else:
                result[key] = value
        return result

    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            user_config = json.load(f)
        merged_config = deep_merge(default_config, user_config)
        return merged_config
    except json.JSONDecodeError as e:
        print(f"错误: 配置文件 {config_path} JSON 格式错误: {e}")
        return default_config
    except Exception as e:
        print(f"错误: 读取配置文件 {config_path} 时发生错误: {e}")
        return default_config


class PcsBdSchedule(object):
    def __init__(self, operator:str, pdctno:str, batchno:str, process:str="背钻", machine="施莫",mpdctno=''):
        default_config={
            "API":"http://ws-dg.sye.com.cn:8111/Api/D2_DR_TestThick/GetBzPara",
            "SECRET_KEY": "API Secret Key",
            "localFaCheckDir": "\\\\172.21.244.15\\p2dpcs\\SM_First",
            "localGroupCheckDir": "\\\\172.21.244.15\\p2dpcs\\SM_Group",
            "SchmollDirectory":{
                "program":"PCS{BDPN}{LAYER}_{SIDE}{BCODE}.B{CODE}0",
                "prgPath":"/mnt/net1/BZ Program/PCS{BDPN}{LAYER}_{SIDE}{BCODE}.B{CODE}0",
                "FaPath":"/mnt/net3/SM_First/{MPN}_{BATCHNO}/{SIDE}{BCODE}_B{CODE}0",
                "GroupPath":"/mnt/net3/SM_Group/{MPN}_{BATCHNO}/{SIDE}{BCODE}_B{CODE}0",
                "FolderTip":"{SIDE}{BCODE}_B{CODE}0",
                "localPrgPath":"\\\\172.29.19.200\\BZ Program\\PCS{BDPN}{LAYER}_{SIDE}{BCODE}.B{CODE}0",
                "localFaPath":"\\\\172.21.244.15\\p2dpcs\\SM_First\\{MPN}_{BATCHNO}\\{SIDE}{BCODE}_B{CODE}0",
                "localGroupPath":"\\\\172.21.244.15\\p2dpcs\\SM_Group\\{MPN}_{BATCHNO}\\{SIDE}{BCODE}_B{CODE}0"
            },
            "HansDirectory":{
                "FaPath":"H:\\Hans_First\\{MPN}_{BATCHNO}\\{SIDE}{BCODE}_B{CODE}0",
                "GroupPath":"H:\\Hans_Group\\{MPN}_{BATCHNO}\\{SIDE}{BCODE}_B{CODE}0",
                "FolderTip":"{SIDE}{BCODE}_B{CODE}0",
                "localFaPath":"\\\\172.21.244.15\\p2dpcs\\Hans_First\\{MPN}_{BATCHNO}\\{SIDE}{BCODE}_B{CODE}0",
                "localGroupPath":"\\\\172.21.244.15\\p2dpcs\\Hans_Group\\{MPN}_{BATCHNO}\\{SIDE}{BCODE}_B{CODE}0"
            }
        }
        config_path = "config.json"
        self.config = load_config(config_path, default_config, save_default=True)

        self.operator = operator.strip()
        self.pdctno = pdctno.strip()
        if mpdctno:       # 测数时使用的型号名
            self.meas_pdctno = mpdctno
        else:
            self.meas_pdctno = self.pdctno
        self.batchno = batchno.strip()
        self.process = process
        self.pdctno_pattern = r"^[A-Z]\d{8}[A-Z]\d(\-\d\-\d{4})?$"
        if not re.fullmatch(self.pdctno_pattern,self.pdctno):
            raise ValueError("无效的型号名!")
        if not re.fullmatch(r"\d{12}",self.batchno):
            raise ValueError("无效的工单批号!")
        if machine=="Hans":
            self.machine="大族"
        elif machine=="Schmoll":
            self.machine="施莫"
        elif machine=="大族" or machine=="施莫":
            self.machine = machine
        else:
            raise ValueError("无效的机台名称!")
        
    @lru_cache(maxsize=128)
    def get_bz_prg(self,pdctno:str,batchno:str,process:str):
        payload={
            "SecretKey": self.config['SECRET_KEY'],
            "MacNum": "1#",
            "Batchno": batchno,
            "Pdctno": pdctno,
            "TechName": process
        }
        data=requests.post(url=self.config['API'],data=payload).json()
        if 'ExceptionMessage' in data:
            raise ValueError(data['ExceptionMessage'])
        if 'Path_Zdzl_C' in data and data['Path_Zdzl_C']:
            cs_program = os.path.basename(data['Path_Zdzl_C'])
        else:
            cs_program = ""
        if 'Path_Zdzl_S' in data and data['Path_Zdzl_S']:
            ss_program = os.path.basename(data['Path_Zdzl_S'])
        else:
            ss_program = ""
        return cs_program,ss_program

    @property
    def CS(self):
        cs_program,ss_program = self.get_bz_prg(self.pdctno,self.batchno,self.process)
        FULLPN=self.pdctno    # 完整型号名
        MPN=self.meas_pdctno  # 测数时完整型号名
        BATCHNO=self.batchno
        CS={}
        regPN=re.compile(r"^([A-Z]\d{8}[A-Z]\d)(\-\d\-\d{4})?$",re.IGNORECASE)
        m=regPN.match(FULLPN)
        if m:
            LAYER=m.group(2)
            if LAYER:
                LAYER=LAYER[2:]
            else:
                LAYER=""
        else:
           raise ValueError("无效的型号名!")
        if cs_program:
            regPrg=re.compile(r"^(\d{5,6}[A-Z]\d)([CS])\d{4}\-\d\.B(\d)0$")
            m=regPrg.match(cs_program)
            if m:
                BDPN,SIDE,CODE=m.groups()
                BCODE="" if CODE=="0" else CODE
                if self.machine=="施莫":
                    CS={
                        "BDPN":BDPN,
                        "Side":SIDE,
                        "Code":CODE,
                        "FullPN":FULLPN,
                        "MeasPN":MPN,
                        "BatchNo":BATCHNO,
                        "Program":self.config['SchmollDirectory']['program'].format(**locals()),
                        "ProgramPath":self.config['SchmollDirectory']['prgPath'].format(**locals()),
                        "FaDataPath":self.config['SchmollDirectory']['FaPath'].format(**locals()),
                        "GroupDataPath":self.config['SchmollDirectory']['GroupPath'].format(**locals()),
                        "FolderTip":self.config['SchmollDirectory']['FolderTip'].format(**locals()),
                        "localPrgPath":self.config['SchmollDirectory']['localPrgPath'].format(**locals()),
                        "localFaPath":self.config['SchmollDirectory']['localFaPath'].format(**locals()),
                        "localGroupPath":self.config['SchmollDirectory']['localGroupPath'].format(**locals())
                    }
                elif self.machine=="大族":
                    CS={
                        "BDPN":BDPN,
                        "Side":SIDE,
                        "Code":CODE,
                        "FullPn":FULLPN,
                        "MeasPN":MPN,
                        "BatchNo":BATCHNO,
                        "Program":"",
                        "ProgramPath":"",
                        "FaDataPath":self.config['HansDirectory']['FaPath'].format(**locals()),
                        "GroupDataPath":self.config['HansDirectory']['GroupPath'].format(**locals()),
                        "FolderTip":self.config['SchmollDirectory']['FolderTip'].format(**locals()),
                        "localFaPath":self.config['HansDirectory']['localFaPath'].format(**locals()),
                        "localGroupPath":self.config['HansDirectory']['localGroupPath'].format(**locals())
                    }
        return CS

    @property
    def SS(self):
        cs_program,ss_program = self.get_bz_prg(self.pdctno,self.batchno,self.process)
        FULLPN=self.pdctno    # 完整型号名
        MPN=self.meas_pdctno  # 测数时完整型号名
        BATCHNO=self.batchno
        SS={}
        regPN=re.compile(r"^([A-Z]\d{8}[A-Z]\d)(\-\d\-\d{4})?$",re.IGNORECASE)
        m=regPN.match(FULLPN)
        if m:
            LAYER=m.group(2)
            if LAYER:
                LAYER=LAYER[2:]
            else:
                LAYER=""
        else:
            raise ValueError("无效的型号名!")
        if ss_program:
            regPrg=re.compile(r"^(\d{5,6}[A-Z]\d)([CS])\d{4}\-\d\.B(\d)0$")
            m=regPrg.match(ss_program)
            if m:
                BDPN,SIDE,CODE=m.groups()
                BCODE="" if CODE=="0" else CODE
                if self.machine=="施莫":
                    SS={
                        "BDPN":BDPN,
                        "Side":SIDE,
                        "Code":CODE,
                        "FullPn":FULLPN,
                        "MeasPN":MPN,
                        "BatchNo":BATCHNO,
                        "Program":self.config['SchmollDirectory']['program'].format(**locals()),
                        "ProgramPath":self.config['SchmollDirectory']['prgPath'].format(**locals()),
                        "FaDataPath":self.config['SchmollDirectory']['FaPath'].format(**locals()),
                        "GroupDataPath":self.config['SchmollDirectory']['GroupPath'].format(**locals()),
                        "FolderTip":self.config['SchmollDirectory']['FolderTip'].format(**locals()),
                        "localPrgPath":self.config['SchmollDirectory']['localPrgPath'].format(**locals()),
                        "localFaPath":self.config['SchmollDirectory']['localFaPath'].format(**locals()),
                        "localGroupPath":self.config['SchmollDirectory']['localGroupPath'].format(**locals())
                    }
                elif self.machine=="大族":
                    SS={
                        "BDPN":BDPN,
                        "Side":SIDE,
                        "Code":CODE,
                        "FullPn":FULLPN,
                        "MeasPN":MPN,
                        "BatchNo":BATCHNO,
                        "Program":"",
                        "ProgramPath":"",
                        "FaDataPath":self.config['HansDirectory']['FaPath'].format(**locals()),
                        "GroupDataPath":self.config['HansDirectory']['GroupPath'].format(**locals()),
                        "FolderTip":self.config['SchmollDirectory']['FolderTip'].format(**locals()),
                        "localFaPath":self.config['HansDirectory']['localFaPath'].format(**locals()),
                        "localGroupPath":self.config['HansDirectory']['localGroupPath'].format(**locals())
                    }
        return SS

    def create_schedul_pdf(self,file_path:str,schedule_type:str):
        CS=self.CS
        SS=self.SS
        if not CS and not SS:
            return False
        c = canvas.Canvas(file_path, pagesize=A4)
        width, height = A4      # 595.28 * 841.89
        
        offset = 50
        c.setFont("SimHei", 18)
        c.drawString(190, height - offset, "{}机PCS背钻生产确认单".format(self.machine))
        
        c.setFont("SimSun", 10)
        offset += 50
        c.drawString(100, height - offset, "□ 型号：{}".format(self.pdctno))
        c.drawString(350, height - offset, "□ 流程：{}".format(self.process))
        offset += 20
        c.drawString(100, height - offset, "□ 工单：{}".format(self.batchno))
        c.drawString(350, height - offset, "□ 机台：_________")
        offset += 20
        c.drawString(100, height - offset, "□ 类型：{}".format(schedule_type))

        if CS:
            if self.machine=="施莫":
                offset += 40
                c.drawString(50, height - offset, "────────────────────────────────────────────────")
                offset += 40
                c.setFont("SimHei", 12)
                c.drawString(100, height - offset, "CS面{}：".format(self.process))
                c.setFont("SimSun", 10)
                offset += 20
                c.drawString(100, height - offset, "□ 背钻程序:{}".format(CS['Program']))
                c.drawString(350, height - offset, "□ {}补偿文件路径 {}：".format(schedule_type,CS['FolderTip']))
                offset += 80
                ProgramPath=create_qrcode(CS['ProgramPath'])
                renderPDF.draw(ProgramPath, c, 110, height - offset)
                if schedule_type=="首板":
                    FaDataPath=create_qrcode(CS['FaDataPath'])
                    renderPDF.draw(FaDataPath, c, 360, height - offset)
                elif schedule_type=="批量":
                    FaDataPath=create_qrcode(CS['GroupDataPath'])
                    renderPDF.draw(FaDataPath, c, 360, height - offset)
                offset += 40
                c.drawString(100, height - offset, "员工签名:")
                c.drawString(350, height - offset, "领技工签名:")
            elif self.machine=="大族":
                offset += 40
                c.drawString(50, height - offset, "────────────────────────────────────────────────")
                offset += 40
                c.setFont("SimHei", 12)
                c.drawString(100, height - offset, "CS面{}：".format(self.process))
                c.setFont("SimSun", 10)
                offset += 20
                c.drawString(100, height - offset, "□ {}程序路径 {}:".format(schedule_type,CS['FolderTip']))
                offset += 80
                if schedule_type=="首板":
                    FaDataPath=create_qrcode(CS['FaDataPath'])
                    renderPDF.draw(FaDataPath, c, 110, height - offset)
                elif schedule_type=="批量":
                    FaDataPath=create_qrcode(CS['GroupDataPath'])
                    renderPDF.draw(FaDataPath, c, 110, height - offset)
                offset += 40
                c.drawString(100, height - offset, "员工签名:")
                c.drawString(350, height - offset, "领技工签名:")
        if SS:
            if self.machine=="施莫":
                offset += 40
                c.drawString(50, height - offset, "────────────────────────────────────────────────")
                offset += 40
                c.setFont("SimHei", 12)
                c.drawString(100, height - offset, "SS面{}：".format(self.process))
                c.setFont("SimSun", 10)
                offset += 20
                c.drawString(100, height - offset, "□ 背钻程序:{}".format(SS['Program']))
                c.drawString(350, height - offset, "□ {}补偿文件路径 {}：".format(schedule_type,SS['FolderTip']))
                offset += 80
                ProgramPath=create_qrcode(SS['ProgramPath'])
                renderPDF.draw(ProgramPath, c, 110, height - offset)
                if schedule_type=="首板":
                    FaDataPath=create_qrcode(SS['FaDataPath'])
                    renderPDF.draw(FaDataPath, c, 360, height - offset)
                elif schedule_type=="批量":
                    FaDataPath=create_qrcode(SS['GroupDataPath'])
                    renderPDF.draw(FaDataPath, c, 360, height - offset)
                offset += 40
                c.drawString(100, height - offset, "员工签名:")
                c.drawString(350, height - offset, "领技工签名:")
            elif self.machine=="大族":
                offset += 40
                c.drawString(50, height - offset, "────────────────────────────────────────────────")
                offset += 40
                c.setFont("SimHei", 12)
                c.drawString(100, height - offset, "SS面{}：".format(self.process))
                c.setFont("SimSun", 10)
                offset += 20
                c.drawString(100, height - offset, "□ {}程序路径 {}:".format(schedule_type,SS['FolderTip']))
                offset += 80
                if schedule_type=="首板":
                    FaDataPath=create_qrcode(SS['FaDataPath'])
                    renderPDF.draw(FaDataPath, c, 110, height - offset)
                elif schedule_type=="批量":
                    FaDataPath=create_qrcode(SS['GroupDataPath'])
                    renderPDF.draw(FaDataPath, c, 110, height - offset)
                offset += 40
                c.drawString(100, height - offset, "员工签名:")
                c.drawString(350, height - offset, "领技工签名:")

        c.drawString(100, 40, "打印人员：{}".format(self.operator))
        c.drawString(350, 40, "打印时间：{}".format(datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        c.showPage()
        c.save()

# 运行示例
if __name__ == "__main__":
    Pdctno="Q14116118A0"
    Batchno="000030731766"
    TechName="背钻"
    sch=PcsBdSchedule("helscn",Pdctno,Batchno,TechName,"大族")
    sch.create_schedul_pdf("schedule.pdf","批量")
    # os.startfile("schedule.pdf", "print")

