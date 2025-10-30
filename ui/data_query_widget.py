#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据查询模块
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, 
                             QLabel, QLineEdit, QPushButton, QComboBox, 
                             QDateEdit, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QMessageBox, QGroupBox, QTextEdit,
                             QTabWidget, QGridLayout, QSpacerItem, QSpinBox,
                             QFileDialog)
from PyQt6.QtWidgets import QSizePolicy
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QFont

from data_handler import JsonHandler
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import json

# 尝试导入openpyxl，用于Excel导出功能
try:
    from openpyxl import Workbook
    OPENPYXL_AVAILABLE = True
except ImportError:
    OPENPYXL_AVAILABLE = False

# 设置matplotlib支持中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

class DataQueryWidget(QWidget):
    """数据查询界面类"""
    
    def __init__(self):
        """初始化数据查询界面"""
        super().__init__()
        self.json_handler = JsonHandler()
        self.all_records = []  # 存储所有查询结果
        self.current_page = 1  # 当前页码
        self.page_size = 10    # 每页显示记录数
        self.total_pages = 1   # 总页数
        self.init_ui()
    
    def init_ui(self):
        """初始化UI界面"""
        # 主布局
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # 标题
        title_label = QLabel("数据查询")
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
                background: #3498db;
                color: white;
            }
        """)
        
        # 数据查询标签页
        self.create_query_tab(tab_widget)
        
        # 统计图表标签页
        self.create_statistics_tab(tab_widget)
        
        main_layout.addWidget(tab_widget)
    
    def create_query_tab(self, tab_widget):
        """创建数据查询标签页"""
        query_widget = QWidget()
        query_layout = QVBoxLayout(query_widget)
        
        # 查询条件组
        query_group = QGroupBox("查询条件")
        query_group.setStyleSheet("""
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
                color: #3498db;
            }
        """)
        
        query_form = QFormLayout(query_group)
        query_form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        query_form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)
        
        # 开始日期
        self.start_date_edit = QDateEdit()
        self.start_date_edit.setCalendarPopup(True)
        self.start_date_edit.setDate(QDate.currentDate().addMonths(-1))
        self.start_date_edit.setStyleSheet("""
            QDateEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
            }
        """)
        query_form.addRow("开始日期:", self.start_date_edit)
        
        # 结束日期
        self.end_date_edit = QDateEdit()
        self.end_date_edit.setCalendarPopup(True)
        self.end_date_edit.setDate(QDate.currentDate())
        self.end_date_edit.setStyleSheet("""
            QDateEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
            }
        """)
        query_form.addRow("结束日期:", self.end_date_edit)
        
        # 维修人员选择
        self.query_person_combo = QComboBox()
        self.query_person_combo.setStyleSheet("""
            QComboBox {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
                min-width: 150px;
            }
        """)
        query_form.addRow("维修人员:", self.query_person_combo)
        
        # 工作类型选择
        self.query_work_type_combo = QComboBox()
        self.query_work_type_combo.setStyleSheet("""
            QComboBox {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
                min-width: 150px;
            }
        """)
        self.query_work_type_combo.currentIndexChanged.connect(self.on_work_type_changed)
        query_form.addRow("工作类型:", self.query_work_type_combo)
        
        # 报修地址
        self.address_edit = QLineEdit()
        self.address_edit.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
                min-width: 150px;
            }
        """)
        query_form.addRow("报修地址:", self.address_edit)
        
        query_layout.addWidget(query_group)
        
        # 查询按钮
        button_layout = QHBoxLayout()
        button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        self.query_button = QPushButton("查询")
        self.query_button.setFixedSize(80, 30)
        self.query_button.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.query_button.clicked.connect(self.query_records)
        button_layout.addWidget(self.query_button)
        
        # 重置按钮
        self.reset_query_button = QPushButton("重置")
        self.reset_query_button.setFixedSize(80, 30)
        self.reset_query_button.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        self.reset_query_button.clicked.connect(self.reset_query_conditions)
        button_layout.addWidget(self.reset_query_button)
        
        # 导出Excel按钮
        self.export_excel_button = QPushButton("导出Excel")
        self.export_excel_button.setFixedSize(100, 30)
        self.export_excel_button.setStyleSheet("""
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
        self.export_excel_button.clicked.connect(self.export_to_excel)
        button_layout.addWidget(self.export_excel_button)
        
        button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        query_layout.addLayout(button_layout)
        
        # 结果表格
        self.result_table = QTableWidget()
        self.result_table.setColumnCount(13)
        self.result_table.setHorizontalHeaderLabels([
            "工作类型", "维修人员", "派单人", "客户名称", "业务号", "订单号", 
            "报修地址", "联系电话", "下派时间", "竣工时间", "维修状态", "维修项目", "数量"
        ])
        self.result_table.setStyleSheet("""
            QTableWidget {
                gridline-color: #bdc3c7;
                font-size: 12px;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QHeaderView::section {
                background-color: #3498db;
                color: white;
                font-weight: bold;
                padding: 8px;
                border: 1px solid #2980b9;
            }
        """)
        # 设置表格列宽调整模式
        # 对于需要根据内容调整宽度的列（业务号、订单号、报修地址、联系电话），设置为ResizeToContents
        # 其他列设置为Stretch以填充剩余空间
        self.result_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        # 设置特定列根据内容调整宽度
        self.result_table.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)  # 业务号
        self.result_table.horizontalHeader().setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)  # 订单号
        self.result_table.horizontalHeader().setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)  # 报修地址
        self.result_table.horizontalHeader().setSectionResizeMode(7, QHeaderView.ResizeMode.ResizeToContents)  # 联系电话
        self.result_table.verticalHeader().setVisible(False)
        self.result_table.setAlternatingRowColors(True)
        self.result_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        query_layout.addWidget(self.result_table)
        
        # 分页控件
        self.create_pagination_controls(query_layout)
        
        # 加载基础数据
        self.load_basic_data_for_query()
        
        tab_widget.addTab(query_widget, "数据查询")
    
    def create_pagination_controls(self, layout):
        """创建分页控件"""
        pagination_layout = QHBoxLayout()
        
        # 每页显示记录数
        page_size_label = QLabel("每页显示:")
        self.page_size_spinbox = QSpinBox()
        self.page_size_spinbox.setRange(5, 100)
        self.page_size_spinbox.setValue(self.page_size)
        self.page_size_spinbox.valueChanged.connect(self.on_page_size_changed)
        
        # 页码信息
        self.page_info_label = QLabel("第 1 页，共 1 页")
        
        # 首页按钮
        self.first_page_button = QPushButton("首页")
        self.first_page_button.clicked.connect(lambda: self.switch_page(1))
        self.first_page_button.setEnabled(False)
        
        # 上一页按钮
        self.prev_page_button = QPushButton("上一页")
        self.prev_page_button.clicked.connect(lambda: self.switch_page(self.current_page - 1))
        self.prev_page_button.setEnabled(False)
        
        # 页码输入框
        self.page_number_spinbox = QSpinBox()
        # 限制初始范围防止溢出
        self.page_number_spinbox.setRange(1, 1000000)  # 设置一个合理的初始最大值
        self.page_number_spinbox.setValue(1)
        self.page_number_spinbox.valueChanged.connect(self.on_page_number_changed)
        
        # 下一页按钮
        self.next_page_button = QPushButton("下一页")
        self.next_page_button.clicked.connect(lambda: self.switch_page(self.current_page + 1))
        self.next_page_button.setEnabled(False)
        
        # 末页按钮
        self.last_page_button = QPushButton("末页")
        self.last_page_button.clicked.connect(lambda: self.switch_page(self.total_pages))
        self.last_page_button.setEnabled(False)
        
        # 添加控件到布局
        pagination_layout.addWidget(page_size_label)
        pagination_layout.addWidget(self.page_size_spinbox)
        pagination_layout.addSpacing(20)
        pagination_layout.addWidget(self.page_info_label)
        pagination_layout.addStretch()
        pagination_layout.addWidget(self.first_page_button)
        pagination_layout.addWidget(self.prev_page_button)
        pagination_layout.addWidget(self.page_number_spinbox)
        pagination_layout.addWidget(self.next_page_button)
        pagination_layout.addWidget(self.last_page_button)
        
        layout.addLayout(pagination_layout)
    
    def update_pagination_controls(self):
        """更新分页控件状态"""
        try:
            # 确保页码信息有效
            if self.current_page < 1:
                self.current_page = 1
            if self.total_pages < 1:
                self.total_pages = 1
            
            # 限制total_pages不超过32位整数最大值，防止溢出
            MAX_INT32 = 2147483647
            safe_total_pages = min(self.total_pages, MAX_INT32)
            safe_current_page = min(self.current_page, safe_total_pages)
            
            # 更新页码信息
            self.page_info_label.setText(f"第 {safe_current_page} 页，共 {safe_total_pages} 页")
            
            # 更新页码输入框范围，防止整数溢出
            self.page_number_spinbox.setRange(1, safe_total_pages)
            self.page_number_spinbox.setValue(safe_current_page)
            
            # 更新按钮状态
            self.first_page_button.setEnabled(safe_current_page > 1)
            self.prev_page_button.setEnabled(safe_current_page > 1)
            self.next_page_button.setEnabled(safe_current_page < safe_total_pages)
            self.last_page_button.setEnabled(safe_current_page < safe_total_pages)
        except Exception as e:
            print(f"更新分页控件时出错: {e}")
            # 禁用所有分页按钮以防止进一步错误
            self.first_page_button.setEnabled(False)
            self.prev_page_button.setEnabled(False)
            self.next_page_button.setEnabled(False)
            self.last_page_button.setEnabled(False)
    
    def switch_page(self, page_number):
        """切换到指定页"""
        try:
            # 限制page_number不超过32位整数最大值，防止溢出
            MAX_INT32 = 2147483647
            page_number = min(page_number, MAX_INT32)
            
            # 确保页码在有效范围内
            if page_number < 1:
                page_number = 1
            elif page_number > self.total_pages:
                page_number = self.total_pages
            
            self.current_page = page_number
            
            # 在切换页面前重新计算总页数（防止数据变化）
            self.calculate_total_pages()
            
            # 再次确保页码在有效范围内（重新计算后）
            if self.current_page > self.total_pages:
                self.current_page = self.total_pages
            
            self.display_current_page()
            self.update_pagination_controls()
        except Exception as e:
            print(f"切换页面时出错: {e}")
            import traceback
            traceback.print_exc()
            # 保持在当前页
            self.display_current_page()
            self.update_pagination_controls()
    
    def on_page_size_changed(self, value):
        """每页显示记录数改变时的处理"""
        self.page_size = value
        self.calculate_total_pages()
        self.current_page = 1
        self.display_current_page()
        self.update_pagination_controls()
    
    def on_page_number_changed(self, value):
        """页码输入框值改变时的处理"""
        self.switch_page(value)
    
    def on_work_type_changed(self, index):
        """工作类型选择变化时的处理"""
        # 自动触发查询
        self.query_records()
    
    def export_to_excel(self):
        """导出查询结果到Excel"""
        try:
            # 检查是否安装了openpyxl
            if not OPENPYXL_AVAILABLE:
                QMessageBox.critical(self, "错误", "缺少openpyxl库，请先安装：pip install openpyxl")
                return
            
            # 检查是否有查询结果
            if not self.all_records:
                QMessageBox.information(self, "提示", "没有数据可导出，请先查询数据")
                return
            
            # 选择保存路径
            file_path, _ = QFileDialog.getSaveFileName(self, "保存Excel文件", "query_results.xlsx", "Excel Files (*.xlsx)")
            
            if not file_path:
                return
            
            # 创建工作簿
            wb = Workbook()
            
            # 创建工作表
            ws = wb.active
            ws.title = "查询结果"
            
            # 写入表头
            headers = ["工作类型", "维修人员", "派单人", "客户名称", "业务号", "订单号", 
                      "报修地址", "联系电话", "下派时间", "竣工时间", "维修状态", "维修项目", "数量"]
            ws.append(headers)
            
            # 写入数据
            for record in self.all_records:
                # 处理工作类型和数量
                work_types_names = record.get("work_types_names", [])
                work_type_text = ", ".join(work_types_names) if work_types_names else ""
                quantity = len(work_types_names) if work_types_names else 0
                
                row = [
                    work_type_text,
                    record.get("maintainer_name", ""),
                    record.get("dispatcher_name", ""),
                    record.get("customer_name", ""),
                    record.get("business_number", ""),
                    record.get("order_number", ""),
                    record.get("address", ""),
                    record.get("phone", ""),
                    record.get("date", ""),
                    record.get("completion_time", ""),
                    record.get("repair_status_name", ""),
                    record.get("repair_item_name", ""),
                    quantity
                ]
                ws.append(row)
            
            # 保存文件
            wb.save(file_path)
            
            QMessageBox.information(self, "成功", f"数据导出成功！\n文件位置: {file_path}")
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"导出数据到Excel失败: {str(e)}")
    
    def calculate_total_pages(self):
        """计算总页数"""
        try:
            if not self.all_records:
                self.total_pages = 1
            else:
                # 防止计算结果溢出32位整数范围
                total_records = len(self.all_records)
                MAX_INT32 = 2147483647
                
                # 检查是否会溢出
                if total_records > MAX_INT32:
                    self.total_pages = MAX_INT32
                else:
                    calculated_pages = (total_records + self.page_size - 1) // self.page_size
                    self.total_pages = min(max(1, calculated_pages), MAX_INT32)
        except Exception as e:
            print(f"计算总页数时出错: {e}")
            import traceback
            traceback.print_exc()
            self.total_pages = 1
    
    def display_current_page(self):
        """显示当前页的数据"""
        try:
            # 确保all_records不为空且current_page有效
            if not self.all_records:
                self.display_query_results([])
                return
            
            # 确保current_page在有效范围内
            if self.current_page < 1:
                self.current_page = 1
            elif self.current_page > self.total_pages:
                self.current_page = self.total_pages
            
            # 计算当前页的记录范围
            start_index = (self.current_page - 1) * self.page_size
            end_index = min(start_index + self.page_size, len(self.all_records))
            
            # 确保索引不越界 - 增强检查
            if start_index >= len(self.all_records):
                # 如果起始索引超出范围，回到最后一页
                self.current_page = self.total_pages
                start_index = max(0, (self.current_page - 1) * self.page_size)
                end_index = len(self.all_records)
            
            # 额外检查确保索引有效
            if start_index < 0:
                start_index = 0
            if end_index > len(self.all_records):
                end_index = len(self.all_records)
            if start_index >= end_index:
                # 如果范围无效，显示空结果
                self.display_query_results([])
                return
            
            # 获取当前页的记录
            current_records = self.all_records[start_index:end_index]
            
            # 显示记录
            self.display_query_results(current_records)
        except Exception as e:
            print(f"显示当前页数据时出错: {e}")
            import traceback
            traceback.print_exc()
            # 显示空结果而不是崩溃
            self.display_query_results([])
    
    def create_statistics_tab(self, tab_widget):
        """创建统计图表标签页"""
        stats_widget = QWidget()
        stats_layout = QVBoxLayout(stats_widget)
        
        # 统计条件组
        stats_group = QGroupBox("统计条件")
        stats_group.setStyleSheet("""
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
        
        stats_form = QFormLayout(stats_group)
        stats_form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        stats_form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)
        
        # 统计开始日期
        self.stats_start_date_edit = QDateEdit()
        self.stats_start_date_edit.setCalendarPopup(True)
        self.stats_start_date_edit.setDate(QDate.currentDate().addMonths(-3))
        self.stats_start_date_edit.setStyleSheet("""
            QDateEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
            }
        """)
        stats_form.addRow("开始日期:", self.stats_start_date_edit)
        
        # 统计结束日期
        self.stats_end_date_edit = QDateEdit()
        self.stats_end_date_edit.setCalendarPopup(True)
        self.stats_end_date_edit.setDate(QDate.currentDate())
        self.stats_end_date_edit.setStyleSheet("""
            QDateEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
            }
        """)
        stats_form.addRow("结束日期:", self.stats_end_date_edit)
        
        # 统计类型选择
        self.stats_type_combo = QComboBox()
        self.stats_type_combo.addItems(["按人员统计", "按工作类型统计", "按时间趋势统计"])
        self.stats_type_combo.setStyleSheet("""
            QComboBox {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
                min-width: 150px;
            }
        """)
        stats_form.addRow("统计类型:", self.stats_type_combo)
        
        # 时间粒度选择
        self.time_granularity_combo = QComboBox()
        self.time_granularity_combo.addItems(["按天", "按月", "按年"])
        self.time_granularity_combo.setStyleSheet("""
            QComboBox {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                font-size: 12px;
                min-width: 150px;
            }
        """)
        stats_form.addRow("时间粒度:", self.time_granularity_combo)
        
        stats_layout.addWidget(stats_group)
        
        # 统计按钮
        stats_button_layout = QHBoxLayout()
        stats_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        self.stats_button = QPushButton("生成统计图")
        self.stats_button.setFixedSize(100, 30)
        self.stats_button.setStyleSheet("""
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
        self.stats_button.clicked.connect(self.generate_statistics)
        stats_button_layout.addWidget(self.stats_button)
        
        stats_button_layout.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        stats_layout.addLayout(stats_button_layout)
        
        # 图表区域
        self.figure = plt.Figure(figsize=(10, 6), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        stats_layout.addWidget(self.canvas)
        
        tab_widget.addTab(stats_widget, "统计图表")
    
    def load_basic_data_for_query(self):
        """加载基础数据用于查询"""
        try:
            # 加载人员信息，只显示岗位为"装维"的人员
            personnel_data = self.json_handler.load_personnel_info()
            # 加载岗位信息
            posts_data = self.json_handler.load_post_info()
            
            # 查找装维岗位ID
            maintainer_post_id = None
            for post in posts_data:
                if post.get("name") == "装维":
                    maintainer_post_id = post.get("id")
                    break
            
            # 筛选岗位为"装维"的人员
            if maintainer_post_id:
                personnel_data = [p for p in personnel_data if p.get("post_id") == maintainer_post_id]
            
            self.query_person_combo.clear()
            self.query_person_combo.addItem("全部", None)
            for person in personnel_data:
                self.query_person_combo.addItem(person["name"], person)
            
            # 加载工作类型信息
            work_types_data = self.json_handler.load_work_types()
            self.query_work_type_combo.clear()
            self.query_work_type_combo.addItem("全部", None)
            for work_type in work_types_data:
                self.query_work_type_combo.addItem(work_type["name"], work_type)
        except Exception as e:
            QMessageBox.critical(self, "错误", f"加载基础数据失败: {str(e)}")
    
    def query_records(self):
        """查询记录 - 增强的异常处理"""
        """查询记录 - 增强的异常处理"""
        try:
            # 获取查询条件
            start_date = self.start_date_edit.date().toString("yyyy-MM-dd")
            end_date = self.end_date_edit.date().toString("yyyy-MM-dd")
            person_data = self.query_person_combo.currentData()
            work_type_data = self.query_work_type_combo.currentData()
            address = self.address_edit.text().strip()
            
            # 获取所有工作记录
            all_records = self.json_handler.load_work_records()
            
            # 筛选记录
            filtered_records = []
            for record in all_records:
                # 日期筛选 - 直接从下派时间或竣工时间提取日期
                try:
                    record_date_str = None
                    
                    # 优先使用下派时间提取日期
                    dispatch_time_str = record.get("dispatch_time", "")
                    if dispatch_time_str:
                        try:
                            # 尝试多种时间格式
                            if len(dispatch_time_str) == 10:  # 只有日期格式 "YYYY-MM-DD"
                                datetime.strptime(dispatch_time_str, "%Y-%m-%d")
                                record_date_str = dispatch_time_str
                            else:  # 完整时间格式
                                try:
                                    dispatch_dt = datetime.strptime(dispatch_time_str, "%Y-%m-%d %H:%M")
                                    record_date_str = dispatch_dt.strftime("%Y-%m-%d")
                                except ValueError:
                                    dispatch_dt = datetime.strptime(dispatch_time_str, "%Y-%m-%d %H:%M:%S")
                                    record_date_str = dispatch_dt.strftime("%Y-%m-%d")
                        except ValueError:
                            pass  # 下派时间格式不正确，继续尝试竣工时间
                    
                    # 如果下派时间无效，尝试使用竣工时间
                    if not record_date_str:
                        completion_time_str = record.get("completion_time", "")
                        if completion_time_str:
                            try:
                                # 尝试多种时间格式
                                if len(completion_time_str) == 10:  # 只有日期格式 "YYYY-MM-DD"
                                    datetime.strptime(completion_time_str, "%Y-%m-%d")
                                    record_date_str = completion_time_str
                                else:  # 完整时间格式
                                    try:
                                        completion_dt = datetime.strptime(completion_time_str, "%Y-%m-%d %H:%M")
                                        record_date_str = completion_dt.strftime("%Y-%m-%d")
                                    except ValueError:
                                        completion_dt = datetime.strptime(completion_time_str, "%Y-%m-%d %H:%M:%S")
                                        record_date_str = completion_dt.strftime("%Y-%m-%d")
                            except ValueError:
                                pass  # 竣工时间格式也不正确
                    
                    # 如果两个时间都无效，跳过这条记录
                    if not record_date_str:
                        continue
                    
                    # 日期处理增强：添加更完善的错误处理
                    try:
                        record_date = datetime.strptime(record_date_str, "%Y-%m-%d")
                    except ValueError as ve:
                        print(f"日期解析错误: {record_date_str}, 错误: {ve}")
                        # 使用当前日期作为默认值
                        record_date = datetime.now()
                    
                    # 修复：添加缺失的start_date_obj定义
                    start_date_obj = datetime.strptime(start_date, "%Y-%m-%d")
                    end_date_obj = datetime.strptime(end_date, "%Y-%m-%d")
                    
                    # 添加日期范围合理性检查
                    if start_date_obj > end_date_obj:
                        print(f"日期范围不合理: 开始日期晚于结束日期")
                        continue
                    
                    if not (start_date_obj <= record_date <= end_date_obj):
                        continue
                except ValueError as e:
                    # 如果日期格式不正确，跳过这条记录
                    print(f"日期格式错误，跳过记录: {str(e)}")
                    continue
                
                # 人员筛选 - 修复：使用maintainer_name进行匹配而不是maintainer_id
                if person_data and record.get("maintainer_name") != person_data["name"]:
                    continue
                
                # 工作类型筛选 - 修复：使用work_types_ids而不是work_type_id
                if work_type_data:
                    work_types_ids = record.get("work_types_ids", [])
                    if work_type_data["id"] not in work_types_ids:
                        continue
                
                # 报修地址筛选
                if address and address not in record.get("address", ""):
                    continue
                
                filtered_records.append(record)
            
            # 保存所有记录并初始化分页
            self.all_records = filtered_records
            self.current_page = 1
            self.calculate_total_pages()
            self.display_current_page()
            self.update_pagination_controls()
            
        except MemoryError as me:
            QMessageBox.critical(self, "内存错误", f"查询记录时内存不足: {str(me)}\n请尝试缩小查询范围或减少数据量")
        except Exception as e:
            error_msg = f"查询记录失败: {str(e)}"
            print(error_msg)
            print(f"错误类型: {type(e).__name__}")
            import traceback
            traceback.print_exc()
            QMessageBox.critical(self, "错误", error_msg)
            QMessageBox.critical(self, "错误", f"查询记录失败: {str(e)}")
    
    def reset_query_conditions(self):
        """重置查询条件"""
        # 重置日期条件为默认值（最近一个月）
        self.start_date_edit.setDate(QDate.currentDate().addMonths(-1))
        self.end_date_edit.setDate(QDate.currentDate())
        
        # 重置人员选择
        self.query_person_combo.setCurrentIndex(0)
        
        # 重置工作类型选择
        self.query_work_type_combo.setCurrentIndex(0)
        
        # 清空报修地址
        self.address_edit.clear()
        
        # 清空查询结果
        self.all_records = []
        self.current_page = 1
        self.total_pages = 1
        self.result_table.setRowCount(0)
        self.update_pagination_controls()
    
    def display_query_results(self, records):
        """显示查询结果"""
        try:
            # 清空表格
            self.result_table.setRowCount(0)
            
            # 设置列数和表头（将下派时间列改回日期）
            self.result_table.setColumnCount(13)
            self.result_table.setHorizontalHeaderLabels([
                "工作类型", "维修人员", "派单人", "客户名称", "业务号", "订单号", 
                "报修地址", "联系电话", "下派时间", "竣工时间", "维修状态", "维修项目", "数量"
            ])
            
            # 设置行数
            record_count = len(records) if records else 0
            self.result_table.setRowCount(record_count)
            
            # 填充数据（将下派时间字段改回日期字段）
            for row, record in enumerate(records or []):
                # 确保行索引不越界
                if row >= record_count:
                    break
                    
                # 工作类型
                work_types_names = record.get("work_types_names", [])
                work_type_text = ", ".join(work_types_names) if work_types_names else ""
                work_type_item = QTableWidgetItem(work_type_text)
                work_type_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 0, work_type_item)
                
                # 维修人员
                maintainer_name = record.get("maintainer_name", "")  # 修复：使用get方法避免KeyError
                person_item = QTableWidgetItem(maintainer_name)
                person_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 1, person_item)
                
                # 派单人
                dispatcher_name = QTableWidgetItem(record.get("dispatcher_name", ""))
                dispatcher_name.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 2, dispatcher_name)
                
                # 客户名称
                customer_name_item = QTableWidgetItem(record.get("customer_name", ""))
                customer_name_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 3, customer_name_item)
                
                # 业务号
                business_number_item = QTableWidgetItem(record.get("business_number", ""))
                business_number_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 4, business_number_item)
                
                # 订单号
                # 订单号
                order_number_value = record.get("order_number", "")
                # 确保订单号作为字符串处理，避免整数溢出
                order_number_item = QTableWidgetItem(str(order_number_value))
                order_number_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 5, order_number_item)
                
                # 报修地址
                address_item = QTableWidgetItem(record.get("address", ""))
                address_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 6, address_item)
                
                # 联系电话 - 修复：处理非数字内容避免溢出错误
                phone_value = record.get("phone", "")
                # 确保电话号码字段不会导致溢出
                if phone_value and len(str(phone_value)) > 20:
                    phone_value = str(phone_value)[:20] + "..."
                phone_item = QTableWidgetItem(str(phone_value))
                phone_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 7, phone_item)
                
                # 下派时间
                dispatch_time_item = QTableWidgetItem(record.get("dispatch_time", ""))
                dispatch_time_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 8, dispatch_time_item)
                
                # 竣工时间
                completion_time_item = QTableWidgetItem(record.get("completion_time", ""))
                completion_time_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 9, completion_time_item)
                
                # 维修状态
                repair_status_item = QTableWidgetItem(record.get("repair_status_name", ""))
                repair_status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 10, repair_status_item)
                
                # 维修项目
                repair_item_name = QTableWidgetItem(record.get("repair_item_name", ""))
                repair_item_name.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 11, repair_item_name)
                
                # 数量 - 修复：计算工作类型的数量
                quantity = len(work_types_names) if work_types_names else 0
                quantity_item = QTableWidgetItem(str(quantity))
                quantity_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.result_table.setItem(row, 12, quantity_item)
            
            # 调整列宽
            self.result_table.resizeColumnsToContents()
        except Exception as e:
            print(f"显示查询结果时出错: {e}")
            # 清空表格以防止显示错误数据
            self.result_table.setRowCount(0)
    
    def generate_statistics(self):
        """生成统计图表"""
        try:
            # 获取统计条件
            start_date = self.stats_start_date_edit.date().toString("yyyy-MM-dd")
            end_date = self.stats_end_date_edit.date().toString("yyyy-MM-dd")
            stats_type = self.stats_type_combo.currentIndex()
            
            # 获取所有工作记录
            all_records = self.json_handler.load_work_records()
            
            # 筛选记录
            filtered_records = []
            for record in all_records:
                # 日期筛选
                try:
                    # 处理空日期或无效日期的情况
                    record_date_str = record.get("date", "")
                    if not record_date_str:
                        # 如果日期为空，使用下派时间或竣工时间作为替代
                        dispatch_time_str = record.get("dispatch_time", "")
                        completion_time_str = record.get("completion_time", "")
                        
                        # 尝试从下派时间提取日期
                        if dispatch_time_str:
                            try:
                                # 尝试多种时间格式
                                if len(dispatch_time_str) == 10:  # 只有日期格式 "YYYY-MM-DD"
                                    datetime.strptime(dispatch_time_str, "%Y-%m-%d")
                                    record_date_str = dispatch_time_str
                                else:  # 完整时间格式
                                    try:
                                        dispatch_dt = datetime.strptime(dispatch_time_str, "%Y-%m-%d %H:%M")
                                        record_date_str = dispatch_dt.strftime("%Y-%m-%d")
                                    except ValueError:
                                        dispatch_dt = datetime.strptime(dispatch_time_str, "%Y-%m-%d %H:%M:%S")
                                        record_date_str = dispatch_dt.strftime("%Y-%m-%d")
                            except ValueError:
                                # 如果下派时间格式不正确，尝试从竣工时间提取
                                if completion_time_str:
                                    try:
                                        # 尝试多种时间格式
                                        if len(completion_time_str) == 10:  # 只有日期格式 "YYYY-MM-DD"
                                            datetime.strptime(completion_time_str, "%Y-%m-%d")
                                            record_date_str = completion_time_str
                                        else:  # 完整时间格式
                                            try:
                                                completion_dt = datetime.strptime(completion_time_str, "%Y-%m-%d %H:%M")
                                                record_date_str = completion_dt.strftime("%Y-%m-%d")
                                            except ValueError:
                                                completion_dt = datetime.strptime(completion_time_str, "%Y-%m-%d %H:%M:%S")
                                                record_date_str = completion_dt.strftime("%Y-%m-%d")
                                    except ValueError:
                                        # 如果都无效，跳过这条记录
                                        continue
                                else:
                                    # 如果都无效，跳过这条记录
                                    continue
                        else:
                            # 如果下派时间为空，尝试从竣工时间提取
                            if completion_time_str:
                                try:
                                    # 尝试多种时间格式
                                    if len(completion_time_str) == 10:  # 只有日期格式 "YYYY-MM-DD"
                                        datetime.strptime(completion_time_str, "%Y-%m-%d")
                                        record_date_str = completion_time_str
                                    else:  # 完整时间格式
                                        try:
                                            completion_dt = datetime.strptime(completion_time_str, "%Y-%m-%d %H:%M")
                                            record_date_str = completion_dt.strftime("%Y-%m-%d")
                                        except ValueError:
                                            completion_dt = datetime.strptime(completion_time_str, "%Y-%m-%d %H:%M:%S")
                                            record_date_str = completion_dt.strftime("%Y-%m-%d")
                                except ValueError:
                                    # 如果都无效，跳过这条记录
                                    continue
                            else:
                                # 如果都无效，跳过这条记录
                                continue
                    
                    # 日期处理增强：添加更完善的错误处理
                    try:
                        record_date = datetime.strptime(record_date_str, "%Y-%m-%d")
                    except ValueError as ve:
                        print(f"日期解析错误: {record_date_str}, 错误: {ve}")
                        # 使用当前日期作为默认值
                        record_date = datetime.now()
                    
                    # 修复：添加缺失的start_date_obj定义
                    start_date_obj = datetime.strptime(start_date, "%Y-%m-%d")
                    end_date_obj = datetime.strptime(end_date, "%Y-%m-%d")
                    
                    if not (start_date_obj <= record_date <= end_date_obj):
                        continue
                except ValueError as e:
                    # 如果日期格式不正确，跳过这条记录
                    print(f"日期格式错误，跳过记录: {str(e)}")
                    continue
                
                filtered_records.append(record)
            
            # 清空图表
            self.figure.clear()
            
            # 根据统计类型生成图表
            if stats_type == 0:  # 按人员统计
                self.generate_person_statistics(filtered_records)
            elif stats_type == 1:  # 按工作类型统计
                self.generate_work_type_statistics(filtered_records)
            elif stats_type == 2:  # 按时间趋势统计
                self.generate_trend_statistics(filtered_records)
            
            # 刷新图表
            self.canvas.draw()
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"生成统计图失败: {str(e)}")
    
    def generate_person_statistics(self, records):
        """生成按人员统计图表"""
        # 统计各人员的工作量
        person_stats = {}
        for record in records:
            person_name = record["maintainer_name"]  # 修复：使用maintainer_name而不是person_name
            # 修复：使用work_types_names的数量而不是不存在的quantity字段
            work_types_count = len(record.get("work_types_names", []))
            if person_name in person_stats:
                person_stats[person_name] += work_types_count
            else:
                person_stats[person_name] = work_types_count
        
        # 绘制柱状图
        ax = self.figure.add_subplot(111)
        persons = list(person_stats.keys())
        quantities = list(person_stats.values())
        
        bars = ax.bar(persons, quantities, color='#3498db')
        ax.set_title("按人员统计工作量", fontsize=16, pad=20)
        ax.set_xlabel("人员", fontsize=12)
        ax.set_ylabel("工作量", fontsize=12)
        
        # 在柱子上显示数值
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}', ha='center', va='bottom')
        
        # 旋转x轴标签
        plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
        plt.tight_layout()
    
    def generate_work_type_statistics(self, records):
        """生成按工作类型统计图表"""
        # 统计各工作类型的工作量
        work_type_stats = {}
        for record in records:
            # 修复：使用work_types_names而不是work_type_name
            work_types_names = record.get("work_types_names", [])
            for work_type_name in work_types_names:
                if work_type_name in work_type_stats:
                    work_type_stats[work_type_name] += 1  # 每个工作类型计数1
                else:
                    work_type_stats[work_type_name] = 1
        
        # 绘制饼图
        ax = self.figure.add_subplot(111)
        work_types = list(work_type_stats.keys())
        quantities = list(work_type_stats.values())
        
        # 生成颜色
        colors = plt.cm.Paired(range(len(work_types)))
        
        wedges, texts, autotexts = ax.pie(quantities, labels=work_types, autopct='%1.1f%%',
                                          startangle=90, colors=colors)
        ax.set_title("按工作类型统计工作量", fontsize=16, pad=20)
        
        # 调整标签字体大小和位置，避免重叠
        for text in texts:
            text.set_fontsize(10)
        for autotext in autotexts:
            autotext.set_fontsize(10)
            # 调整百分比标签的位置，使其更清晰可见
            autotext.set_color('white')
            autotext.set_weight('bold')
        
        # 如果工作类型较多，调整标签的径向位置以避免重叠
        if len(work_types) > 4:
            for autotext in autotexts:
                autotext.set_position((autotext.get_position()[0]*1.1, autotext.get_position()[1]*1.1))
    
    def generate_trend_statistics(self, records):
        """生成按时间趋势统计图表"""
        # 获取时间粒度
        granularity = self.time_granularity_combo.currentIndex()  # 0:按天, 1:按月, 2:按年
        
        # 按日期统计工作量
        date_stats = {}
        for record in records:
            # 修复：从dispatch_time或completion_time提取日期，而不是使用空的date字段
            date_str = None
            
            # 优先使用下派时间提取日期
            dispatch_time_str = record.get("dispatch_time", "")
            if dispatch_time_str:
                try:
                    # 尝试多种时间格式
                    if len(dispatch_time_str) == 10:  # 只有日期格式 "YYYY-MM-DD"
                        datetime.strptime(dispatch_time_str, "%Y-%m-%d")
                        date_str = dispatch_time_str
                    else:  # 完整时间格式
                        try:
                            dispatch_dt = datetime.strptime(dispatch_time_str, "%Y-%m-%d %H:%M")
                            date_str = dispatch_dt.strftime("%Y-%m-%d")
                        except ValueError:
                            dispatch_dt = datetime.strptime(dispatch_time_str, "%Y-%m-%d %H:%M:%S")
                            date_str = dispatch_dt.strftime("%Y-%m-%d")
                except ValueError:
                    pass  # 下派时间格式不正确，继续尝试竣工时间
            
            # 如果下派时间无效，尝试使用竣工时间
            if not date_str:
                completion_time_str = record.get("completion_time", "")
                if completion_time_str:
                    try:
                        # 尝试多种时间格式
                        if len(completion_time_str) == 10:  # 只有日期格式 "YYYY-MM-DD"
                            datetime.strptime(completion_time_str, "%Y-%m-%d")
                            date_str = completion_time_str
                        else:  # 完整时间格式
                            try:
                                completion_dt = datetime.strptime(completion_time_str, "%Y-%m-%d %H:%M")
                                date_str = completion_dt.strftime("%Y-%m-%d")
                            except ValueError:
                                completion_dt = datetime.strptime(completion_time_str, "%Y-%m-%d %H:%M:%S")
                                date_str = completion_dt.strftime("%Y-%m-%d")
                    except ValueError:
                        pass  # 竣工时间格式也不正确
            
            # 如果两个时间都无效，跳过这条记录
            if not date_str:
                continue
            
            record_date = datetime.strptime(date_str, "%Y-%m-%d")
            
            # 根据时间粒度调整日期键
            if granularity == 0:  # 按天
                date_key = date_str
            elif granularity == 1:  # 按月
                date_key = record_date.strftime("%Y-%m")
            elif granularity == 2:  # 按年
                date_key = record_date.strftime("%Y")
            
            # 修复：使用work_types_names的数量而不是quantity字段
            work_types_count = len(record.get("work_types_names", []))
            if date_key in date_stats:
                date_stats[date_key] += work_types_count
            else:
                date_stats[date_key] = work_types_count
        
        # 排序日期
        sorted_dates = sorted(date_stats.keys())
        quantities = [date_stats[date] for date in sorted_dates]
        
        # 绘制折线图
        ax = self.figure.add_subplot(111)
        
        # 根据时间粒度选择绘图方式
        if granularity == 0:  # 按天
            # 转换日期格式
            dates = [datetime.strptime(date, "%Y-%m-%d") for date in sorted_dates]
            ax.plot(dates, quantities, marker='o', linewidth=2, markersize=6, color='#27ae60')
            ax.set_xlabel("日期", fontsize=12)
            # 格式化x轴日期
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
            ax.xaxis.set_major_locator(mdates.WeekdayLocator(interval=1))
        elif granularity == 1:  # 按月
            # 对于月份，直接使用字符串标签
            ax.plot(range(len(sorted_dates)), quantities, marker='o', linewidth=2, markersize=6, color='#27ae60')
            ax.set_xlabel("月份", fontsize=12)
            # 设置x轴标签
            ax.set_xticks(range(len(sorted_dates)))
            ax.set_xticklabels(sorted_dates, rotation=45, ha="right")
        elif granularity == 2:  # 按年
            # 对于年份，直接使用字符串标签
            ax.plot(range(len(sorted_dates)), quantities, marker='o', linewidth=2, markersize=6, color='#27ae60')
            ax.set_xlabel("年份", fontsize=12)
            # 设置x轴标签
            ax.set_xticks(range(len(sorted_dates)))
            ax.set_xticklabels(sorted_dates, rotation=45, ha="right")
        
        # 设置标题和y轴标签
        if granularity == 0:
            ax.set_title("工作量时间趋势统计(按天)", fontsize=16, pad=20)
        elif granularity == 1:
            ax.set_title("工作量时间趋势统计(按月)", fontsize=16, pad=20)
        elif granularity == 2:
            ax.set_title("工作量时间趋势统计(按年)", fontsize=16, pad=20)
        ax.set_ylabel("工作量", fontsize=12)
        
        # 添加网格
        ax.grid(True, linestyle='--', alpha=0.7)
        plt.tight_layout()

if __name__ == '__main__':
    from PyQt6.QtWidgets import QApplication
    import sys
    
    app = QApplication(sys.argv)
    widget = DataQueryWidget()
    widget.show()
    sys.exit(app.exec())