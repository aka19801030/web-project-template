#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主窗口界面模块
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QStackedWidget, QLabel, QFrame)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QFont

# 导入各个功能模块
from ui.data_entry_widget import DataEntryWidget
from ui.data_query_widget import DataQueryWidget
from ui.data_management_widget import DataManagementWidget
from ui.basic_data_widget import BasicDataWidget

class MainWindow(QMainWindow):
    """主窗口类"""
    
    def __init__(self):
        """初始化主窗口"""
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        """初始化UI界面"""
        # 设置窗口属性
        self.setWindowTitle('装维人员工作量统计系统')
        self.setGeometry(100, 100, 1200, 800)
        self.setMinimumSize(1000, 600)
        
        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建主布局
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # 创建左侧导航栏
        self.create_navigation_bar(main_layout)
        
        # 创建右侧内容区域
        self.create_content_area(main_layout)
        
        # 默认显示数据录入页面
        self.switch_to_page(0)
    
    def create_navigation_bar(self, layout):
        """创建左侧导航栏"""
        # 导航栏容器
        nav_container = QWidget()
        nav_container.setFixedWidth(200)
        nav_container.setStyleSheet("""
            QWidget {
                background-color: #2c3e50;
                border-right: 1px solid #34495e;
            }
        """)
        
        # 导航栏布局
        nav_layout = QVBoxLayout(nav_container)
        nav_layout.setContentsMargins(0, 20, 0, 20)
        nav_layout.setSpacing(5)
        nav_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        # 导航标题
        title_label = QLabel("装维工作量统计系统")
        title_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 16px;
                font-weight: bold;
                padding: 15px 10px;
                border-bottom: 1px solid #34495e;
                margin-bottom: 20px;
            }
        """)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        nav_layout.addWidget(title_label)
        
        # 导航按钮
        nav_buttons = [
            ("数据录入", "#3498db"),
            ("数据查询", "#2ecc71"),
            ("数据管理", "#f39c12"),
            ("基础数据维护", "#e74c3c")
        ]
        
        self.nav_buttons = []
        for i, (text, color) in enumerate(nav_buttons):
            button = QPushButton(text)
            button.setFixedHeight(50)
            button.setStyleSheet(f"""
                QPushButton {{
                    background-color: #34495e;
                    color: white;
                    font-size: 14px;
                    font-weight: bold;
                    border: none;
                    text-align: left;
                    padding-left: 20px;
                }}
                QPushButton:hover {{
                    background-color: {color};
                }}
                QPushButton:pressed {{
                    background-color: #1a252f;
                }}
            """)
            button.clicked.connect(lambda checked, index=i: self.switch_to_page(index))
            nav_layout.addWidget(button)
            self.nav_buttons.append(button)
        
        # 添加弹簧
        nav_layout.addStretch()
        
        layout.addWidget(nav_container)
    
    def create_content_area(self, layout):
        """创建右侧内容区域"""
        # 内容区域容器
        content_container = QWidget()
        content_container.setStyleSheet("""
            QWidget {
                background-color: #ecf0f1;
            }
        """)
        
        # 内容区域布局
        content_layout = QVBoxLayout(content_container)
        content_layout.setContentsMargins(0, 0, 0, 0)
        
        # 创建页面堆叠部件
        self.stacked_widget = QStackedWidget()
        content_layout.addWidget(self.stacked_widget)
        
        # 创建各个页面
        self.create_pages()
        
        layout.addWidget(content_container)
    
    def create_pages(self):
        """创建各个功能页面"""
        # 数据录入页面
        self.data_entry_page = DataEntryWidget()
        self.stacked_widget.addWidget(self.data_entry_page)
        
        # 数据查询页面
        self.data_query_page = DataQueryWidget()
        self.stacked_widget.addWidget(self.data_query_page)
        
        # 数据管理页面
        self.data_management_page = DataManagementWidget()
        self.stacked_widget.addWidget(self.data_management_page)
        
        # 基础数据维护页面
        self.basic_data_page = BasicDataWidget()
        self.stacked_widget.addWidget(self.basic_data_page)
    
    def switch_to_page(self, index):
        """切换到指定页面"""
        # 更新导航按钮样式
        for i, button in enumerate(self.nav_buttons):
            if i == index:
                button.setStyleSheet("""
                    QPushButton {
                        background-color: #3498db;
                        color: white;
                        font-size: 14px;
                        font-weight: bold;
                        border: none;
                        text-align: left;
                        padding-left: 20px;
                    }
                """)
            else:
                button.setStyleSheet("""
                    QPushButton {
                        background-color: #34495e;
                        color: white;
                        font-size: 14px;
                        font-weight: bold;
                        border: none;
                        text-align: left;
                        padding-left: 20px;
                    }
                    QPushButton:hover {
                        background-color: #3498db;
                    }
                    QPushButton:pressed {
                        background-color: #1a252f;
                    }
                """)
        
        # 切换页面
        self.stacked_widget.setCurrentIndex(index)

if __name__ == '__main__':
    from PyQt6.QtWidgets import QApplication
    import sys
    
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())