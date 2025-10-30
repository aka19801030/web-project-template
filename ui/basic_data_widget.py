#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基础数据维护模块
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, 
                             QLabel, QLineEdit, QPushButton, QComboBox, 
                             QTableWidget, QTableWidgetItem, QHeaderView, 
                             QMessageBox, QGroupBox, QTextEdit, QTabWidget,
                             QSpacerItem, QSizePolicy, QAbstractItemView)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from data_handler import JsonHandler

class BasicDataWidget(QWidget):
    """基础数据维护界面类"""
    
    def __init__(self):
        """初始化基础数据维护界面"""
        super().__init__()
        self.json_handler = JsonHandler()
        self.init_ui()
    
    def init_ui(self):
        """初始化UI界面"""
        # 主布局
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # 标题
        title_label = QLabel("基础数据维护")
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
        
        # 创建标签页
        tab_widget = QTabWidget()
        tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #bdc3c7;
                border-radius: 4px;
            }
            QTabBar::tab {
                background: #ecf0f1;
                border: 1px solid #bdc3c7;
                border-bottom-color: #bdc3c7;
                border-top-left-radius: 4px;
                border-top-right-radius: 4px;
                padding: 8px 15px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background: #9b59b6;
                color: white;
            }
        """)
        
        # 人员信息标签页
        person_tab = QWidget()
        person_tab.setStyleSheet("""
            QWidget {
                background-color: #f5f5f5;
                font-family: 'Microsoft YaHei';
            }
        """)
        
        # 人员信息录入组
        person_form_group = QGroupBox("人员信息录入")
        person_form_group.setStyleSheet("""
            QGroupBox {
                font-size: 14px;
                font-weight: bold;
                color: #2c3e50;
                border: 2px solid #3498db;
                border-radius: 8px;
                margin-top: 1ex;
                padding-top: 20px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        
        # 人员信息表单布局
        person_form_layout = QFormLayout()
        person_form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        person_form_layout.setHorizontalSpacing(20)
        person_form_layout.setVerticalSpacing(15)
        
        # 姓名输入框
        self.name_edit = QLineEdit()
        self.name_edit.setFixedWidth(200)
        self.name_edit.setStyleSheet("""
            QLineEdit {
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                padding: 5px;
                font-size: 13px;
            }
            QLineEdit:focus {
                border-color: #3498db;
            }
        """)
        
        # 工号输入框
        self.employee_id_edit = QLineEdit()
        self.employee_id_edit.setFixedWidth(200)
        self.employee_id_edit.setStyleSheet("""
            QLineEdit {
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                padding: 5px;
                font-size: 13px;
            }
            QLineEdit:focus {
                border-color: #3498db;
            }
        """)
        
        # 所属岗位下拉框
        self.post_combo = QComboBox()
        self.post_combo.setFixedWidth(200)
        self.post_combo.setStyleSheet("""
            QComboBox {
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                padding: 5px;
                font-size: 13px;
                background-color: white;
            }
            QComboBox::drop-down {
                border: none;
                border-radius: 5px;
            }
            QComboBox::down-arrow {
                image: url(down_arrow.png);
                width: 12px;
                height: 12px;
                margin-right: 5px;
            }
        """)
        
        # 添加控件到表单布局
        person_form_layout.addRow("姓名:", self.name_edit)
        person_form_layout.addRow("工号:", self.employee_id_edit)
        person_form_layout.addRow("所属岗位:", self.post_combo)  # 修改为所属岗位
        
        # 按钮布局
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        
        # 添加按钮
        add_person_btn = QPushButton("添加")
        add_person_btn.setFixedSize(80, 35)
        add_person_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2ecc71;
            }
            QPushButton:pressed {
                background-color: #27ae60;
            }
        """)
        add_person_btn.clicked.connect(self.add_person)
        
        # 重置按钮
        reset_person_btn = QPushButton("重置")
        reset_person_btn.setFixedSize(80, 35)
        reset_person_btn.setStyleSheet("""
            QPushButton {
                background-color: #e67e22;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #f39c12;
            }
            QPushButton:pressed {
                background-color: #e67e22;
            }
        """)
        reset_person_btn.clicked.connect(self.reset_person_form)
        button_layout.addWidget(add_person_btn)
        button_layout.addWidget(reset_person_btn)
        button_layout.addStretch()
        
        # 将表单布局和按钮布局添加到录入组
        person_form_group_layout = QVBoxLayout()
        person_form_group_layout.addLayout(person_form_layout)
        person_form_group_layout.addLayout(button_layout)
        person_form_group.setLayout(person_form_group_layout)
        
        # 人员信息表格
        self.person_table = QTableWidget()
        self.person_table.setStyleSheet("""
            QTableWidget {
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                gridline-color: #bdc3c7;
                background-color: white;
                alternate-background-color: #f9f9f9;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QHeaderView::section {
                background-color: #3498db;
                color: white;
                padding: 8px;
                border: 1px solid #2980b9;
                font-weight: bold;
            }
        """)
        self.person_table.setAlternatingRowColors(True)
        self.person_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.person_table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        
        # 设置人员信息表格列
        self.person_table.setColumnCount(4)
        self.person_table.setHorizontalHeaderLabels(["姓名", "工号", "所属岗位", "操作"])  # 修改为所属岗位
        self.person_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.person_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        self.person_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        self.person_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)
        self.person_table.setColumnWidth(3, 100)
        self.person_table.verticalHeader().setVisible(False)
        
        # 人员信息标签页主布局
        person_layout = QVBoxLayout()
        person_layout.addWidget(person_form_group)
        person_layout.addWidget(self.person_table)
        person_tab.setLayout(person_layout)
        
        # 添加标签页
        tab_widget.addTab(person_tab, "人员信息")
        
        # 工作类型标签页
        self.create_work_type_tab(tab_widget)
        
        # 岗位信息标签页
        self.create_post_tab(tab_widget)  # 修改为岗位信息标签页
        
        # 报修事项标签页
        self.create_repair_item_tab(tab_widget)
        
        # 修复情况标签页
        self.create_repair_status_tab(tab_widget)
        main_layout.addWidget(tab_widget)
        
        # 加载数据
        self.load_personnel_data()
        self.load_districts_for_personnel()
    
    def create_post_tab(self, tab_widget):
        """创建岗位信息标签页"""
        post_widget = QWidget()
        post_layout = QVBoxLayout(post_widget)
        
        # 岗位信息录入组
        post_group = QGroupBox("岗位信息录入")
        post_group.setStyleSheet("""
            QGroupBox {
                font-size: 14px;
                font-weight: bold;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                margin-top: 1ex;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 5px;
                color: #27ae60;
            }
        """)
        
        post_form = QFormLayout(post_group)
        post_form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        post_form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)
        
        # 岗位名称输入
        self.post_name_edit = QLineEdit()
        self.post_name_edit.setPlaceholderText("请输入岗位名称")
        self.post_name_edit.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
            }
        """)
        post_form.addRow("岗位名称:", self.post_name_edit)
        
        # 岗位简拼输入
        self.post_abbr_edit = QLineEdit()
        self.post_abbr_edit.setPlaceholderText("请输入岗位简拼（用于工号生成）")
        self.post_abbr_edit.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
            }
        """)
        post_form.addRow("岗位简拼:", self.post_abbr_edit)
        post_layout.addWidget(post_group)
        
        # 按钮布局
        post_button_layout = QHBoxLayout()
        post_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        # 添加按钮
        self.add_post_button = QPushButton("添加")
        self.add_post_button.setFixedSize(80, 30)
        self.add_post_button.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #229954;
            }
        """)
        self.add_post_button.clicked.connect(self.add_post)
        post_button_layout.addWidget(self.add_post_button)
        
        # 重置按钮
        self.reset_post_button = QPushButton("重置")
        self.reset_post_button.setFixedSize(80, 30)
        self.reset_post_button.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        self.reset_post_button.clicked.connect(self.reset_post_form)
        post_button_layout.addWidget(self.reset_post_button)
        
        post_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        post_layout.addLayout(post_button_layout)
        
        # 岗位信息表格
        self.post_table = QTableWidget()
        self.post_table.setColumnCount(4)
        self.post_table.setHorizontalHeaderLabels([
            "ID", "岗位名称", "岗位简拼", "操作"
        ])
        self.post_table.setStyleSheet("""
            QTableWidget {
                gridline-color: #bdc3c7;
                font-size: 12px;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QHeaderView::section {
                background-color: #27ae60;
                color: white;
                font-weight: bold;
                padding: 8px;
                border: 1px solid #229954;
            }
        """)
        self.post_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.post_table.verticalHeader().setVisible(False)
        self.post_table.setAlternatingRowColors(True)
        self.post_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        post_layout.addWidget(self.post_table)
        
        # 加载岗位数据
        self.load_post_data()
        
        tab_widget.addTab(post_widget, "岗位信息")
    
    def load_districts_for_personnel(self):
        """加载岗位信息用于人员选择"""
        try:
            post_data = self.json_handler.load_post_info()  # 修改为加载岗位信息
            self.post_combo.clear()  # 修改为岗位下拉框
            for post in post_data:
                self.post_combo.addItem(post["name"], post)  # 修改为岗位下拉框
        except Exception as e:
            QMessageBox.critical(self, "错误", f"加载岗位信息失败: {str(e)}")
    
    def delete_personnel(self, person):
        """删除人员信息"""
        # 确认删除
        reply = QMessageBox.question(self, "确认", f"确定要删除人员 '{person['name']}' 吗？",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.No:
            return
        
        # 执行删除操作
        if self.json_handler.delete_personnel(person["id"]):
            QMessageBox.information(self, "成功", "人员信息删除成功！")
            self.load_personnel_data()  # 重新加载数据
            self.load_districts_for_personnel()  # 更新人员选择框中的岗位信息
        else:
            QMessageBox.critical(self, "错误", "人员信息删除失败！")
            
    def load_personnel_data(self):
        """加载人员信息数据"""
        try:
            personnel_data = self.json_handler.load_personnel_info()
            
            # 清空表格
            self.person_table.setRowCount(0)
            
            # 设置行数
            self.person_table.setRowCount(len(personnel_data))
            
            # 填充数据
            for row, person in enumerate(personnel_data):
                # 姓名
                name_item = QTableWidgetItem(person["name"])
                name_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.person_table.setItem(row, 0, name_item)
                
                # 工号
                employee_id_item = QTableWidgetItem(person["employee_id"])
                employee_id_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.person_table.setItem(row, 1, employee_id_item)
                
                # 所属岗位
                post_name = person.get("post_name", "")  # 修改为所属岗位
                post_item = QTableWidgetItem(post_name)  # 修改为所属岗位
                post_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.person_table.setItem(row, 2, post_item)  # 修改为所属岗位
                
                # 操作按钮
                delete_button = QPushButton("删除")
                delete_button.setFixedSize(60, 25)
                delete_button.setStyleSheet("""
                    QPushButton {
                        background-color: #e74c3c;
                        color: white;
                        font-size: 10px;
                        border: none;
                        border-radius: 3px;
                    }
                    QPushButton:hover {
                        background-color: #c0392b;
                    }
                """)
                delete_button.clicked.connect(lambda checked, p=person: self.delete_personnel(p))
                
                button_layout = QHBoxLayout()
                button_layout.addWidget(delete_button)
                button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
                button_layout.setContentsMargins(0, 0, 0, 0)
                
                button_widget = QWidget()
                button_widget.setLayout(button_layout)
                self.person_table.setCellWidget(row, 3, button_widget)
        except Exception as e:
            QMessageBox.critical(self, "错误", f"加载人员信息失败: {str(e)}")
    
    def load_post_data(self):
        """加载岗位数据"""
        try:
            post_data = self.json_handler.load_post_info()
            
            # 清空表格
            self.post_table.setRowCount(0)
            
            # 设置行数
            self.post_table.setRowCount(len(post_data))
            
            # 填充数据
            for row, post in enumerate(post_data):
                # ID
                id_item = QTableWidgetItem(post["id"])
                id_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.post_table.setItem(row, 0, id_item)
                
                # 岗位名称
                name_item = QTableWidgetItem(post["name"])
                name_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.post_table.setItem(row, 1, name_item)
                
                # 岗位简拼
                abbr_item = QTableWidgetItem(post.get("abbreviation", ""))
                abbr_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.post_table.setItem(row, 2, abbr_item)
                
                # 操作按钮
                delete_button = QPushButton("删除")
                delete_button.setFixedSize(60, 25)
                delete_button.setStyleSheet("""
                    QPushButton {
                        background-color: #e74c3c;
                        color: white;
                        font-size: 10px;
                        border: none;
                        border-radius: 3px;
                    }
                    QPushButton:hover {
                        background-color: #c0392b;
                    }
                """)
                delete_button.clicked.connect(lambda checked, p=post: self.delete_post(p))
                
                button_layout = QHBoxLayout()
                button_layout.addWidget(delete_button)
                button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
                button_layout.setContentsMargins(0, 0, 0, 0)
                
                button_widget = QWidget()
                button_widget.setLayout(button_layout)
                self.post_table.setCellWidget(row, 3, button_widget)
        except Exception as e:
            QMessageBox.critical(self, "错误", f"加载岗位信息失败: {str(e)}")
    
    def add_person(self):
        """添加人员"""
        try:
            # 获取表单数据
            name = self.name_edit.text().strip()
            post_data = self.post_combo.currentData()  # 修改为岗位数据
            
            # 验证必填字段
            if not name:
                QMessageBox.warning(self, "警告", "请输入人员姓名！")
                return
            
            # 自动生成工号
            employee_id = self.generate_employee_id(post_data)  # 根据岗位自动生成工号
            
            # 构造人员数据
            person_data = {
                "name": name,
                "employee_id": employee_id,
                "post_id": post_data["id"] if post_data else "",  # 修改为岗位ID
                "post_name": post_data["name"] if post_data else "",  # 修改为岗位名称
                "post_abbr": post_data.get("abbreviation", "") if post_data else ""  # 添加岗位简拼
            }
            
            # 保存人员数据（使用数据处理器的save_personnel方法）
            result = self.json_handler.save_personnel(person_data)
            if not result:
                QMessageBox.critical(self, "错误", "保存人员信息失败！")
                return
            
            # 显示成功消息
            QMessageBox.information(self, "成功", f"人员信息添加成功！工号：{employee_id}")
            
            # 重置表单
            self.reset_person_form()
            
            # 重新加载数据
            self.load_personnel_data()
            self.load_districts_for_personnel()  # 重新加载岗位选择框
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"添加人员信息失败: {str(e)}")
    
    def generate_employee_id(self, post_data):
        """根据岗位和序号自动生成工号，取岗位的简拼和4位数字"""
        if not post_data:
            return ""
        
        # 获取岗位简拼
        abbreviation = post_data.get("abbreviation", "")
        if not abbreviation:
            # 如果没有简拼，使用岗位名称的首字母
            abbreviation = "".join([word[0].upper() for word in post_data["name"].split()])
        
        # 获取该岗位下已有的人员数量
        personnel_data = self.json_handler.load_personnel_info()
        post_personnel_count = len([p for p in personnel_data if p.get("post_id") == post_data["id"]])
        
        # 生成4位数字序号（从0001开始）
        sequence_number = f"{post_personnel_count + 1:04d}"
        
        # 组合工号
        employee_id = f"{abbreviation}{sequence_number}"
        return employee_id
    
    def reset_person_form(self):
        """重置人员表单"""
        self.name_edit.clear()
        self.post_combo.setCurrentIndex(0 if self.post_combo.count() > 0 else -1)  # 修改为岗位下拉框
    
    def add_post(self):
        """添加岗位信息"""
        # 获取表单数据
        name = self.post_name_edit.text().strip()
        abbreviation = self.post_abbr_edit.text().strip()
        
        # 验证数据
        if not name:
            QMessageBox.warning(self, "警告", "请输入岗位名称！")
            return
        
        if not abbreviation:
            QMessageBox.warning(self, "警告", "请输入岗位简拼！")
            return
        
        # 检查是否已存在同名岗位
        posts = self.json_handler.load_post_info()
        if any(p.get("name") == name for p in posts):
            QMessageBox.warning(self, "警告", "已存在同名岗位！")
            return
        
        # 检查是否已存在相同简拼
        if any(p.get("abbreviation") == abbreviation for p in posts):
            QMessageBox.warning(self, "警告", "已存在相同简拼的岗位！")
            return
        
        # 准备数据
        post_data = {
            "name": name,
            "abbreviation": abbreviation
        }
        
        # 保存数据
        if self.json_handler.save_post(post_data):
            QMessageBox.information(self, "成功", "岗位信息添加成功！")
            self.reset_post_form()
            self.load_post_data()  # 重新加载数据
            self.load_districts_for_personnel()  # 更新人员选择框中的岗位信息
        else:
            QMessageBox.critical(self, "错误", "岗位信息添加失败！")
    
    def reset_post_form(self):
        """重置岗位表单"""
        self.post_name_edit.clear()
        self.post_abbr_edit.clear()
        
    def delete_post(self, post):
        """删除岗位信息"""
        # 确认删除
        reply = QMessageBox.question(self, "确认", f"确定要删除岗位 '{post['name']}' 吗？",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.No:
            return
        
        # 检查是否有人员属于该岗位
        personnel = self.json_handler.load_personnel_info()
        if any(p.get("post_name") == post["name"] for p in personnel):
            QMessageBox.warning(self, "警告", "该岗位下存在人员信息，无法删除！")
            return
        
        # 执行删除操作
        if self.json_handler.delete_post(post["id"]):
            QMessageBox.information(self, "成功", "岗位信息删除成功！")
            self.load_post_data()  # 重新加载数据
            # 更新人员选择框中的岗位信息
            self.load_districts_for_personnel()
        else:
            QMessageBox.critical(self, "错误", "岗位信息删除失败！")

    def create_work_type_tab(self, tab_widget):
        """创建工作类型标签页"""
        work_type_widget = QWidget()
        work_type_layout = QVBoxLayout(work_type_widget)
        
        # 工作类型录入组
        work_type_group = QGroupBox("工作类型录入")
        work_type_group.setStyleSheet("""
            QGroupBox {
                font-size: 14px;
                font-weight: bold;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                margin-top: 1ex;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 5px;
                color: #8e44ad;
            }
        """)
        
        work_type_form = QFormLayout(work_type_group)
        work_type_form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        work_type_form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)
        
        # 工作类型名称输入
        self.work_type_name_edit = QLineEdit()
        self.work_type_name_edit.setPlaceholderText("请输入工作类型名称")
        self.work_type_name_edit.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
            }
        """)
        work_type_form.addRow("工作类型名称:", self.work_type_name_edit)
        
        # 移除工作类型单位输入框相关代码
        work_type_layout.addWidget(work_type_group)
        
        # 按钮布局
        work_type_button_layout = QHBoxLayout()
        work_type_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        # 添加按钮
        self.add_work_type_button = QPushButton("添加")
        self.add_work_type_button.setFixedSize(80, 30)
        self.add_work_type_button.setStyleSheet("""
            QPushButton {
                background-color: #8e44ad;
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #7d3c98;
            }
        """)
        self.add_work_type_button.clicked.connect(self.add_work_type)
        work_type_button_layout.addWidget(self.add_work_type_button)
        
        # 重置按钮
        self.reset_work_type_button = QPushButton("重置")
        self.reset_work_type_button.setFixedSize(80, 30)
        self.reset_work_type_button.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        self.reset_work_type_button.clicked.connect(self.reset_work_type_form)
        work_type_button_layout.addWidget(self.reset_work_type_button)
        
        work_type_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        work_type_layout.addLayout(work_type_button_layout)
        
        # 工作类型表格
        self.work_type_table = QTableWidget()
        self.work_type_table.setColumnCount(3)  # 修改列数为3（ID、名称和操作）
        self.work_type_table.setHorizontalHeaderLabels([
            "ID", "工作类型名称", "操作"
        ])
        self.work_type_table.setStyleSheet("""
            QTableWidget {
                gridline-color: #bdc3c7;
                font-size: 12px;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QHeaderView::section {
                background-color: #8e44ad;
                color: white;
                font-weight: bold;
                padding: 8px;
                border: 1px solid #7d3c98;
            }
        """)
        self.work_type_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.work_type_table.verticalHeader().setVisible(False)
        self.work_type_table.setAlternatingRowColors(True)
        self.work_type_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        work_type_layout.addWidget(self.work_type_table)
        
        # 加载工作类型数据
        self.load_work_types_data()
        
        tab_widget.addTab(work_type_widget, "工作类型")
    
    def load_work_types_data(self):
        """加载工作类型数据"""
        try:
            work_types_data = self.json_handler.load_work_types()
            
            # 清空表格
            self.work_type_table.setRowCount(0)
            
            # 设置行数
            self.work_type_table.setRowCount(len(work_types_data))
            
            # 填充数据
            for row, work_type in enumerate(work_types_data):
                # ID
                id_item = QTableWidgetItem(str(work_type["id"]))
                id_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.work_type_table.setItem(row, 0, id_item)
                
                # 工作类型名称
                name_item = QTableWidgetItem(work_type["name"])
                name_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.work_type_table.setItem(row, 1, name_item)
                
                # 操作按钮
                delete_button = QPushButton("删除")
                delete_button.setFixedSize(60, 25)
                delete_button.setStyleSheet("""
                    QPushButton {
                        background-color: #e74c3c;
                        color: white;
                        font-size: 10px;
                        border: none;
                        border-radius: 3px;
                    }
                    QPushButton:hover {
                        background-color: #c0392b;
                    }
                """)
                delete_button.clicked.connect(lambda checked, wt=work_type: self.delete_work_type(wt))
                
                button_layout = QHBoxLayout()
                button_layout.addWidget(delete_button)
                button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
                button_layout.setContentsMargins(0, 0, 0, 0)
                
                button_widget = QWidget()
                button_widget.setLayout(button_layout)
                self.work_type_table.setCellWidget(row, 2, button_widget)
        except Exception as e:
            QMessageBox.critical(self, "错误", f"加载工作类型失败: {str(e)}")
    
    def add_work_type(self):
        """添加工作类型"""
        try:
            # 获取表单数据
            name = self.work_type_name_edit.text().strip()
            
            # 验证必填字段
            if not name:
                QMessageBox.warning(self, "警告", "请输入工作类型名称！")
                return
            
            # 构造工作类型数据
            work_type_data = {
                "name": name
            }
            
            # 保存工作类型数据（使用数据处理器的save_work_type方法）
            result = self.json_handler.save_work_type(work_type_data)
            if not result:
                QMessageBox.critical(self, "错误", "保存工作类型失败！")
                return
            
            # 显示成功消息
            QMessageBox.information(self, "成功", "工作类型添加成功！")
            
            # 重置表单
            self.reset_work_type_form()
            
            # 重新加载数据
            self.load_work_types_data()
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"添加工作类型失败: {str(e)}")
    
    def reset_work_type_form(self):
        """重置工作类型表单"""
        self.work_type_name_edit.clear()
    
    def delete_work_type(self, work_type):
        """删除工作类型"""
        # 确认删除
        reply = QMessageBox.question(self, "确认", f"确定要删除工作类型 '{work_type['name']}' 吗？",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.No:
            return
        
        # 执行删除操作
        if self.json_handler.delete_work_type(work_type["id"]):
            QMessageBox.information(self, "成功", "工作类型删除成功！")
            self.load_work_types_data()  # 重新加载数据
        else:
            QMessageBox.critical(self, "错误", "工作类型删除失败！")
    
    def create_repair_item_tab(self, tab_widget):
        """创建报修事项标签页"""
        repair_item_widget = QWidget()
        repair_item_layout = QVBoxLayout(repair_item_widget)
        
        # 报修事项录入组
        repair_item_group = QGroupBox("报修事项录入")
        repair_item_group.setStyleSheet("""
            QGroupBox {
                font-size: 14px;
                font-weight: bold;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                margin-top: 1ex;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 5px;
                color: #e67e22;
            }
        """)
        
        repair_item_form = QFormLayout(repair_item_group)
        repair_item_form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        repair_item_form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)
        
        # 报修事项名称输入
        self.repair_item_name_edit = QLineEdit()
        self.repair_item_name_edit.setPlaceholderText("请输入报修事项名称")
        self.repair_item_name_edit.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
            }
        """)
        repair_item_form.addRow("报修事项名称:", self.repair_item_name_edit)
        
        repair_item_layout.addWidget(repair_item_group)
        
        # 按钮布局
        repair_item_button_layout = QHBoxLayout()
        repair_item_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        # 添加按钮
        self.add_repair_item_button = QPushButton("添加")
        self.add_repair_item_button.setFixedSize(80, 30)
        self.add_repair_item_button.setStyleSheet("""
            QPushButton {
                background-color: #e67e22;
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #d35400;
            }
        """)
        self.add_repair_item_button.clicked.connect(self.add_repair_item)
        repair_item_button_layout.addWidget(self.add_repair_item_button)
        
        # 重置按钮
        self.reset_repair_item_button = QPushButton("重置")
        self.reset_repair_item_button.setFixedSize(80, 30)
        self.reset_repair_item_button.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        self.reset_repair_item_button.clicked.connect(self.reset_repair_item_form)
        repair_item_button_layout.addWidget(self.reset_repair_item_button)
        
        repair_item_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        repair_item_layout.addLayout(repair_item_button_layout)
        
        # 报修事项表格
        self.repair_item_table = QTableWidget()
        self.repair_item_table.setColumnCount(3)
        self.repair_item_table.setHorizontalHeaderLabels([
            "ID", "报修事项名称", "操作"
        ])
        self.repair_item_table.setStyleSheet("""
            QTableWidget {
                gridline-color: #bdc3c7;
                font-size: 12px;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QHeaderView::section {
                background-color: #e67e22;
                color: white;
                font-weight: bold;
                padding: 8px;
                border: 1px solid #d35400;
            }
        """)
        self.repair_item_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.repair_item_table.verticalHeader().setVisible(False)
        self.repair_item_table.setAlternatingRowColors(True)
        self.repair_item_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        repair_item_layout.addWidget(self.repair_item_table)
        
        # 加载报修事项数据
        self.load_repair_items_data()
        
        tab_widget.addTab(repair_item_widget, "报修事项")
    
    def load_repair_items_data(self):
        """加载报修事项数据"""
        try:
            repair_items_data = self.json_handler.get_repair_items()
            
            # 清空表格
            self.repair_item_table.setRowCount(0)
            
            # 设置行数
            self.repair_item_table.setRowCount(len(repair_items_data))
            
            # 填充数据
            for row, repair_item in enumerate(repair_items_data):
                # ID
                id_item = QTableWidgetItem(str(repair_item["id"]))
                id_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.repair_item_table.setItem(row, 0, id_item)
                
                # 报修事项名称
                name_item = QTableWidgetItem(repair_item["name"])
                name_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.repair_item_table.setItem(row, 1, name_item)
                
                # 操作按钮
                delete_button = QPushButton("删除")
                delete_button.setFixedSize(60, 25)
                delete_button.setStyleSheet("""
                    QPushButton {
                        background-color: #e74c3c;
                        color: white;
                        font-size: 10px;
                        border: none;
                        border-radius: 3px;
                    }
                    QPushButton:hover {
                        background-color: #c0392b;
                    }
                """)
                delete_button.clicked.connect(lambda checked, ri=repair_item: self.delete_repair_item(ri))
                
                button_layout = QHBoxLayout()
                button_layout.addWidget(delete_button)
                button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
                button_layout.setContentsMargins(0, 0, 0, 0)
                
                button_widget = QWidget()
                button_widget.setLayout(button_layout)
                self.repair_item_table.setCellWidget(row, 2, button_widget)
        except Exception as e:
            QMessageBox.critical(self, "错误", f"加载报修事项失败: {str(e)}")
    
    def add_repair_item(self):
        """添加报修事项"""
        try:
            # 获取表单数据
            name = self.repair_item_name_edit.text().strip()
            
            # 验证必填字段
            if not name:
                QMessageBox.warning(self, "警告", "请输入报修事项名称！")
                return
            
            # 构造报修事项数据
            repair_item_data = {
                "name": name
            }
            
            # 保存报修事项数据（使用数据处理器的save_repair_item方法）
            result = self.json_handler.save_repair_item(repair_item_data)
            if not result:
                QMessageBox.critical(self, "错误", "保存报修事项失败！")
                return
            
            # 显示成功消息
            QMessageBox.information(self, "成功", "报修事项添加成功！")
            
            # 重置表单
            self.reset_repair_item_form()
            
            # 重新加载数据
            self.load_repair_items_data()
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"添加报修事项失败: {str(e)}")
    
    def reset_repair_item_form(self):
        """重置报修事项表单"""
        self.repair_item_name_edit.clear()
    
    def delete_repair_item(self, repair_item):
        """删除报修事项"""
        # 确认删除
        reply = QMessageBox.question(self, "确认", f"确定要删除报修事项 '{repair_item['name']}' 吗？",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.No:
            return
        
        # 执行删除操作
        if self.json_handler.delete_repair_item(repair_item["id"]):
            QMessageBox.information(self, "成功", "报修事项删除成功！")
            self.load_repair_items_data()  # 重新加载数据
        else:
            QMessageBox.critical(self, "错误", "报修事项删除失败！")
    
    def create_repair_status_tab(self, tab_widget):
        """创建修复情况标签页"""
        repair_status_widget = QWidget()
        repair_status_layout = QVBoxLayout(repair_status_widget)
        
        # 修复情况录入组
        repair_status_group = QGroupBox("修复情况录入")
        repair_status_group.setStyleSheet("""
            QGroupBox {
                font-size: 14px;
                font-weight: bold;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                margin-top: 1ex;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 5px;
                color: #2c3e50;
            }
        """)
        
        repair_status_form = QFormLayout(repair_status_group)
        repair_status_form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        repair_status_form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)
        
        # 修复情况名称输入
        self.repair_status_name_edit = QLineEdit()
        self.repair_status_name_edit.setPlaceholderText("请输入修复情况名称")
        self.repair_status_name_edit.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
            }
        """)
        repair_status_form.addRow("修复情况名称:", self.repair_status_name_edit)
        
        repair_status_layout.addWidget(repair_status_group)
        
        # 按钮布局
        repair_status_button_layout = QHBoxLayout()
        repair_status_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        # 添加按钮
        self.add_repair_status_button = QPushButton("添加")
        self.add_repair_status_button.setFixedSize(80, 30)
        self.add_repair_status_button.setStyleSheet("""
            QPushButton {
                background-color: #2c3e50;
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #34495e;
            }
        """)
        self.add_repair_status_button.clicked.connect(self.add_repair_status)
        repair_status_button_layout.addWidget(self.add_repair_status_button)
        
        # 重置按钮
        self.reset_repair_status_button = QPushButton("重置")
        self.reset_repair_status_button.setFixedSize(80, 30)
        self.reset_repair_status_button.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        self.reset_repair_status_button.clicked.connect(self.reset_repair_status_form)
        repair_status_button_layout.addWidget(self.reset_repair_status_button)
        
        repair_status_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        repair_status_layout.addLayout(repair_status_button_layout)
        
        # 修复情况表格
        self.repair_status_table = QTableWidget()
        self.repair_status_table.setColumnCount(3)
        self.repair_status_table.setHorizontalHeaderLabels([
            "ID", "修复情况名称", "操作"
        ])
        self.repair_status_table.setStyleSheet("""
            QTableWidget {
                gridline-color: #bdc3c7;
                font-size: 12px;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QHeaderView::section {
                background-color: #2c3e50;
                color: white;
                font-weight: bold;
                padding: 8px;
                border: 1px solid #34495e;
            }
        """)
        self.repair_status_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.repair_status_table.verticalHeader().setVisible(False)
        self.repair_status_table.setAlternatingRowColors(True)
        self.repair_status_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        repair_status_layout.addWidget(self.repair_status_table)
        
        # 加载修复情况数据
        self.load_repair_status_data()
        
        tab_widget.addTab(repair_status_widget, "修复情况")
    
    def load_repair_status_data(self):
        """加载修复情况数据"""
        try:
            repair_status_data = self.json_handler.get_repair_status()
            
            # 清空表格
            self.repair_status_table.setRowCount(0)
            
            # 设置行数
            self.repair_status_table.setRowCount(len(repair_status_data))
            
            # 填充数据
            for row, status in enumerate(repair_status_data):
                # ID
                id_item = QTableWidgetItem(str(status["id"]))
                id_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.repair_status_table.setItem(row, 0, id_item)
                
                # 修复情况名称
                name_item = QTableWidgetItem(status["name"])
                name_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.repair_status_table.setItem(row, 1, name_item)
                
                # 操作按钮
                delete_button = QPushButton("删除")
                delete_button.setFixedSize(60, 25)
                delete_button.setStyleSheet("""
                    QPushButton {
                        background-color: #e74c3c;
                        color: white;
                        font-size: 10px;
                        border: none;
                        border-radius: 3px;
                    }
                    QPushButton:hover {
                        background-color: #c0392b;
                    }
                """)
                delete_button.clicked.connect(lambda checked, rs=status: self.delete_repair_status(rs))
                
                button_layout = QHBoxLayout()
                button_layout.addWidget(delete_button)
                button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
                button_layout.setContentsMargins(0, 0, 0, 0)
                
                button_widget = QWidget()
                button_widget.setLayout(button_layout)
                self.repair_status_table.setCellWidget(row, 2, button_widget)
        except Exception as e:
            QMessageBox.critical(self, "错误", f"加载修复情况失败: {str(e)}")
    
    def add_repair_status(self):
        """添加修复情况"""
        try:
            # 获取表单数据
            name = self.repair_status_name_edit.text().strip()
            
            # 验证必填字段
            if not name:
                QMessageBox.warning(self, "警告", "请输入修复情况名称！")
                return
            
            # 构造修复情况数据
            repair_status_data = {
                "name": name
            }
            
            # 保存修复情况数据（使用数据处理器的save_repair_status方法）
            result = self.json_handler.save_repair_status(repair_status_data)
            if not result:
                QMessageBox.critical(self, "错误", "保存修复情况失败！")
                return
            
            # 显示成功消息
            QMessageBox.information(self, "成功", "修复情况添加成功！")
            
            # 重置表单
            self.reset_repair_status_form()
            
            # 重新加载数据
            self.load_repair_status_data()
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"添加修复情况失败: {str(e)}")
    
    def reset_repair_status_form(self):
        """重置修复情况表单"""
        self.repair_status_name_edit.clear()
    
    def delete_repair_status(self, repair_status):
        """删除修复情况"""
        # 确认删除
        reply = QMessageBox.question(self, "确认", f"确定要删除修复情况 '{repair_status['name']}' 吗？",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.No:
            return
        
        # 执行删除操作
        if self.json_handler.delete_repair_status(repair_status["id"]):
            QMessageBox.information(self, "成功", "修复情况删除成功！")
            self.load_repair_status_data()  # 重新加载数据
        else:
            QMessageBox.critical(self, "错误", "修复情况删除失败！")

if __name__ == '__main__':
    from PyQt6.QtWidgets import QApplication
    import sys
    
    app = QApplication(sys.argv)
    widget = BasicDataWidget()
    widget.show()
    sys.exit(app.exec())