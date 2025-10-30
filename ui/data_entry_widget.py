#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据录入模块
"""

import sys
import os
from datetime import datetime
from typing import List, Dict
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, 
                             QLabel, QLineEdit, QTextEdit, QPushButton, 
                             QComboBox, QDateEdit, QMessageBox, QGroupBox,
                             QGridLayout, QSpacerItem, QSizePolicy, QDateTimeEdit, QCheckBox,
                             QToolTip, QApplication)
from PyQt6.QtCore import Qt, QDate, QDateTime, pyqtSignal
from PyQt6.QtGui import QFont, QRegularExpressionValidator, QIntValidator
from PyQt6.QtCore import QRegularExpression

from data_handler import JsonHandler

class DataEntryWidget(QWidget):
    """数据录入界面类"""
    
    def __init__(self):
        """初始化数据录入界面"""
        super().__init__()
        self.json_handler = JsonHandler()
        # 保存初始状态用于取消功能
        self.initial_state = {}
        self.init_ui()
        self.load_basic_data()
        self.save_initial_state()
    
    def init_ui(self):
        """初始化UI界面"""
        # 主布局
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # 标题
        title_label = QLabel("装维人员工作量统计 - 数据录入")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: bold;
                color: #2c3e50;
                margin-bottom: 20px;
            }
        """)
        main_layout.addWidget(title_label)
        
        # 创建滚动区域
        from PyQt6.QtWidgets import QScrollArea
        
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
            }
            QScrollBar:vertical {
                background: #ecf0f1;
                width: 15px;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical {
                background: #bdc3c7;
                border-radius: 4px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: #95a5a6;
            }
        """)
        
        # 创建内容部件
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setSpacing(15)
        content_layout.setContentsMargins(0, 0, 0, 0)
        
        # 创建表单组
        form_group = QGroupBox("录入信息")
        form_group.setStyleSheet("""
            QGroupBox {
                font-size: 20px;
                font-weight: bold;
                border: 2px solid #3498db;
                border-radius: 8px;
                margin-top: 1ex;
                padding-top: 20px;
                padding-left: 10px;
                padding-right: 10px;
                padding-bottom: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top center;
                padding: 0 10px;
                color: #3498db;
                font-size: 20px;
            }
        """)
        
        form_layout = QFormLayout(form_group)
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        form_layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)
        form_layout.setRowWrapPolicy(QFormLayout.RowWrapPolicy.WrapAllRows)
        
        # 1. 报修日期和联系电话 (放在同一行)
        date_phone_layout = QHBoxLayout()
        
        # 下派时间（原报修日期）
        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setDisplayFormat("yyyy-MM-dd")
        self.date_edit.setEnabled(True)  # 启用手动输入
        self.date_edit.setStyleSheet("""
            QDateEdit {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
            }
            QDateEdit::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 25px;
                border-left-width: 1px;
                border-left-color: #bdc3c7;
                border-left-style: solid;
            }
        """)
        date_phone_layout.addWidget(self.date_edit)
        
        # 联系电话
        self.phone_edit = QLineEdit()
        self.phone_edit.setPlaceholderText("请输入联系电话")
        # 设置只能输入数字和"-"
        validator = QRegularExpressionValidator(QRegularExpression(r"[\d\-]*"), self)
        self.phone_edit.setValidator(validator)
        self.phone_edit.textChanged.connect(self.on_phone_changed)
        self.phone_edit.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
            }
            QLineEdit[error="true"] {
                border: 2px solid red;
            }
        """)
        self.phone_edit.setProperty("error", False)
        date_phone_layout.addWidget(self.phone_edit)
        
        form_layout.addRow("下派时间:", date_phone_layout)
        
        # 2. 报修地址
        self.address_edit = QLineEdit()
        self.address_edit.setPlaceholderText("请输入详细报修地址")
        self.address_edit.setMaxLength(200)
        self.address_edit.textChanged.connect(self.on_address_changed)
        self.address_edit.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
            }
        """)
        form_layout.addRow("报修地址:", self.address_edit)
        
        # 3. 报修事项 (QComboBox + QLineEdit组合)
        repair_item_layout = QHBoxLayout()
        self.repair_item_combo = QComboBox()
        self.repair_item_combo.setEditable(False)
        self.repair_item_combo.setMinimumWidth(150)
        self.repair_item_combo.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
            }
            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 25px;
                border-left-width: 1px;
                border-left-color: #bdc3c7;
                border-left-style: solid;
            }
        """)
        self.repair_item_combo.currentTextChanged.connect(self.on_repair_item_selected)
        repair_item_layout.addWidget(self.repair_item_combo)
        
        self.repair_item_edit = QLineEdit()
        self.repair_item_edit.setPlaceholderText("自定义报修事项")
        self.repair_item_edit.setMaxLength(100)
        self.repair_item_edit.textChanged.connect(self.on_repair_item_edited)
        self.repair_item_edit.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
            }
        """)
        repair_item_layout.addWidget(self.repair_item_edit)
        form_layout.addRow("报修事项:", repair_item_layout)
        
        # 4. 下派人员和维修人员 (标题分开显示在各自输入框上方)
        # 下派人员
        self.dispatcher_combo = QComboBox()
        self.dispatcher_combo.setEditable(False)
        self.dispatcher_combo.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
                min-width: 200px;
            }
            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 25px;
                border-left-width: 1px;
                border-left-color: #bdc3c7;
                border-left-style: solid;
            }
            QComboBox[error="true"] {
                border: 2px solid red;
            }
        """)
        self.dispatcher_combo.setProperty("error", False)
        form_layout.addRow("下派人员:", self.dispatcher_combo)
        
        # 维修人员
        self.maintainer_combo = QComboBox()
        self.maintainer_combo.setEditable(False)
        self.maintainer_combo.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
                min-width: 200px;
            }
            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 25px;
                border-left-width: 1px;
                border-left-color: #bdc3c7;
                border-left-style: solid;
            }
            QComboBox[error="true"] {
                border: 2px solid red;
            }
        """)
        self.maintainer_combo.setProperty("error", False)
        form_layout.addRow("维修人员:", self.maintainer_combo)
        
        # 5. 竣工时间
        # 竣工时间
        self.completion_time_edit = QDateTimeEdit()
        self.completion_time_edit.setCalendarPopup(True)
        self.completion_time_edit.setDisplayFormat("yyyy-MM-dd HH:mm")
        self.completion_time_edit.setStyleSheet("""
            QDateTimeEdit {
                padding: 8px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 14px;
            }
            QDateTimeEdit::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 25px;
                border-left-width: 1px;
                border-left-color: #bdc3c7;
                border-left-style: solid;
            }
        """)
        # 竣工时间布局（包含现在按钮）
        completion_time_layout = QHBoxLayout()
        completion_time_layout.addWidget(self.completion_time_edit)
        
        # "现在"按钮（用于竣工时间）
        self.completion_now_button = QPushButton("现在")
        self.completion_now_button.setFixedWidth(60)
        self.completion_now_button.clicked.connect(self.set_completion_current_time)
        self.completion_now_button.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                font-size: 14px;
                border: none;
                border-radius: 4px;
                padding: 5px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #21618c;
            }
        """)
        completion_time_layout.addWidget(self.completion_now_button)
        form_layout.addRow("竣工时间:", completion_time_layout)
        
        # 6. 修复情况 (QComboBox + QLineEdit组合)
        repair_status_layout = QHBoxLayout()
        self.repair_status_combo = QComboBox()
        self.repair_status_combo.setEditable(False)
        self.repair_status_combo.setMinimumWidth(150)
        self.repair_status_combo.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
            }
            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 25px;
                border-left-width: 1px;
                border-left-color: #bdc3c7;
                border-left-style: solid;
            }
        """)
        self.repair_status_combo.currentTextChanged.connect(self.on_repair_status_selected)
        repair_status_layout.addWidget(self.repair_status_combo)
        
        self.repair_status_edit = QLineEdit()
        self.repair_status_edit.setPlaceholderText("自定义修复情况")
        self.repair_status_edit.setMaxLength(100)
        self.repair_status_edit.textChanged.connect(self.on_repair_status_edited)
        self.repair_status_edit.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
            }
        """)
        repair_status_layout.addWidget(self.repair_status_edit)
        form_layout.addRow("修复情况:", repair_status_layout)
        
        # 二、工作类型选择设计
        work_types_group = QGroupBox("工作类型选择")
        work_types_group.setObjectName("工作类型选择")
        work_types_group.setStyleSheet("""
            QGroupBox {
                font-size: 18px;
                font-weight: bold;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                margin-top: 1ex;
                padding-top: 15px;
                padding-left: 10px;
                padding-right: 10px;
                padding-bottom: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top center;
                padding: 0 5px;
                color: #2c3e50;
                font-size: 18px;
            }
        """)
        
        # 初始化工作类型布局和复选框列表
        self.work_types_layout = QGridLayout(work_types_group)
        self.work_type_checkboxes = []
        form_layout.addRow(work_types_group)
        
        # 三、业务信息（根据工作类型动态显示）
        self.business_info_group = QGroupBox("业务信息")
        self.business_info_group.setStyleSheet("""
            QGroupBox {
                font-size: 18px;
                font-weight: bold;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                margin-top: 1ex;
                padding-top: 15px;
                padding-left: 10px;
                padding-right: 10px;
                padding-bottom: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top center;
                padding: 0 5px;
                color: #2c3e50;
                font-size: 18px;
            }
        """)
        business_info_layout = QFormLayout(self.business_info_group)
        business_info_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        business_info_layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)
        
        # 客户名称
        self.customer_name_edit = QLineEdit()
        self.customer_name_edit.setPlaceholderText("请输入客户名称")
        self.customer_name_edit.setMaxLength(100)
        self.customer_name_edit.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
            }
            QLineEdit[required="true"] {
                border: 2px solid #e74c3c;
            }
        """)
        self.customer_name_edit.setProperty("required", False)
        business_info_layout.addRow("客户名称:", self.customer_name_edit)
        
        # 业务号
        self.business_number_edit = QLineEdit()
        self.business_number_edit.setPlaceholderText("请输入业务号")
        self.business_number_edit.setMaxLength(50)
        self.business_number_edit.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
            }
            QLineEdit[required="true"] {
                border: 2px solid #e74c3c;
            }
        """)
        self.business_number_edit.setProperty("required", False)
        business_info_layout.addRow("业务号:", self.business_number_edit)
        
        # 订单号
        self.order_number_edit = QLineEdit()
        self.order_number_edit.setPlaceholderText("请输入订单号")
        self.order_number_edit.setMaxLength(50)
        self.order_number_edit.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                font-size: 16px;
            }
            QLineEdit[required="true"] {
                border: 2px solid #e74c3c;
            }
        """)
        self.order_number_edit.setProperty("required", False)
        business_info_layout.addRow("订单号:", self.order_number_edit)
        
        # 初始隐藏业务信息组
        self.business_info_group.hide()
        form_layout.addRow(self.business_info_group)
        
        # 操作按钮布局
        button_layout = QHBoxLayout()
        button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        content_layout.addWidget(form_group)
        content_layout.addLayout(button_layout)
        
        # 工作类型未选择提示
        self.work_type_warning = QLabel("请选择至少一个工作类型")
        self.work_type_warning.setStyleSheet("""
            QLabel {
                color: red;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        self.work_type_warning.hide()
        content_layout.addWidget(self.work_type_warning, alignment=Qt.AlignmentFlag.AlignCenter)
        
        # 添加弹簧
        content_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        
        # 将内容部件设置到滚动区域
        scroll_area.setWidget(content_widget)
        
        # 将滚动区域添加到主布局
        main_layout.addWidget(scroll_area)
        
        # 保存按钮
        self.save_button = QPushButton("保存(Ctrl+S)")
        self.save_button.setFixedSize(120, 40)
        self.save_button.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                font-size: 16px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #2ecc71;
            }
            QPushButton:pressed {
                background-color: #229954;
            }
            QPushButton:disabled {
                background-color: #95a5a6;
            }
        """)
        self.save_button.clicked.connect(self.save_record)
        self.save_button.setShortcut("Ctrl+S")
        button_layout.addWidget(self.save_button)
        
        # 重置按钮
        self.reset_button = QPushButton("重置(Ctrl+R)")
        self.reset_button.setFixedSize(120, 40)
        self.reset_button.setStyleSheet("""
            QPushButton {
                background-color: #e67e22;
                color: white;
                font-size: 16px;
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
        self.reset_button.clicked.connect(self.reset_form)
        self.reset_button.setShortcut("Ctrl+R")
        button_layout.addWidget(self.reset_button)
        
        # 取消按钮
        self.cancel_button = QPushButton("取消")
        self.cancel_button.setFixedSize(120, 40)
        self.cancel_button.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                font-size: 16px;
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
        self.cancel_button.clicked.connect(self.cancel_form)
        button_layout.addWidget(self.cancel_button)
        
        button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
    
    def load_basic_data(self):
        """加载基础数据"""
        try:
            print("开始加载基础数据...")
            
            # 加载报修事项信息
            print("加载报修事项信息...")
            repair_items_data = self.json_handler.get_repair_items()
            print(f"报修事项数据: {repair_items_data}")
            self.repair_item_combo.clear()
            self.repair_item_combo.addItem("")  # 添加空选项
            for item in repair_items_data:
                self.repair_item_combo.addItem(item["name"], item)
            
            # 加载修复情况信息
            print("加载修复情况信息...")
            repair_status_data = self.json_handler.get_repair_status()
            print(f"修复情况数据: {repair_status_data}")
            self.repair_status_combo.clear()
            self.repair_status_combo.addItem("")  # 添加空选项
            for status in repair_status_data:
                self.repair_status_combo.addItem(status["name"], status)
            
            # 加载人员信息和岗位信息
            print("加载人员信息...")
            personnel_data = self.json_handler.get_personnel()
            print(f"人员数据: {personnel_data}")
            posts_data = self.json_handler.load_post_info()
            print(f"岗位数据: {posts_data}")
            
            # 查找测量台岗位(下派人员)和装维岗位(维修人员)的ID
            dispatcher_post_id = None
            maintainer_post_id = None
            for post in posts_data:
                if post.get("name") == "测量台":
                    dispatcher_post_id = post.get("id")
                elif post.get("name") == "装维":
                    maintainer_post_id = post.get("id")
            
            print(f"下派人员岗位ID: {dispatcher_post_id}")
            print(f"维修人员岗位ID: {maintainer_post_id}")
            
            # 根据岗位ID过滤人员
            dispatcher_items = [p for p in personnel_data if p.get("post_id") == dispatcher_post_id] if dispatcher_post_id else []
            maintainer_items = [p for p in personnel_data if p.get("post_id") == maintainer_post_id] if maintainer_post_id else []
            
            print(f"下派人员: {dispatcher_items}")
            print(f"维修人员: {maintainer_items}")
            
            # 填充下派人员下拉框
            self.dispatcher_combo.clear()
            self.dispatcher_combo.addItem("")  # 添加空选项
            for person in dispatcher_items:
                self.dispatcher_combo.addItem(person["name"], person)
            
            # 填充维修人员下拉框
            self.maintainer_combo.clear()
            self.maintainer_combo.addItem("")  # 添加空选项
            for person in maintainer_items:
                self.maintainer_combo.addItem(person["name"], person)
            
            # 加载工作类型信息
            print("加载工作类型信息...")
            work_types_data = self.json_handler.get_work_types()
            print(f"工作类型数据: {work_types_data}")
            
            # 清除之前的工作类型复选框
            for checkbox in self.work_type_checkboxes:
                checkbox.deleteLater()
            self.work_type_checkboxes.clear()
            
            # 清除布局中的所有控件
            while self.work_types_layout.count():
                child = self.work_types_layout.takeAt(0)
                if child.widget():
                    child.widget().deleteLater()
            
            # 按4列网格排列创建复选框
            print(f"创建{len(work_types_data)}个工作类型复选框...")
            for i, work_type in enumerate(work_types_data):
                row = i // 4
                col = i % 4
                checkbox = QCheckBox(work_type["name"])
                checkbox.setProperty("data", work_type)
                checkbox.stateChanged.connect(self.on_work_type_changed)
                # 增大复选框字体
                checkbox.setStyleSheet("""
                    QCheckBox {
                        font-size: 16px;
                        padding: 5px;
                    }
                """)
                self.work_types_layout.addWidget(checkbox, row, col)
                self.work_type_checkboxes.append(checkbox)
                print(f"创建复选框: {work_type['name']}")
            
            # 确保布局更新
            self.work_types_layout.update()
            print("基础数据加载完成")
                
        except Exception as e:
            print(f"加载基础数据失败: {str(e)}")
            import traceback
            traceback.print_exc()
            QMessageBox.critical(self, "错误", f"加载基础数据失败: {str(e)}")
    
    def on_address_changed(self, text):
        """地址输入变化时的处理"""
        if len(text) > 200:
            QMessageBox.warning(self, "警告", "地址长度不能超过 200 字符")
            # 截断文本到200字符
            self.address_edit.setText(text[:200])
    
    def on_phone_changed(self, text):
        """电话输入变化时的处理"""
        # 验证电话号码格式
        if not text:
            self.phone_edit.setProperty("error", False)
            self.phone_edit.setStyle(self.phone_edit.style())  # 刷新样式
            return
            
        # 验证手机号（11位纯数字）
        if text.isdigit() and len(text) == 11:
            self.phone_edit.setProperty("error", False)
            self.phone_edit.setStyle(self.phone_edit.style())  # 刷新样式
            return
            
        # 验证固定电话号码（不加区号，7-8位纯数字）
        if text.isdigit() and 7 <= len(text) <= 8:
            self.phone_edit.setProperty("error", False)
            self.phone_edit.setStyle(self.phone_edit.style())  # 刷新样式
            return
        
        # 格式不正确
        self.phone_edit.setProperty("error", True)
        self.phone_edit.setStyle(self.phone_edit.style())  # 刷新样式
        QToolTip.showText(self.phone_edit.mapToGlobal(self.phone_edit.rect().topRight()), 
                         "请输入正确的手机号（11位）或固定电话号码（7-8位）")
    
    def on_repair_item_selected(self, text):
        """报修事项选择变化时的处理"""
        if text:
            self.repair_item_edit.clear()
    
    def on_repair_item_edited(self, text):
        """报修事项编辑变化时的处理"""
        if text:
            self.repair_item_combo.setCurrentIndex(0)
    
    def on_repair_status_selected(self, text):
        """修复情况选择变化时的处理"""
        if text:
            self.repair_status_edit.clear()
    
    def on_repair_status_edited(self, text):
        """修复情况编辑变化时的处理"""
        if text:
            self.repair_status_combo.setCurrentIndex(0)
    
    def set_current_time(self):
        """设置当前时间"""
        self.date_edit.setDate(QDate.currentDate())
    
    def set_completion_current_time(self):
        """设置当前时间到竣工时间"""
        self.completion_time_edit.setDateTime(QDateTime.currentDateTime())
    
    def on_work_type_changed(self):
        """工作类型选择变化时的处理"""
        selected_count = sum(1 for cb in self.work_type_checkboxes if cb.isChecked())
        if selected_count > 0:
            self.work_type_warning.hide()
            self.save_button.setEnabled(True)
        else:
            self.work_type_warning.show()
            self.save_button.setEnabled(False)
        
        print(f"工作类型变化，选中数量: {selected_count}")
        
        # 检查选中的工作类型，确定是否需要显示业务信息字段
        selected_work_types = [cb for cb in self.work_type_checkboxes if cb.isChecked()]
        print(f"选中的工作类型: {[cb.text() for cb in selected_work_types]}")
        
        required_types = ["装移宽带", "装移固话", "装移IPTV", "智能组网"]
        has_required_type = any(cb.text() in required_types for cb in selected_work_types)
        print(f"是否有需要业务信息的类型: {has_required_type}")
        print(f"需要业务信息的类型: {required_types}")
        
        if has_required_type:
            # 显示业务信息组并设置字段为必填
            print("显示业务信息组")
            print(f"业务信息组当前可见性: {self.business_info_group.isVisible()}")
            print(f"业务信息组父级: {self.business_info_group.parent()}")
            print(f"业务信息组在布局中的位置: {self.business_info_group.pos()}")
            self.business_info_group.show()
            print(f"显示后业务信息组可见性: {self.business_info_group.isVisible()}")
            self.customer_name_edit.setProperty("required", True)
            self.business_number_edit.setProperty("required", True)
            self.order_number_edit.setProperty("required", True)
            # 刷新样式以显示必填状态
            self.customer_name_edit.setStyle(self.customer_name_edit.style())
            self.business_number_edit.setStyle(self.business_number_edit.style())
            self.order_number_edit.setStyle(self.order_number_edit.style())
        else:
            # 隐藏业务信息组并清除必填状态
            print("隐藏业务信息组")
            self.business_info_group.hide()
            self.customer_name_edit.setProperty("required", False)
            self.business_number_edit.setProperty("required", False)
            self.order_number_edit.setProperty("required", False)
            # 刷新样式以清除必填状态
            self.customer_name_edit.setStyle(self.customer_name_edit.style())
            self.business_number_edit.setStyle(self.business_number_edit.style())
            self.order_number_edit.setStyle(self.order_number_edit.style())
    
    def save_initial_state(self):
        """保存初始状态用于取消功能"""
        self.initial_state = {
            "address": self.address_edit.text(),
            "phone": self.phone_edit.text(),
            "repair_item_combo": self.repair_item_combo.currentIndex(),
            "repair_item_edit": self.repair_item_edit.text(),
            "dispatcher": self.dispatcher_combo.currentIndex(),
            "maintainer": self.maintainer_combo.currentIndex(),
            "dispatch_time": self.date_edit.date(),
            "completion_time": self.completion_time_edit.dateTime(),
            "repair_status_combo": self.repair_status_combo.currentIndex(),
            "repair_status_edit": self.repair_status_edit.text(),
            "work_types": [cb.isChecked() for cb in self.work_type_checkboxes],
            "customer_name": self.customer_name_edit.text(),
            "business_number": self.business_number_edit.text(),
            "order_number": self.order_number_edit.text(),
            "work_types_names": [cb.property("data")["name"] for cb in self.work_type_checkboxes if cb.isChecked()] if any(cb.isChecked() for cb in self.work_type_checkboxes) else []
        }
    
    def has_unsaved_changes(self):
        """检查是否有未保存的更改"""
        if self.address_edit.text() != self.initial_state.get("address", ""):
            return True
        if self.phone_edit.text() != self.initial_state.get("phone", ""):
            return True
        if self.repair_item_combo.currentIndex() != self.initial_state.get("repair_item_combo", 0):
            return True
        if self.repair_item_edit.text() != self.initial_state.get("repair_item_edit", ""):
            return True
        if self.dispatcher_combo.currentIndex() != self.initial_state.get("dispatcher", 0):
            return True
        if self.maintainer_combo.currentIndex() != self.initial_state.get("maintainer", 0):
            return True
        if self.date_edit.date() != self.initial_state.get("dispatch_time", QDate()):
            return True
        if self.completion_time_edit.dateTime() != self.initial_state.get("completion_time", QDateTime()):
            return True
        if self.repair_status_combo.currentIndex() != self.initial_state.get("repair_status_combo", 0):
            return True
        if self.repair_status_edit.text() != self.initial_state.get("repair_status_edit", ""):
            return True
        current_work_types = [cb.isChecked() for cb in self.work_type_checkboxes]
        if current_work_types != self.initial_state.get("work_types", []):
            return True
        if self.customer_name_edit.text() != self.initial_state.get("customer_name", ""):
            return True
        if self.business_number_edit.text() != self.initial_state.get("business_number", ""):
            return True
        if self.order_number_edit.text() != self.initial_state.get("order_number", ""):
            return True
        return False
    
    def validate_form(self):
        """验证表单"""
        errors = []
        
        # 验证报修地址
        address = self.address_edit.text().strip()
        if not address:
            errors.append("请输入报修地址")
        elif len(address) > 200:
            errors.append("地址长度不能超过 200 字符")
        
        # 验证联系电话
        phone = self.phone_edit.text().strip()
        if not phone:
            errors.append("请输入联系电话")
        else:
            # 验证手机号（11位纯数字）
            is_mobile = phone.isdigit() and len(phone) == 11
            # 验证固定电话号码（不加区号，7-8位纯数字）
            is_landline = phone.isdigit() and 7 <= len(phone) <= 8
            
            if not (is_mobile or is_landline):
                errors.append("请输入正确的手机号（11位）或固定电话号码（7-8位）")
        
        # 先检查选择的工作类型
        selected_work_types = [cb for cb in self.work_type_checkboxes if cb.isChecked()]
        work_types_names = [cb.text() for cb in selected_work_types]
        # 检查是否包含障碍维修类型
        has_repair_type = "障碍维修" in work_types_names
        
        # 验证报修事项 - 只有当选择障碍维修时才必填
        repair_item = self.repair_item_combo.currentText().strip()
        repair_item_custom = self.repair_item_edit.text().strip()
        if has_repair_type and not repair_item and not repair_item_custom:
            errors.append("请选择或输入报修事项")
        elif repair_item_custom and len(repair_item_custom) > 100:
            errors.append("报修事项长度不能超过 100 字符")
        
        # 验证下派人员
        dispatcher = self.dispatcher_combo.currentText().strip()
        if not dispatcher:
            errors.append("请选择下派人员")
            self.dispatcher_combo.setProperty("error", True)
            self.dispatcher_combo.setStyle(self.dispatcher_combo.style())  # 刷新样式
        else:
            self.dispatcher_combo.setProperty("error", False)
            self.dispatcher_combo.setStyle(self.dispatcher_combo.style())  # 刷新样式
        
        # 验证维修人员
        maintainer = self.maintainer_combo.currentText().strip()
        if not maintainer:
            errors.append("请选择维修人员")
            self.maintainer_combo.setProperty("error", True)
            self.maintainer_combo.setStyle(self.maintainer_combo.style())  # 刷新样式
        else:
            self.maintainer_combo.setProperty("error", False)
            self.maintainer_combo.setStyle(self.maintainer_combo.style())  # 刷新样式
        
        # 验证下派时间
        dispatch_time = self.date_edit.date()
        if dispatch_time.isNull() or dispatch_time == QDate():
            errors.append("请选择下派时间")
        
        # 验证竣工时间
        completion_time = self.completion_time_edit.dateTime()
        if completion_time.isNull() or completion_time == QDateTime():
            errors.append("请选择竣工时间")
        
        # 验证修复情况 - 只有当选择障碍维修时才必填
        repair_status = self.repair_status_combo.currentText().strip()
        repair_status_custom = self.repair_status_edit.text().strip()
        if has_repair_type and not repair_status and not repair_status_custom:
            errors.append("请选择或输入修复情况")
        elif repair_status_custom and len(repair_status_custom) > 100:
            errors.append("修复情况长度不能超过 100 字符")
        
        # 验证工作类型
        selected_work_types = [cb for cb in self.work_type_checkboxes if cb.isChecked()]
        if not selected_work_types:
            errors.append("请选择至少一个工作类型")
            self.work_type_warning.show()
            self.save_button.setEnabled(False)
        else:
            self.work_type_warning.hide()
            self.save_button.setEnabled(True)
        
        # 验证业务信息字段（如果需要显示）
        if self.business_info_group.isVisible():
            customer_name = self.customer_name_edit.text().strip()
            business_number = self.business_number_edit.text().strip()
            order_number = self.order_number_edit.text().strip()
            
            if not customer_name:
                errors.append("请输入客户名称")
            elif len(customer_name) > 100:
                errors.append("客户名称长度不能超过 100 字符")
            
            if not business_number:
                errors.append("请输入业务号")
            elif len(business_number) > 50:
                errors.append("业务号长度不能超过 50 字符")
            
            if not order_number:
                errors.append("请输入订单号")
            elif len(order_number) > 50:
                errors.append("订单号长度不能超过 50 字符")
        
        return errors
    
    def save_record(self):
        """保存记录"""
        try:
            # 验证表单
            errors = self.validate_form()
            if errors:
                QMessageBox.warning(self, "验证失败", "\n".join(errors))
                return
            
            # 获取表单数据
            date = self.date_edit.date().toString("yyyy-MM-dd")
            address = self.address_edit.text().strip()
            phone = self.phone_edit.text().strip()
            
            # 报修事项
            repair_item_data = self.repair_item_combo.currentData()
            repair_item_custom = self.repair_item_edit.text().strip()
            repair_item_name = repair_item_custom if repair_item_custom else (repair_item_data["name"] if repair_item_data else "")
            repair_item_id = repair_item_data["id"] if repair_item_data else None
            
            # 下派人员
            dispatcher_data = self.dispatcher_combo.currentData()
            
            # 维修人员
            maintainer_data = self.maintainer_combo.currentData()
            
            # 下派时间
            dispatch_time = self.date_edit.date().toString("yyyy-MM-dd HH:mm")
            
            # 竣工时间
            completion_time = self.completion_time_edit.dateTime().toString("yyyy-MM-dd HH:mm")
            
            # 修复情况
            repair_status_data = self.repair_status_combo.currentData()
            repair_status_custom = self.repair_status_edit.text().strip()
            repair_status_name = repair_status_custom if repair_status_custom else (repair_status_data["name"] if repair_status_data else "")
            repair_status_id = repair_status_data["id"] if repair_status_data else None
            
            # 工作类型
            selected_work_types = [cb for cb in self.work_type_checkboxes if cb.isChecked()]
            work_types_data = [cb.property("data") for cb in selected_work_types]
            
            # 获取业务信息字段的值
            customer_name = self.customer_name_edit.text().strip() if self.business_info_group.isVisible() else ""
            business_number = self.business_number_edit.text().strip() if self.business_info_group.isVisible() else ""
            order_number = self.order_number_edit.text().strip() if self.business_info_group.isVisible() else ""
            
            # 为每个选中的工作类型创建单独的记录
            saved_count = 0
            for work_type_data in work_types_data:
                # 构造记录数据，每个记录只包含一个工作类型
                record = {
                    "date": date,
                    "address": address,
                    "phone": phone,
                    "repair_item_id": repair_item_id,
                    "repair_item_name": repair_item_name,
                    "dispatcher_id": dispatcher_data["id"] if dispatcher_data else None,
                    "dispatcher_name": dispatcher_data["name"] if dispatcher_data else "",
                    "maintainer_id": maintainer_data["id"] if maintainer_data else None,
                    "maintainer_name": maintainer_data["name"] if maintainer_data else "",
                    "dispatch_time": dispatch_time,
                    "completion_time": completion_time,
                    "repair_status_id": repair_status_id,
                    "repair_status_name": repair_status_name,
                    "work_types_ids": [work_type_data["id"]],  # 只包含当前工作类型的ID
                    "work_types_names": [work_type_data["name"]],  # 只包含当前工作类型的名称
                    "customer_name": customer_name,
                    "business_number": business_number,
                    "order_number": order_number
                }
                
                # 保存到JSON文件
                if self.json_handler.save_work_record(record):
                    saved_count += 1
                else:
                    QMessageBox.critical(self, "错误", f"保存{work_type_data['name']}记录失败！")
            
            # 所有记录保存成功
            if saved_count == len(work_types_data):
                # 显示成功消息
                QMessageBox.information(self, "成功", f"成功保存了{saved_count}条工作记录！")
                
                # 重置表单
                self.reset_form()
                self.save_initial_state()
            else:
                QMessageBox.warning(self, "部分成功", f"仅成功保存了{saved_count}条记录，共{len(work_types_data)}条记录需要保存。")
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"保存记录失败: {str(e)}")
    
    def reset_form(self):
        """重置表单"""
        self.address_edit.clear()
        self.phone_edit.clear()
        self.repair_item_combo.setCurrentIndex(0)
        self.repair_item_edit.clear()
        self.dispatcher_combo.setCurrentIndex(0)
        self.maintainer_combo.setCurrentIndex(0)
        self.date_edit.setDate(QDate())
        self.completion_time_edit.setDateTime(QDateTime())
        self.repair_status_combo.setCurrentIndex(0)
        self.repair_status_edit.clear()
        
        # 重置工作类型选择
        for checkbox in self.work_type_checkboxes:
            checkbox.setChecked(False)
        
        # 重置业务信息字段
        self.customer_name_edit.clear()
        self.business_number_edit.clear()
        self.order_number_edit.clear()
        # 隐藏业务信息组
        self.business_info_group.hide()
        # 清除必填状态
        self.customer_name_edit.setProperty("required", False)
        self.business_number_edit.setProperty("required", False)
        self.order_number_edit.setProperty("required", False)
        # 刷新样式
        self.customer_name_edit.setStyle(self.customer_name_edit.style())
        self.business_number_edit.setStyle(self.business_number_edit.style())
        self.order_number_edit.setStyle(self.order_number_edit.style())
        
        # 重置错误状态
        self.phone_edit.setProperty("error", False)
        self.phone_edit.setStyle(self.phone_edit.style())
        self.dispatcher_combo.setProperty("error", False)
        self.dispatcher_combo.setStyle(self.dispatcher_combo.style())
        self.maintainer_combo.setProperty("error", False)
        self.maintainer_combo.setStyle(self.maintainer_combo.style())
        self.work_type_warning.hide()
        self.save_button.setEnabled(True)
    
    def restore_initial_state(self):
        """恢复初始状态"""
        # 恢复基本字段
        self.address_edit.setText(self.initial_state.get("address", ""))
        self.phone_edit.setText(self.initial_state.get("phone", ""))
        
        # 恢复报修事项
        repair_item_name = self.initial_state.get("repair_item_name", "")
        repair_item_index = self.repair_item_combo.findText(repair_item_name)
        if repair_item_index >= 0:
            self.repair_item_combo.setCurrentIndex(repair_item_index)
        self.repair_item_edit.setText(self.initial_state.get("repair_item_name", ""))
        
        # 恢复派发人和维修人员
        dispatcher_name = self.initial_state.get("dispatcher_name", "")
        dispatcher_index = self.dispatcher_combo.findText(dispatcher_name)
        if dispatcher_index >= 0:
            self.dispatcher_combo.setCurrentIndex(dispatcher_index)
            
        maintainer_name = self.initial_state.get("maintainer_name", "")
        maintainer_index = self.maintainer_combo.findText(maintainer_name)
        if maintainer_index >= 0:
            self.maintainer_combo.setCurrentIndex(maintainer_index)
        
        # 恢复日期和时间
        dispatch_time = self.initial_state.get("dispatch_time")
        if dispatch_time:
            # 解析时间字符串
            try:
                dt = QDateTime.fromString(dispatch_time, "yyyy-MM-dd HH:mm:ss")
                if dt.isValid():
                    self.date_edit.setDate(dt.date())
                    self.completion_time_edit.setDateTime(dt)
            except:
                self.date_edit.setDate(QDate())
                self.completion_time_edit.setDateTime(QDateTime())
        else:
            self.date_edit.setDate(QDate())
            self.completion_time_edit.setDateTime(QDateTime())
        
        # 恢复修复情况
        repair_status_name = self.initial_state.get("repair_status_name", "")
        repair_status_index = self.repair_status_combo.findText(repair_status_name)
        if repair_status_index >= 0:
            self.repair_status_combo.setCurrentIndex(repair_status_index)
        self.repair_status_edit.setText(self.initial_state.get("repair_status_name", ""))
        
        # 恢复工作类型选择
        work_types_ids = self.initial_state.get("work_types_ids", [])
        for checkbox in self.work_type_checkboxes:
            work_type_data = checkbox.property("data")
            if work_type_data and work_type_data["id"] in work_types_ids:
                checkbox.setChecked(True)
            else:
                checkbox.setChecked(False)
        
        # 恢复业务信息字段
        self.customer_name_edit.setText(self.initial_state.get("customer_name", ""))
        self.business_number_edit.setText(self.initial_state.get("business_number", ""))
        self.order_number_edit.setText(self.initial_state.get("order_number", ""))
        
        # 根据初始状态的工作类型决定是否显示业务信息组
        work_types_names = self.initial_state.get("work_types_names", [])
        required_work_types = ["装移宽带", "装移固话", "装移IPTV", "智能组网"]
        has_required_type = any(wt_name in required_work_types for wt_name in work_types_names)
        
        if has_required_type:
            self.business_info_group.show()
            # 设置必填状态
            self.customer_name_edit.setProperty("required", True)
            self.business_number_edit.setProperty("required", True)
            self.order_number_edit.setProperty("required", True)
            # 刷新样式
            self.customer_name_edit.setStyle(self.customer_name_edit.style())
            self.business_number_edit.setStyle(self.business_number_edit.style())
            self.order_number_edit.setStyle(self.order_number_edit.style())
        else:
            self.business_info_group.hide()
            # 清除必填状态
            self.customer_name_edit.setProperty("required", False)
            self.business_number_edit.setProperty("required", False)
            self.order_number_edit.setProperty("required", False)
            # 刷新样式
            self.customer_name_edit.setStyle(self.customer_name_edit.style())
            self.business_number_edit.setStyle(self.business_number_edit.style())
            self.order_number_edit.setStyle(self.order_number_edit.style())
    
    def cancel_form(self):
        """取消表单"""
        # 检查是否有未保存的更改
        if self.has_unsaved_changes():
            reply = QMessageBox.question(self, 
                "确认取消", 
                "您有未保存的更改，确定要取消吗？", 
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                # 恢复初始状态
                self.restore_initial_state()
                self.load_basic_data()
                # 清除必填状态
                self.customer_name_edit.setProperty("required", False)
                self.business_number_edit.setProperty("required", False)
                self.order_number_edit.setProperty("required", False)
                # 刷新样式
                self.customer_name_edit.setStyle(self.customer_name_edit.style())
                self.business_number_edit.setStyle(self.business_number_edit.style())
                self.order_number_edit.setStyle(self.order_number_edit.style())
            else:
                return
        else:
            # 恢复初始状态
            self.restore_initial_state()
            self.load_basic_data()
            # 清除必填状态
            self.customer_name_edit.setProperty("required", False)
            self.business_number_edit.setProperty("required", False)
            self.order_number_edit.setProperty("required", False)
            # 刷新样式
            self.customer_name_edit.setStyle(self.customer_name_edit.style())
            self.business_number_edit.setStyle(self.business_number_edit.style())
            self.order_number_edit.setStyle(self.order_number_edit.style())
        
        # 隐藏业务信息组
        self.business_info_group.hide()
        # 清除必填状态
        self.customer_name_edit.setProperty("required", False)
        self.business_number_edit.setProperty("required", False)
        self.order_number_edit.setProperty("required", False)
        # 刷新样式
        self.customer_name_edit.setStyle(self.customer_name_edit.style())
        self.business_number_edit.setStyle(self.business_number_edit.style())
        self.order_number_edit.setStyle(self.order_number_edit.style())
        
        # 重置错误状态
        self.phone_edit.setProperty("error", False)
        self.phone_edit.setStyle(self.phone_edit.style())
        self.dispatcher_combo.setProperty("error", False)
        self.dispatcher_combo.setStyle(self.dispatcher_combo.style())
        self.maintainer_combo.setProperty("error", False)
        self.maintainer_combo.setStyle(self.maintainer_combo.style())
        self.work_type_warning.hide()
        self.save_button.setEnabled(True)
        
        # 关闭当前窗口（在实际应用中，这里应该是返回上一级界面）
        self.close()

if __name__ == '__main__':
    from PyQt6.QtWidgets import QApplication
    import sys
    
    app = QApplication(sys.argv)
    widget = DataEntryWidget()
    widget.show()
    sys.exit(app.exec())