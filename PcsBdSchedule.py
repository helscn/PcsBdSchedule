#!/usr/local/bin/python3
# -*- coding: utf-8 -*-

from PySide6.QtCore import Signal,Qt, QRegularExpression, QEvent
from PySide6.QtGui import QRegularExpressionValidator
from PySide6.QtWidgets import QApplication, QMainWindow, QDialog, QMessageBox

from ui.LoginDialog_ui import Ui_LoginDialog
from ui.MainWindow_ui import Ui_MainWindow
from lib.BdReport import PcsBdSchedule,load_config

from random import random
from functools import lru_cache
from datetime import datetime
import requests
import re
import os


class LoginDialog(QDialog):
    logined = Signal(str)
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_LoginDialog()
        self.ui.setupUi(self)
        self.setWindowTitle("登录")
        self.ui.btnLogin.clicked.connect(self.login)
        self.ui.btnExit.clicked.connect(self.reject)
        flags = self.windowFlags()
        flags &= ~Qt.WindowCloseButtonHint
        self.setWindowFlags(flags)
        self.session=requests.session()

    def login(self):
        if not self.ui.userid.text() or not self.ui.password.text():
            return
        
        try:
            userid = self.ui.userid.text()
            password = self.ui.password.text()
            self.session=requests.session()
            login_url = 'http://syeeip.sye.com.cn:8181/bpm/login'
            res = self.session.post(url=login_url, data={'UserName': userid, 'Password': password})
            if '用户名或密码次数输入过多' in res.text:
                QMessageBox.critical(self, "错误", "用户名或密码次数输入过多，请15分钟后重新登录！")
                self.ui.userid.clear()
                self.ui.password.clear()
                self.ui.userid.setFocus()
            elif '用户名或密码错误' in res.text or '输入工号和密码' in res.text:
                QMessageBox.critical(self, "错误", "用户名或密码错误！")
                self.ui.password.clear()
                self.ui.password.setFocus()
            else:
                username = userid
                url='http://syeeip.sye.com.cn:8181/bpm/r?wf_num=R_S007_B016&wf_gridnum=V_S007_G012'
                data={
                    'rdm' : str(random()),
                    'm' : userid,
                    'page': 1,
                    'rows' : 100
                }
                res=self.session.post(url=url,data=data)
                for user in res.json()['rows']:
                    if user['Userid'] == userid:
                        username = user['CnName']
                self.logined.emit(username)
        except Exception as e:
            QMessageBox.critical(self, "错误", str(e))
            
    def reject(self):
        QApplication.quit()


class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        default_config={
            "API":"http://ws-dg.sye.com.cn:8111/Api/D2_DR_TestThick/GetBzPara",
            "SECRET_KEY": "API Secret key",
            "localFaCheckDir": "\\\\172.21.244.15\\p2dpcs\\SM_First",
            "localGroupCheckDir": "\\\\172.21.244.15\\p2dpcs\\SM_Group"
        }
        config_file = 'config.json'
        self.config = load_config(config_file, default_config)

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("PCS背钻生产确认单")
        self.username=""
        self.cookies={}
        self.loginWindow = LoginDialog()
        self.loginWindow.logined.connect(self.logined)
        self.ui.btnExit.clicked.connect(self.exit)
        self.ui.btnLogout.clicked.connect(self.login)
        self.ui.btnPrint.clicked.connect(self.print)

        self.ui.editBatchno.setInputMask("999999999999")
        self.pdctno_pattern = r"^[A-Z]\d{8}[A-Z]\d(\-\d\-\d{4})?$"
        pattern = QRegularExpression(self.pdctno_pattern)
        validator = QRegularExpressionValidator(pattern)
        self.ui.editPdctno.setValidator(validator)


        self.ui.editPdctno.editingFinished.connect(self.edit_pdctno)
        self.ui.editBatchno.editingFinished.connect(self.edit_batchno)

        self.ui.boxProcess.currentIndexChanged.connect(self.select_process)
        self.ui.boxMachine.currentIndexChanged.connect(self.select_machine)
        self.ui.boxType.currentIndexChanged.connect(self.select_type)

        self.loginWindow.show()

    def edit_pdctno(self):
        self.ui.boxProcess.clear()
        self.ui.boxType.clear()
        if not re.fullmatch(self.pdctno_pattern,self.ui.editPdctno.text()):
            QMessageBox.critical(self, "错误", "请输入正确的型号名！")
            self.ui.editPdctno.clear()
            self.ui.editPdctno.setFocus()
            return  
        self.ui.editBatchno.setFocus()

    def login(self):
        self.username = ""
        self.cookies = {}
        self.hide()
        self.loginWindow.ui.userid.clear()
        self.loginWindow.ui.password.clear()
        self.loginWindow.show()
        self.loginWindow.ui.userid.setFocus()

    def logined(self,username:str):
        self.username = username
        self.session = self.loginWindow.session
        self.loginWindow.hide()
        self.ui.lblUserName.setText(username)
        self.ui.lblMessage.setText("")
        self.show()
        self.ui.editPdctno.setFocus()

    def post(self,url:str,data:dict):
        '请输入工号和密码'
        res=self.session.post(url=url,data=data)
        if '请输入工号和密码' in res.text:
            QMessageBox.critical(self, "错误", "请重新登录！")
            self.login()
            return None
        else:
            return res
    def exit(self):
        self.loginWindow.close()
        self.close()

    def check_input(self):
        if not re.fullmatch(self.pdctno_pattern,self.ui.editPdctno.text()):
            QMessageBox.critical(self, "错误", "请输入正确的型号名！")
            self.ui.editPdctno.clear()
            self.ui.editPdctno.setFocus()
            return False
        if not re.fullmatch(r"\d{12}",self.ui.editBatchno.text()):
            QMessageBox.critical(self, "错误", "请输入正确的12位工单号！")
            self.ui.editBatchno.clear()
            self.ui.editBatchno.setFocus()
            return False
        return True

    def check_all(self):
        try:
            self.ui.lblMessage.setText("")
            if not self.check_input(): return False
            if not self.ui.boxProcess.currentText():
                self.ui.lblMessage.setText("该型号没有找到背钻流程！")
                return False
            if not self.ui.boxMachine.currentText(): return False
            if not self.ui.boxType.currentText(): 
                self.ui.lblMessage.setText("没有找到该型号对应的补偿文件！")
                return False
            messages=[]
            process,wip=self.get_bz_process()
            if not process:
                self.ui.lblMessage.setText("没有找到当前型号的背钻流程！")
                return False
            cs_program,ss_program=self.get_bz_prg(self.ui.editPdctno.text(),self.ui.editBatchno.text(),process)
            if cs_program=='' and ss_program=='':
                self.ui.lblMessage.setText("没有找到当前流程的背钻程序！")
                return False
            if wip==0:
                messages.append("当前背钻流程无板！")
            if self.ui.boxType.count()>1 and self.ui.boxType.currentIndex()<self.ui.boxType.count()-1:
                messages.append("已输出批量板补偿文件，请确认是否重做首板！")
            if messages:
                self.ui.lblMessage.setText("\n".join(messages))
            return True
        except Exception as e:
            QMessageBox.critical(self, "错误", str(e))

    def get_pcs_schedule(self,operator:str,pdctno:str,batchno:str,process:str,machine:str):
        # 获取PCS背钻生产确认单
        meas_pdctno=self.get_meas_pn(pdctno,batchno,process)    # 获取量测板厚时的型号
        return PcsBdSchedule(operator,pdctno,batchno,process,machine,meas_pdctno)

    def get_meas_pn(self,pdctno:str,batchno:str,process:str):
        # 获取量测板厚时的PN型号
        regPN=re.compile(r"^([A-Z]\d{8}[A-Z]\d)(\-\d\-\d{4})?_(\d{12})$")
        cs_program,ss_program=self.get_bz_prg(pdctno,batchno,process)
        
        pn=pdctno[:9]
        with os.scandir(self.config['localGroupCheckDir']) as entries:
            sorted_entries = sorted(entries, key=lambda e: e.name, reverse=True)
            for entry in sorted_entries:
                name = entry.name.upper()
                if name.startswith(pn) and name.endswith(batchno) and entry.is_dir():
                    m=regPN.match(name)
                    if m:
                        meas_pdctno,layer,meas_batchno=m.groups()
                        layer = layer or ""
                        meas_pdctno = meas_pdctno + layer
                        meas_cs_program,meas_ss_program=self.get_bz_prg(meas_pdctno,meas_batchno,process)
                        if meas_cs_program==cs_program and meas_ss_program==ss_program and batchno==meas_batchno:
                            # 当背钻程序名相同时，才返回量测板厚时的型号
                            return meas_pdctno

        with os.scandir(self.config['localFaCheckDir']) as entries:
            sorted_entries = sorted(entries, key=lambda e: e.name, reverse=True)
            for entry in sorted_entries:
                name = entry.name.upper()
                if name.startswith(pn) and name.endswith(batchno) and entry.is_dir():
                    m=regPN.match(name)
                    if m:
                        meas_pdctno,layer,meas_batchno=m.groups()
                        layer = layer or ""
                        # 需要同时识别子板和母板型号，子板需要拼接层别
                        meas_pdctno = meas_pdctno + layer
                        meas_cs_program,meas_ss_program=self.get_bz_prg(meas_pdctno,meas_batchno,process)
                        if meas_cs_program==cs_program and meas_ss_program==ss_program and batchno==meas_batchno:
                            # 当背钻程序名相同时，才返回量测板厚时的型号
                            return meas_pdctno

        return ''
                        
    @lru_cache(maxsize=256)
    def get_bz_prg(self,pdctno:str,batchno:str,process:str):
        # 从MES 获取背钻程序名称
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

    def get_bz_process(self):
        # 获取UI界面选择的背钻流程及WIP数量
        process=self.ui.boxProcess.currentText()
        pattern=r"(背钻[1-3]?)\s+\((\d+)P\)"
        match=re.match(pattern,process)
        if match:
            process,wip=match.groups()
            return process,int(wip)
        else:
            return "",0

    def edit_batchno(self):
        try:
            if not self.check_input(): return
            pdctno=self.ui.editPdctno.text()
            url = 'http://syeeip.sye.com.cn:8181/bpm/r?wf_num=R_IT012_B002&wf_gridnum=V_IT012_E002&wf_action=edit&wf_docunid=862df6f509e92045580b94a05d0f65c1d8a9'
            data = {
                'rdm' : str(random()),
                'syxh': pdctno,
                'company': '东莞'
            }
            res = self.post(url=url,data=data)
            if not res: return
            self.ui.boxProcess.clear()
            select_process = ""
            for process in res.json()['rows']:
                if re.fullmatch(r'背钻\d?',process['techname']):
                    text="{} ({}P)".format(process['techname'],int(process['wip'] or 0))
                    self.ui.boxProcess.addItem(text)
                    if int(process['wip'] or 0)>0 and select_process=="":
                        select_process = text
            if select_process:
                self.ui.boxProcess.setCurrentText(select_process)
                self.select_process()
            self.check_all()
        except Exception as e:
            QMessageBox.critical(self, "错误", str(e))

    def select_process(self):
        try:
            self.ui.boxType.clear()
            self.ui.lblMessage.setText("")
            if not self.check_input(): return
            operator=self.username
            pdctno=self.ui.editPdctno.text()
            batchno=self.ui.editBatchno.text()
            process,wip=self.get_bz_process()
            machine=self.ui.boxMachine.currentText()
            if process and machine:
                process,wip=self.get_bz_process()
                sch=self.get_pcs_schedule(operator,pdctno,batchno,process,machine)
                
                CS=sch.CS
                SS=sch.SS
                if (CS and os.path.isdir(CS["localFaPath"])) or (SS and os.path.isdir(SS["localFaPath"])):
                    self.ui.boxType.addItem("首板")
                if (CS and os.path.isdir(CS["localGroupPath"])) or (SS and os.path.isdir(SS["localGroupPath"])):
                    self.ui.boxType.addItem("批量")
                if self.ui.boxType.count()>0:
                    self.ui.boxType.setCurrentIndex(self.ui.boxType.count()-1)
        except Exception as e:
            QMessageBox.critical(self, "错误", str(e.args))

    def select_machine(self):
        self.select_process()
        self.check_all()

    def select_type(self):
        self.check_all()
        if self.ui.boxType.currentIndex()<self.ui.boxType.count()-1:
            QMessageBox.information(self, "提示", "已输出批量板的补偿程序，请确认是否要重新做首板！")

    def print(self):
        if not self.check_all():return
        try:
            operator=self.username
            pdctno=self.ui.editPdctno.text()
            batchno=self.ui.editBatchno.text()
            process,wip=self.get_bz_process()
            machine=self.ui.boxMachine.currentText()
            sch=self.get_pcs_schedule(operator,pdctno,batchno,process,machine)
            if sch.CS or sch.SS:
                self.save(sch,self.ui.boxType.currentText())
            else:
                QMessageBox.information(self, "错误", "无法获取该型号背钻信息！")
        except Exception as e:
            QMessageBox.critical(self, "错误", str(e))



    def save(self,sch, schedule_type):
        try:
            pdctno=sch.pdctno
            batchno=sch.batchno
            process=sch.process
            schedule_type = self.ui.boxType.currentText()
            save_folder = os.path.abspath("./Instructions")
            if not schedule_type:
                QMessageBox.critical(self, "错误", "请选择要输出的加工类型！")
            if not os.path.isdir(save_folder):
                os.mkdir(save_folder)
            file_path=os.path.join(save_folder,"{}_{}_{}_{}_{}_{}.pdf".format(datetime.now().strftime("%Y%m%d_%H%M%S"),pdctno,batchno,process,sch.machine,schedule_type))
            sch.create_schedul_pdf(file_path,schedule_type)
            os.startfile(file_path)
        except Exception as e:
            QMessageBox.critical(self, "错误", str(e))

if __name__ == '__main__':
    app = QApplication([])
    win = MainWindow()
    app.exec()