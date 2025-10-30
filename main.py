#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
装维人员工作量统计系统
程序入口文件
"""

import sys
import os
import traceback
import ctypes
from ctypes import wintypes
from PyQt6.QtWidgets import QMessageBox

# Windows API常量
CREATE_MUTEX_INITIAL_OWNER = 0x00000001
ERROR_ALREADY_EXISTS = 183

# 添加ui目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'ui'))

try:
    from PyQt6.QtWidgets import QApplication
    from ui.main_window import MainWindow
except ImportError as e:
    print(f"导入PyQt6模块失败: {e}")
    print("请确保已安装PyQt6库:")
    print("pip install PyQt6")
    sys.exit(1)
except Exception as e:
    print(f"导入模块时发生错误: {e}")
    traceback.print_exc()
    sys.exit(1)

def is_already_running():
    """
    使用Windows互斥体检测是否已有相同进程在运行
    返回True表示已有实例运行，False表示可以正常启动
    """
    # 定义Windows API函数
    kernel32 = ctypes.windll.kernel32
    
    # 创建全局唯一的互斥体名称（包含程序名称和GUID）
    mutex_name = "Global\\装维工作量统计系统_7A2F3D4E-1B5C-6F8G-9H0I-1J2K3L4M5N6O"
    
    # 创建互斥体
    mutex = kernel32.CreateMutexW(
        None,  # 默认安全属性
        CREATE_MUTEX_INITIAL_OWNER,  # 创建后立即拥有该互斥体
        mutex_name  # 互斥体名称
    )
    
    # 检查是否创建成功且互斥体已存在
    if kernel32.GetLastError() == ERROR_ALREADY_EXISTS:
        # 互斥体已存在，说明已有实例在运行
        if mutex:
            kernel32.CloseHandle(mutex)
        return True
    
    # 互斥体创建成功，说明是第一个实例
    return False

def main():
    """主函数"""
    print("装维人员工作量统计系统启动中...")
    
    # 检查是否已有相同进程在运行
    if is_already_running():
        print("程序已经运行，请勿重复启动")
        app = QApplication(sys.argv)  # 创建QApplication以显示消息框
        QMessageBox.information(None, "提示", "程序已经运行，请勿重复启动")
        return
    
    print("开始初始化应用程序...")
    
    try:
        # 创建应用程序实例
        app = QApplication(sys.argv)
        
        # 创建主窗口
        window = MainWindow()
        
        # 显示主窗口
        window.show()
        
        # 运行应用程序
        sys.exit(app.exec())
        
    except Exception as e:
        print(f"程序运行时发生错误: {e}")
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()