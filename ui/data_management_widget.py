#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据管理模块
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, 
                             QMessageBox, QGroupBox, QFileDialog, QLabel,
                             QSpacerItem, QSizePolicy)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from data_handler import JsonHandler
import json
from datetime import datetime
import shutil

class DataManagementWidget(QWidget):
    """数据管理界面类"""
    
    def __init__(self):
        """初始化数据管理界面"""
        super().__init__()
        self.json_handler = JsonHandler()
        self.init_ui()
    
    def init_ui(self):
        """初始化UI界面"""
        # 主布局
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # 标题
        title_label = QLabel("数据管理")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                font-size: 24px;
                font-weight: bold;
                color: #2c3e50;
                margin-bottom: 20px;
            }
        """)
        main_layout.addWidget(title_label)
        
        # 数据备份组
        backup_group = QGroupBox("数据备份")
        backup_group.setStyleSheet("""
            QGroupBox {
                font-size: 16px;
                font-weight: bold;
                border: 2px solid #f39c12;
                border-radius: 8px;
                margin-top: 1ex;
                padding-top: 20px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top center;
                padding: 0 10px;
                color: #f39c12;
            }
        """)
        
        backup_layout = QVBoxLayout(backup_group)
        
        # 备份说明
        backup_info = QLabel("定期备份数据可以防止数据丢失。点击下方按钮创建数据备份。")
        backup_info.setWordWrap(True)
        backup_info.setStyleSheet("""
            QLabel {
                font-size: 14px;
                color: #7f8c8d;
                margin: 10px;
            }
        """)
        backup_layout.addWidget(backup_info)
        
        # 备份按钮
        backup_button_layout = QHBoxLayout()
        backup_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        self.backup_button = QPushButton("创建备份")
        self.backup_button.setFixedSize(120, 40)
        self.backup_button.setStyleSheet("""
            QPushButton {
                background-color: #f39c12;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #e67e22;
            }
            QPushButton:pressed {
                background-color: #d35400;
            }
        """)
        self.backup_button.clicked.connect(self.create_backup)
        backup_button_layout.addWidget(self.backup_button)
        
        backup_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        backup_layout.addLayout(backup_button_layout)
        
        main_layout.addWidget(backup_group)
        
        # 数据恢复组
        restore_group = QGroupBox("数据恢复")
        restore_group.setStyleSheet("""
            QGroupBox {
                font-size: 16px;
                font-weight: bold;
                border: 2px solid #e74c3c;
                border-radius: 8px;
                margin-top: 1ex;
                padding-top: 20px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top center;
                padding: 0 10px;
                color: #e74c3c;
            }
        """)
        
        restore_layout = QVBoxLayout(restore_group)
        
        # 恢复说明
        restore_info = QLabel("从备份文件恢复数据。注意：此操作将覆盖当前数据，请谨慎操作。")
        restore_info.setWordWrap(True)
        restore_info.setStyleSheet("""
            QLabel {
                font-size: 14px;
                color: #7f8c8d;
                margin: 10px;
            }
        """)
        restore_layout.addWidget(restore_info)
        
        # 恢复按钮
        restore_button_layout = QHBoxLayout()
        restore_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        self.restore_button = QPushButton("恢复数据")
        self.restore_button.setFixedSize(120, 40)
        self.restore_button.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
            QPushButton:pressed {
                background-color: #a93226;
            }
        """)
        self.restore_button.clicked.connect(self.restore_data)
        restore_button_layout.addWidget(self.restore_button)
        
        restore_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        restore_layout.addLayout(restore_button_layout)
        
        main_layout.addWidget(restore_group)
        
        # 数据导出组
        export_group = QGroupBox("数据导出")
        export_group.setStyleSheet("""
            QGroupBox {
                font-size: 16px;
                font-weight: bold;
                border: 2px solid #9b59b6;
                border-radius: 8px;
                margin-top: 1ex;
                padding-top: 20px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top center;
                padding: 0 10px;
                color: #9b59b6;
            }
        """)
        
        export_layout = QVBoxLayout(export_group)
        
        # 导出说明
        export_info = QLabel("将数据导出为Excel格式，便于在其他系统中使用。")
        export_info.setWordWrap(True)
        export_info.setStyleSheet("""
            QLabel {
                font-size: 14px;
                color: #7f8c8d;
                margin: 10px;
            }
        """)
        export_layout.addWidget(export_info)
        
        # 导出按钮
        export_button_layout = QHBoxLayout()
        export_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        self.export_button = QPushButton("导出为Excel")
        self.export_button.setFixedSize(120, 40)
        self.export_button.setStyleSheet("""
            QPushButton {
                background-color: #9b59b6;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #8e44ad;
            }
            QPushButton:pressed {
                background-color: #7d3c98;
            }
        """)
        self.export_button.clicked.connect(self.export_to_excel)
        export_button_layout.addWidget(self.export_button)
        
        export_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        export_layout.addLayout(export_button_layout)
        
        main_layout.addWidget(export_group)
        
        # 数据导入组
        import_group = QGroupBox("数据导入")
        import_group.setStyleSheet("""
            QGroupBox {
                font-size: 16px;
                font-weight: bold;
                border: 2px solid #3498db;
                border-radius: 8px;
                margin-top: 1ex;
                padding-top: 20px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top center;
                padding: 0 10px;
                color: #3498db;
            }
        """)
        
        import_layout = QVBoxLayout(import_group)
        
        # 导入说明
        import_info = QLabel("从Excel文件导入数据。注意：请使用正确的模板格式。")
        import_info.setWordWrap(True)
        import_info.setStyleSheet("""
            QLabel {
                font-size: 14px;
                color: #7f8c8d;
                margin: 10px;
            }
        """)
        import_layout.addWidget(import_info)
        
        # 导入按钮
        import_button_layout = QHBoxLayout()
        import_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        self.import_button = QPushButton("导入Excel")
        self.import_button.setFixedSize(120, 40)
        self.import_button.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #1f618d;
            }
        """)
        self.import_button.clicked.connect(self.import_from_excel)
        import_button_layout.addWidget(self.import_button)
        
        import_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        import_layout.addLayout(import_button_layout)
        
        main_layout.addWidget(import_group)
        
        # 数据清理组
        clear_group = QGroupBox("数据清理")
        clear_group.setStyleSheet("""
            QGroupBox {
                font-size: 16px;
                font-weight: bold;
                border: 2px solid #e67e22;
                border-radius: 8px;
                margin-top: 1ex;
                padding-top: 20px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top center;
                padding: 0 10px;
                color: #e67e22;
            }
        """)
        
        clear_layout = QVBoxLayout(clear_group)
        
        # 清理说明
        clear_info = QLabel("清除所有已添加的工作量记录数据。注意：此操作不可恢复，请谨慎操作。")
        clear_info.setWordWrap(True)
        clear_info.setStyleSheet("""
            QLabel {
                font-size: 14px;
                color: #7f8c8d;
                margin: 10px;
            }
        """)
        clear_layout.addWidget(clear_info)
        
        # 清理按钮
        clear_button_layout = QHBoxLayout()
        clear_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        self.clear_button = QPushButton("清理数据")
        self.clear_button.setFixedSize(120, 40)
        self.clear_button.setStyleSheet("""
            QPushButton {
                background-color: #e67e22;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #d35400;
            }
            QPushButton:pressed {
                background-color: #a04000;
            }
        """)
        self.clear_button.clicked.connect(self.clear_all_data)
        clear_button_layout.addWidget(self.clear_button)
        
        clear_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        clear_layout.addLayout(clear_button_layout)
        
        main_layout.addWidget(clear_group)
        
        # 添加弹簧
        main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
    
    def create_backup(self):
        """创建数据备份"""
        try:
            # 生成备份文件名
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = f"backup_{timestamp}.json"
            
            # 创建备份数据
            backup_data = {
                "backup_time": datetime.now().isoformat(),
                "work_records": self.json_handler.load_work_records(),
                "work_types": self.json_handler.load_work_types(),
                "personnel_info": self.json_handler.load_personnel_info(),
                "district_info": self.json_handler.load_district_info(),
                # 添加缺失的备份数据
                "repair_items": self.json_handler.get_repair_items(),
                "repair_status": self.json_handler.get_repair_status(),
                "posts_info": self.json_handler.load_post_info()  # 岗位信息
            }
            
            # 保存备份文件
            with open(backup_filename, 'w', encoding='utf-8') as f:
                json.dump(backup_data, f, ensure_ascii=False, indent=2)
            
            QMessageBox.information(self, "成功", f"数据备份创建成功！\n备份文件: {backup_filename}")
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"创建数据备份失败: {str(e)}")
    
    def restore_data(self):
        """恢复数据"""
        try:
            # 确认操作
            reply = QMessageBox.question(self, "确认", 
                                       "此操作将覆盖当前所有数据，是否继续？",
                                       QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            
            if reply == QMessageBox.StandardButton.No:
                return
            
            # 选择备份文件
            file_path, _ = QFileDialog.getOpenFileName(self, "选择备份文件", "", "JSON Files (*.json)")
            
            if not file_path:
                return
            
            # 读取备份文件
            with open(file_path, 'r', encoding='utf-8') as f:
                backup_data = json.load(f)
            
            # 恢复数据
            # 逐个保存工作记录
            for record in backup_data["work_records"]:
                self.json_handler.save_work_record(record)
            # 逐个保存工作类型
            for work_type in backup_data["work_types"]:
                self.json_handler.save_work_type(work_type)
            # 逐个保存人员信息
            # 处理personnel_info可能是字典的情况
            personnel_info = backup_data["personnel_info"]
            if isinstance(personnel_info, dict):
                # 如果是字典，将其转换为列表
                self.json_handler.save_personnel(personnel_info)
            elif isinstance(personnel_info, list):
                # 如果是列表，逐个保存
                for person in personnel_info:
                    self.json_handler.save_personnel(person)
            else:
                # 其他情况，尝试直接保存
                self.json_handler.save_personnel(personnel_info)
                
            self.json_handler.save_district_info(backup_data["district_info"])
            
            # 恢复新增的数据类型
            # 恢复岗位信息
            if "posts_info" in backup_data:
                posts_info = backup_data["posts_info"]
                if isinstance(posts_info, list):
                    for post in posts_info:
                        self.json_handler.save_post(post)
            
            # 恢复报修事项
            if "repair_items" in backup_data:
                repair_items = backup_data["repair_items"]
                if isinstance(repair_items, list):
                    for item in repair_items:
                        self.json_handler.save_repair_item(item)
            
            # 恢复修复情况
            if "repair_status" in backup_data:
                repair_status = backup_data["repair_status"]
                if isinstance(repair_status, list):
                    for status in repair_status:
                        self.json_handler.save_repair_status(status)
            
            QMessageBox.information(self, "成功", "数据恢复成功！")
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"数据恢复失败: {str(e)}")
    
    def export_to_excel(self):
        """导出数据到Excel"""
        try:
            # 检查是否安装了openpyxl
            try:
                from openpyxl import Workbook
            except ImportError:
                QMessageBox.critical(self, "错误", "缺少openpyxl库，请先安装：pip install openpyxl")
                return
            
            # 获取所有工作记录
            records = self.json_handler.load_work_records()
            
            if not records:
                QMessageBox.information(self, "提示", "没有数据可导出")
                return
            
            # 选择保存路径
            file_path, _ = QFileDialog.getSaveFileName(self, "保存Excel文件", "workload_data.xlsx", "Excel Files (*.xlsx)")
            
            if not file_path:
                return
            
            # 创建工作簿
            wb = Workbook()
            
            # 创建工作表
            ws = wb.active
            ws.title = "工作量统计"
            
            # 写入表头（按照要求的字段顺序）
            headers = [
                "工作类型", "施工人员", "下派人员", "客户名称", "联系电话", "业务号", "订单号", 
                "报修地址", "报修事项", "下派时间", "竣工时间", "修复情况"
            ]
            ws.append(headers)
            
            # 写入数据（按照要求的字段顺序）
            for record in records:
                # 处理工作类型
                work_types_names = record.get("work_types_names", [])
                work_type_text = ", ".join(work_types_names) if work_types_names else ""
                
                row = [
                    work_type_text,                              # 工作类型
                    record.get("maintainer_name", ""),           # 施工人员
                    record.get("dispatcher_name", ""),           # 下派人员
                    record.get("customer_name", ""),             # 客户名称
                    record.get("phone", ""),                     # 联系电话
                    record.get("business_number", ""),           # 业务号
                    record.get("order_number", ""),              # 订单号
                    record.get("address", ""),                   # 报修地址
                    record.get("repair_item_name", ""),          # 报修事项
                    record.get("dispatch_time", ""),             # 下派时间
                    record.get("completion_time", ""),           # 竣工时间
                    record.get("repair_status_name", "")         # 修复情况
                ]
                ws.append(row)
            
            # 保存文件
            wb.save(file_path)
            
            QMessageBox.information(self, "成功", f"数据导出成功！\n文件位置: {file_path}")
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"导出数据到Excel失败: {str(e)}")
    
    def import_from_excel(self):
        """从Excel导入数据"""
        try:
            # 检查是否安装了openpyxl
            try:
                import openpyxl
            except ImportError:
                QMessageBox.critical(self, "错误", "缺少openpyxl库，请先安装：pip install openpyxl")
                return
            
            # 选择Excel文件
            file_path, _ = QFileDialog.getOpenFileName(self, "选择Excel文件", "", "Excel Files (*.xlsx *.xls)")
            
            if not file_path:
                return
            
            # 读取Excel文件
            wb = openpyxl.load_workbook(file_path)
            ws = wb.active
            
            # 获取表头
            headers = [cell.value for cell in ws[1]]
            
            # 检查表头是否符合要求（与导出功能保持一致）
            required_headers = ["工作类型", "施工人员", "下派人员", "客户名称", "联系电话", "业务号", "订单号", "报修地址", "报修事项", "下派时间", "竣工时间", "修复情况"]
            if not all(header in headers for header in required_headers):
                QMessageBox.critical(self, "错误", f"Excel文件格式不正确。请确保包含以下列：{', '.join(required_headers)}")
                return
            
            # 获取各列索引
            work_type_col = headers.index("工作类型")
            maintainer_col = headers.index("施工人员")
            dispatcher_col = headers.index("下派人员")
            customer_name_col = headers.index("客户名称")
            phone_col = headers.index("联系电话")
            business_number_col = headers.index("业务号")
            order_number_col = headers.index("订单号")
            address_col = headers.index("报修地址")
            repair_item_col = headers.index("报修事项")
            dispatch_time_col = headers.index("下派时间")
            completion_time_col = headers.index("竣工时间")
            repair_status_col = headers.index("修复情况")
            
            # 读取数据行
            imported_count = 0
            error_count = 0
            
            for row_num, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
                try:
                    # 获取行数据
                    work_types = row[work_type_col] if row[work_type_col] else ""
                    maintainer = row[maintainer_col] if row[maintainer_col] else ""
                    dispatcher = row[dispatcher_col] if row[dispatcher_col] else ""
                    customer_name = row[customer_name_col] if row[customer_name_col] else ""
                    phone = row[phone_col] if row[phone_col] else ""
                    business_number = row[business_number_col] if row[business_number_col] else ""
                    # 订单号
                    order_number = row[order_number_col] if row[order_number_col] else ""
                    # 确保订单号作为字符串处理，避免整数溢出
                    order_number = str(order_number)
                    address = row[address_col] if row[address_col] else ""
                    repair_item = row[repair_item_col] if row[repair_item_col] else ""
                    dispatch_time = row[dispatch_time_col] if row[dispatch_time_col] else ""
                    completion_time = row[completion_time_col] if row[completion_time_col] else ""
                    repair_status = row[repair_status_col] if row[repair_status_col] else ""
                    
                    # 处理日期和时间格式
                    if isinstance(dispatch_time, datetime):
                        dispatch_time = dispatch_time.strftime("%Y-%m-%d %H:%M")
                    elif isinstance(dispatch_time, str) and dispatch_time:
                        # 验证时间格式
                        try:
                            # 先尝试"%Y-%m-%d %H:%M:%S"格式
                            datetime.strptime(dispatch_time, "%Y-%m-%d %H:%M:%S")
                            # 如果成功，格式化为标准格式
                            dt_obj = datetime.strptime(dispatch_time, "%Y-%m-%d %H:%M:%S")
                            dispatch_time = dt_obj.strftime("%Y-%m-%d %H:%M")
                        except ValueError:
                            try:
                                # 再尝试"%Y-%m-%d %H:%M"格式
                                datetime.strptime(dispatch_time, "%Y-%m-%d %H:%M")
                            except ValueError:
                                pass  # 保持原格式
                    
                    if isinstance(completion_time, datetime):
                        completion_time = completion_time.strftime("%Y-%m-%d %H:%M")
                    elif isinstance(completion_time, str) and completion_time:
                        # 验证时间格式
                        try:
                            # 先尝试"%Y-%m-%d %H:%M:%S"格式
                            datetime.strptime(completion_time, "%Y-%m-%d %H:%M:%S")
                            # 如果成功，格式化为标准格式
                            dt_obj = datetime.strptime(completion_time, "%Y-%m-%d %H:%M:%S")
                            completion_time = dt_obj.strftime("%Y-%m-%d %H:%M")
                        except ValueError:
                            try:
                                # 再尝试"%Y-%m-%d %H:%M"格式
                                datetime.strptime(completion_time, "%Y-%m-%d %H:%M")
                            except ValueError:
                                pass  # 保持原格式
                    
                    # 处理工作类型
                    work_types_names = []
                    work_types_ids = []
                    if work_types:
                        # 分割多个工作类型
                        work_type_list = [wt.strip() for wt in str(work_types).split(",")]
                        work_types_names = work_type_list
                        
                        # 为每个工作类型查找对应的ID（修复：不再使用简单的数字序列）
                        work_types_ids = []
                        all_work_types = self.json_handler.load_work_types()
                        for work_type_name in work_type_list:
                            # 查找匹配的工作类型ID
                            found_id = None
                            for wt in all_work_types:
                                if wt["name"] == work_type_name:
                                    found_id = wt["id"]
                                    break
                            # 如果找不到匹配的ID，使用默认值1（装移宽带）
                            work_types_ids.append(found_id if found_id is not None else 1)
                    
                    # 从下派时间中提取日期
                    record_date = ""
                    if dispatch_time:
                        try:
                            # 从下派时间中提取日期部分
                            if isinstance(dispatch_time, str):
                                # 如果是字符串格式的时间，提取日期部分
                                # 先尝试"%Y-%m-%d %H:%M:%S"格式
                                try:
                                    dt_obj = datetime.strptime(dispatch_time, "%Y-%m-%d %H:%M:%S")
                                except ValueError:
                                    # 再尝试"%Y-%m-%d %H:%M"格式
                                    dt_obj = datetime.strptime(dispatch_time, "%Y-%m-%d %H:%M")
                                record_date = dt_obj.strftime("%Y-%m-%d")
                            elif isinstance(dispatch_time, datetime):
                                # 如果是datetime对象，直接格式化为日期字符串
                                record_date = dispatch_time.strftime("%Y-%m-%d")
                        except ValueError:
                            # 如果日期格式不正确，保持为空
                            record_date = ""
                    
                    # 构造记录数据
                    record = {
                        "date": record_date,
                        "address": address,
                        "phone": phone,
                        "repair_item_name": repair_item,
                        "dispatcher_name": dispatcher,
                        "maintainer_name": maintainer,
                        "dispatch_time": dispatch_time,
                        "completion_time": completion_time,
                        "repair_status_name": repair_status,
                        "work_types_names": work_types_names,
                        "work_types_ids": work_types_ids,
                        "customer_name": customer_name,
                        "business_number": business_number,
                        "order_number": order_number
                    }
                    
                    # 保存记录
                    if self.json_handler.save_work_record(record):
                        imported_count += 1
                    else:
                        error_count += 1
                        
                except Exception as e:
                    error_count += 1
                    print(f"处理第{row_num}行数据时出错: {str(e)}")
            
            # 显示导入结果
            QMessageBox.information(self, "导入完成", f"数据导入完成！\n成功导入: {imported_count} 条记录\n导入失败: {error_count} 条记录")
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"导入数据失败: {str(e)}")
    
    def clear_all_data(self):
        """清理所有工作记录数据，包含三次确认机制"""
        # 第一次确认
        reply1 = QMessageBox.question(
            self, 
            "数据清理确认", 
            "您确定要清除所有工作量记录数据吗？\n\n此操作将删除所有已录入的工作记录，且不可恢复。\n\n点击'是'继续，点击'否'取消操作。",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply1 == QMessageBox.StandardButton.No:
            return
        
        # 第二次确认
        reply2 = QMessageBox.warning(
            self, 
            "数据清理确认", 
            "请再次确认：您确定要清除所有工作量记录数据吗？\n\n此操作不可撤销，所有工作记录将被永久删除。\n\n点击'是'继续，点击'否'取消操作。",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply2 == QMessageBox.StandardButton.No:
            return
        
        # 第三次确认
        reply3 = QMessageBox.critical(
            self, 
            "最后确认", 
            "最后确认：您确定要清除所有工作量记录数据吗？\n\n这是最后一次确认机会，点击'是'将立即执行数据清理操作。\n\n点击'是'执行清理，点击'否'取消操作。",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply3 == QMessageBox.StandardButton.No:
            return
        
        # 执行清理操作
        try:
            # 获取清理前的记录数
            records_before = len(self.json_handler.load_work_records())
            
            # 清理所有工作记录
            if self.json_handler.clear_all_work_records():
                # 获取清理后的记录数
                records_after = len(self.json_handler.load_work_records())
                
                QMessageBox.information(
                    self, 
                    "成功", 
                    f"数据清理成功！\n\n清理前记录数: {records_before}\n清理后记录数: {records_after}\n\n共清除 {records_before - records_after} 条记录。"
                )
            else:
                QMessageBox.critical(self, "错误", "数据清理失败，请检查系统权限或磁盘空间。")
                
        except Exception as e:
            QMessageBox.critical(self, "错误", f"数据清理过程中发生错误: {str(e)}")

if __name__ == '__main__':
    from PyQt6.QtWidgets import QApplication
    import sys
    
    app = QApplication(sys.argv)
    widget = DataManagementWidget()
    widget.show()
    sys.exit(app.exec())