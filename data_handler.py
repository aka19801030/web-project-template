#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据处理模块
负责所有JSON数据文件的读写操作
"""

import os
import json
import uuid
import shutil
import traceback
from datetime import datetime
from typing import List, Dict, Any

class JsonHandler:
    """JSON数据处理类"""
    
    def __init__(self, data_dir: str = "data"):
        """
        初始化数据处理器
        
        Args:
            data_dir: 数据文件目录路径
        """
        self.data_dir = data_dir
        self._ensure_data_dir()
        self._initialize_data_files()
    
    def _ensure_data_dir(self):
        """确保数据目录存在"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def _initialize_data_files(self):
        """初始化数据文件"""
        # 初始化工作记录文件
        work_records_file = os.path.join(self.data_dir, "work_records.json")
        if not os.path.exists(work_records_file):
            with open(work_records_file, 'w', encoding='utf-8') as f:
                json.dump([], f, ensure_ascii=False, indent=2)
        
        # 初始化工作类型文件
        work_types_file = os.path.join(self.data_dir, "work_types.json")
        if not os.path.exists(work_types_file):
            default_types = [
                {"id": 1, "name": "宽带安装", "create_time": self._get_current_time(), "modify_time": self._get_current_time()},
                {"id": 2, "name": "宽带移机", "create_time": self._get_current_time(), "modify_time": self._get_current_time()},
                {"id": 3, "name": "宽带维修", "create_time": self._get_current_time(), "modify_time": self._get_current_time()},
                {"id": 4, "name": "ITV安装", "create_time": self._get_current_time(), "modify_time": self._get_current_time()},
                {"id": 5, "name": "ITV维修", "create_time": self._get_current_time(), "modify_time": self._get_current_time()}
            ]
            with open(work_types_file, 'w', encoding='utf-8') as f:
                json.dump(default_types, f, ensure_ascii=False, indent=2)
        
        # 初始化人员信息文件
        personnel_file = os.path.join(self.data_dir, "personnel.json")
        if not os.path.exists(personnel_file):
            default_personnel = [
                {"id": 1, "name": "张三", "employee_id": "WX0001", "contact": "13800000000", "group": "assign", 
                 "create_time": self._get_current_time(), "modify_time": self._get_current_time()},
                {"id": 2, "name": "李四", "employee_id": "WX0002", "contact": "13800000001", "group": "repair", 
                 "create_time": self._get_current_time(), "modify_time": self._get_current_time()}
            ]
            with open(personnel_file, 'w', encoding='utf-8') as f:
                json.dump(default_personnel, f, ensure_ascii=False, indent=2)
        
        # 初始化修复情况文件
        repair_status_file = os.path.join(self.data_dir, "repair_status.json")
        if not os.path.exists(repair_status_file):
            default_status = [
                {"id": 1, "name": "已修复", "create_time": self._get_current_time(), "modify_time": self._get_current_time()},
                {"id": 2, "name": "未修复", "create_time": self._get_current_time(), "modify_time": self._get_current_time()},
                {"id": 3, "name": "无法修复", "create_time": self._get_current_time(), "modify_time": self._get_current_time()}
            ]
            with open(repair_status_file, 'w', encoding='utf-8') as f:
                json.dump(default_status, f, ensure_ascii=False, indent=2)
        
        # 初始化报修事项文件
        repair_items_file = os.path.join(self.data_dir, "repair_items.json")
        if not os.path.exists(repair_items_file):
            default_items = [
                {"id": 1, "name": "宽带故障", "create_time": self._get_current_time(), "modify_time": self._get_current_time()},
                {"id": 2, "name": "ITV故障", "create_time": self._get_current_time(), "modify_time": self._get_current_time()},
                {"id": 3, "name": "电话故障", "create_time": self._get_current_time(), "modify_time": self._get_current_time()}
            ]
            with open(repair_items_file, 'w', encoding='utf-8') as f:
                json.dump(default_items, f, ensure_ascii=False, indent=2)
        
        # 初始化配置文件
        config_file = os.path.join(self.data_dir, "config.json")
        if not os.path.exists(config_file):
            default_config = {
                "data_path": "data",
                "default_page_size": 10,
                "last_backup_time": ""
            }
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(default_config, f, ensure_ascii=False, indent=2)
        
        # 初始化区域信息文件
        districts_file = os.path.join(self.data_dir, "districts.json")
        if not os.path.exists(districts_file):
            default_districts = [
                {"id": "1", "name": "区域一"},
                {"id": "2", "name": "区域二"},
                {"id": "3", "name": "区域三"}
            ]
            with open(districts_file, 'w', encoding='utf-8') as f:
                json.dump(default_districts, f, ensure_ascii=False, indent=2)
        
        # 初始化岗位信息文件
        posts_file = os.path.join(self.data_dir, "posts.json")
        if not os.path.exists(posts_file):
            default_posts = [
                {"id": 1, "name": "维修岗位", "abbreviation": "WX", "create_time": self._get_current_time(), "modify_time": self._get_current_time()},
                {"id": 2, "name": "安装岗位", "abbreviation": "AZ", "create_time": self._get_current_time(), "modify_time": self._get_current_time()},
                {"id": 3, "name": "客服岗位", "abbreviation": "KF", "create_time": self._get_current_time(), "modify_time": self._get_current_time()}
            ]
            with open(posts_file, 'w', encoding='utf-8') as f:
                json.dump(default_posts, f, ensure_ascii=False, indent=2)
    
    def _get_current_time(self) -> str:
        """获取当前时间字符串"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def _read_json(self, file_path: str) -> Any:
        """
        读取JSON文件
        
        Args:
            file_path: 文件路径
            
        Returns:
            JSON数据
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError as e:
            print(f"JSON解析错误: {e}")
            return []
        except Exception as e:
            print(f"读取文件时发生错误: {e}")
            traceback.print_exc()
            return []
    
    def _write_json(self, file_path: str, data: Any) -> bool:
        """
        写入JSON文件
        
        Args:
            file_path: 文件路径
            data: 要写入的数据
            
        Returns:
            是否写入成功
        """
        try:
            # 创建临时文件
            temp_file = file_path + ".tmp"
            with open(temp_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            # 替换原文件
            shutil.move(temp_file, file_path)
            return True
        except Exception as e:
            print(f"写入文件时发生错误: {e}")
            traceback.print_exc()
            return False
    
    # 工作记录相关方法
    def get_work_records(self) -> List[Dict]:
        """获取所有工作记录"""
        file_path = os.path.join(self.data_dir, "work_records.json")
        return self._read_json(file_path)

    def load_work_records(self) -> List[Dict]:
        """加载所有工作记录"""
        return self.get_work_records()
    
    def save_work_record(self, record: Dict) -> bool:
        """
        保存工作记录
        
        Args:
            record: 工作记录数据
            
        Returns:
            是否保存成功
        """
        try:
            records = self.get_work_records()
            
            # 如果没有ID，则生成唯一ID
            if "id" not in record:
                record["id"] = str(uuid.uuid4())
            
            # 添加创建时间
            if "create_time" not in record:
                record["create_time"] = self._get_current_time()
            
            # 添加修改时间
            record["modify_time"] = self._get_current_time()
            
            # 检查是否是更新现有记录
            updated = False
            for i, r in enumerate(records):
                if r.get("id") == record.get("id"):
                    records[i] = record
                    updated = True
                    break
            
            # 如果是新记录，则添加到列表末尾
            if not updated:
                records.append(record)
            
            # 保存到文件
            file_path = os.path.join(self.data_dir, "work_records.json")
            return self._write_json(file_path, records)
            
        except Exception as e:
            print(f"保存工作记录时发生错误: {e}")
            traceback.print_exc()
            return False
    
    def delete_work_record(self, record_id: str) -> bool:
        """
        删除工作记录
        
        Args:
            record_id: 记录ID
            
        Returns:
            是否删除成功
        """
        try:
            records = self.get_work_records()
            records = [r for r in records if r.get("id") != record_id]
            
            file_path = os.path.join(self.data_dir, "work_records.json")
            return self._write_json(file_path, records)
            
        except Exception as e:
            print(f"删除工作记录时发生错误: {e}")
            traceback.print_exc()
            return False
    
    def clear_all_work_records(self) -> bool:
        """
        清除所有工作记录
        
        Returns:
            是否清除成功
        """
        try:
            file_path = os.path.join(self.data_dir, "work_records.json")
            return self._write_json(file_path, [])
            
        except Exception as e:
            print(f"清除所有工作记录时发生错误: {e}")
            traceback.print_exc()
            return False
    
    # 工作类型相关方法
    def get_work_types(self) -> List[Dict]:
        """获取所有工作类型"""
        file_path = os.path.join(self.data_dir, "work_types.json")
        return self._read_json(file_path)
    
    def load_work_types(self) -> List[Dict]:
        """加载工作类型"""
        return self.get_work_types()
    
    def save_work_type(self, work_type: Dict) -> bool:
        """
        保存工作类型
        
        Args:
            work_type: 工作类型数据
            
        Returns:
            是否保存成功
        """
        try:
            work_types = self.get_work_types()
            
            # 如果没有ID，则生成唯一ID
            if "id" not in work_type:
                # 生成新的ID
                max_id = max([wt.get("id", 0) for wt in work_types], default=0)
                work_type["id"] = max_id + 1
            
            # 添加创建时间
            if "create_time" not in work_type:
                work_type["create_time"] = self._get_current_time()
            
            # 添加修改时间
            work_type["modify_time"] = self._get_current_time()
            
            # 检查是否是更新现有记录
            updated = False
            for i, wt in enumerate(work_types):
                if wt.get("id") == work_type.get("id"):
                    work_types[i] = work_type
                    updated = True
                    break
            
            # 如果是新记录，则添加到列表末尾
            if not updated:
                work_types.append(work_type)
            
            # 保存到文件
            file_path = os.path.join(self.data_dir, "work_types.json")
            return self._write_json(file_path, work_types)
            
        except Exception as e:
            print(f"保存工作类型时发生错误: {e}")
            traceback.print_exc()
            return False
    
    def delete_work_type(self, work_type_id: int) -> bool:
        """
        删除工作类型
        
        Args:
            work_type_id: 工作类型ID
            
        Returns:
            是否删除成功
        """
        try:
            work_types = self.get_work_types()
            work_types = [wt for wt in work_types if wt.get("id") != work_type_id]
            
            file_path = os.path.join(self.data_dir, "work_types.json")
            return self._write_json(file_path, work_types)
            
        except Exception as e:
            print(f"删除工作类型时发生错误: {e}")
            traceback.print_exc()
            return False
    
    # 人员信息相关方法
    def get_personnel(self) -> List[Dict]:
        """获取所有人员信息"""
        file_path = os.path.join(self.data_dir, "personnel.json")
        return self._read_json(file_path)
    
    def load_personnel_info(self) -> List[Dict]:
        """加载人员信息"""
        return self.get_personnel()
    
    def save_personnel(self, person: Dict) -> bool:
        """
        保存人员信息
        
        Args:
            person: 人员信息数据
            
        Returns:
            是否保存成功
        """
        try:
            personnel = self.get_personnel()
            
            # 如果没有ID，则生成唯一ID
            if "id" not in person:
                # 生成新的ID
                max_id = max([p.get("id", 0) for p in personnel], default=0)
                person["id"] = max_id + 1
            
            # 添加创建时间
            if "create_time" not in person:
                person["create_time"] = self._get_current_time()
            
            # 添加修改时间
            person["modify_time"] = self._get_current_time()
            
            # 检查是否是更新现有记录
            updated = False
            for i, p in enumerate(personnel):
                if p.get("id") == person.get("id"):
                    personnel[i] = person
                    updated = True
                    break
            
            # 如果是新记录，则添加到列表末尾
            if not updated:
                personnel.append(person)
            
            # 保存到文件
            file_path = os.path.join(self.data_dir, "personnel.json")
            return self._write_json(file_path, personnel)
            
        except Exception as e:
            print(f"保存人员信息时发生错误: {e}")
            traceback.print_exc()
            return False
    
    def delete_personnel(self, person_id: int) -> bool:
        """
        删除人员信息
        
        Args:
            person_id: 人员ID
            
        Returns:
            是否删除成功
        """
        try:
            personnel = self.get_personnel()
            personnel = [p for p in personnel if p.get("id") != person_id]
            
            file_path = os.path.join(self.data_dir, "personnel.json")
            return self._write_json(file_path, personnel)
            
        except Exception as e:
            print(f"删除人员信息时发生错误: {e}")
            traceback.print_exc()
            return False
    
    # 修复情况相关方法
    def get_repair_status(self) -> List[Dict]:
        """获取所有修复情况"""
        file_path = os.path.join(self.data_dir, "repair_status.json")
        return self._read_json(file_path)
    
    def save_repair_status(self, status: Dict) -> bool:
        """
        保存修复情况
        
        Args:
            status: 修复情况数据
            
        Returns:
            是否保存成功
        """
        try:
            statuses = self.get_repair_status()
            
            # 如果没有ID，则生成唯一ID
            if "id" not in status:
                # 生成新的ID
                max_id = max([s.get("id", 0) for s in statuses], default=0)
                status["id"] = max_id + 1
            
            # 添加创建时间
            if "create_time" not in status:
                status["create_time"] = self._get_current_time()
            
            # 添加修改时间
            status["modify_time"] = self._get_current_time()
            
            # 检查是否是更新现有记录
            updated = False
            for i, s in enumerate(statuses):
                if s.get("id") == status.get("id"):
                    statuses[i] = status
                    updated = True
                    break
            
            # 如果是新记录，则添加到列表末尾
            if not updated:
                statuses.append(status)
            
            # 保存到文件
            file_path = os.path.join(self.data_dir, "repair_status.json")
            return self._write_json(file_path, statuses)
            
        except Exception as e:
            print(f"保存修复情况时发生错误: {e}")
            traceback.print_exc()
            return False
    
    def delete_repair_status(self, status_id: int) -> bool:
        """
        删除修复情况
        
        Args:
            status_id: 修复情况ID
            
        Returns:
            是否删除成功
        """
        try:
            statuses = self.get_repair_status()
            statuses = [s for s in statuses if s.get("id") != status_id]
            
            file_path = os.path.join(self.data_dir, "repair_status.json")
            return self._write_json(file_path, statuses)
            
        except Exception as e:
            print(f"删除修复情况时发生错误: {e}")
            traceback.print_exc()
            return False
    
    # 报修事项相关方法
    def get_repair_items(self) -> List[Dict]:
        """获取所有报修事项"""
        file_path = os.path.join(self.data_dir, "repair_items.json")
        return self._read_json(file_path)
    
    def save_repair_item(self, item: Dict) -> bool:
        """
        保存报修事项
        
        Args:
            item: 报修事项数据
            
        Returns:
            是否保存成功
        """
        try:
            items = self.get_repair_items()
            
            # 如果没有ID，则生成唯一ID
            if "id" not in item:
                # 生成新的ID
                max_id = max([i.get("id", 0) for i in items], default=0)
                item["id"] = max_id + 1
            
            # 添加创建时间
            if "create_time" not in item:
                item["create_time"] = self._get_current_time()
            
            # 添加修改时间
            item["modify_time"] = self._get_current_time()
            
            # 检查是否是更新现有记录
            updated = False
            for i, it in enumerate(items):
                if it.get("id") == item.get("id"):
                    items[i] = item
                    updated = True
                    break
            
            # 如果是新记录，则添加到列表末尾
            if not updated:
                items.append(item)
            
            # 保存到文件
            file_path = os.path.join(self.data_dir, "repair_items.json")
            return self._write_json(file_path, items)
            
        except Exception as e:
            print(f"保存报修事项时发生错误: {e}")
            traceback.print_exc()
            return False
    
    def delete_repair_item(self, item_id: int) -> bool:
        """
        删除报修事项
        
        Args:
            item_id: 报修事项ID
            
        Returns:
            是否删除成功
        """
        try:
            items = self.get_repair_items()
            items = [i for i in items if i.get("id") != item_id]
            
            file_path = os.path.join(self.data_dir, "repair_items.json")
            return self._write_json(file_path, items)
            
        except Exception as e:
            print(f"删除报修事项时发生错误: {e}")
            traceback.print_exc()
            return False
    
    # 配置相关方法
    def get_config(self) -> Dict:
        """获取系统配置"""
        file_path = os.path.join(self.data_dir, "config.json")
        config = self._read_json(file_path)
        if not config:
            # 返回默认配置
            return {
                "data_path": "data",
                "default_page_size": 10,
                "last_backup_time": ""
            }
        return config
    
    def save_config(self, config: Dict) -> bool:
        """
        保存系统配置
        
        Args:
            config: 配置数据
            
        Returns:
            是否保存成功
        """
        try:
            file_path = os.path.join(self.data_dir, "config.json")
            return self._write_json(file_path, config)
        except Exception as e:
            print(f"保存配置时发生错误: {e}")
            traceback.print_exc()
            return False
    
    # 岗位信息相关方法
    def save_post(self, post: Dict) -> bool:
        """
        保存岗位信息
        
        Args:
            post: 岗位信息数据
            
        Returns:
            是否保存成功
        """
        try:
            posts = self.load_post_info()
            
            # 如果没有ID，则生成唯一ID
            if "id" not in post:
                # 生成新的ID
                max_id = max([d.get("id", 0) for d in posts], default=0)
                post["id"] = max_id + 1
            
            # 添加创建时间
            if "create_time" not in post:
                post["create_time"] = self._get_current_time()
            
            # 添加修改时间
            post["modify_time"] = self._get_current_time()
            
            # 检查是否是更新现有记录
            updated = False
            for i, d in enumerate(posts):
                if d.get("id") == post.get("id"):
                    posts[i] = post
                    updated = True
                    break
            
            # 如果是新记录，则添加到列表末尾
            if not updated:
                posts.append(post)
            
            # 保存到文件
            file_path = os.path.join(self.data_dir, "posts.json")
            return self._write_json(file_path, posts)
            
        except Exception as e:
            print(f"保存岗位信息时发生错误: {e}")
            traceback.print_exc()
            return False

    def delete_post(self, post_id: int) -> bool:
        """
        删除岗位信息
        
        Args:
            post_id: 岗位ID
            
        Returns:
            是否删除成功
        """
        try:
            posts = self.load_post_info()
            posts = [d for d in posts if d.get("id") != post_id]
            
            file_path = os.path.join(self.data_dir, "posts.json")
            return self._write_json(file_path, posts)
            
        except Exception as e:
            print(f"删除岗位信息时发生错误: {e}")
            traceback.print_exc()
            return False

    def load_post_info(self) -> List[Dict]:
        """加载岗位信息"""
        file_path = os.path.join(self.data_dir, "posts.json")
        return self._read_json(file_path)
    
    def save_post_info(self, post_data: List[Dict]) -> bool:
        """
        保存岗位信息
        
        Args:
            post_data: 岗位信息数据列表
            
        Returns:
            是否保存成功
        """
        try:
            file_path = os.path.join(self.data_dir, "posts.json")
            return self._write_json(file_path, post_data)
        except Exception as e:
            print(f"保存岗位信息时发生错误: {e}")
            traceback.print_exc()
            return False
    
    def save_district(self, district: Dict) -> bool:
        """
        保存区域信息
        
        Args:
            district: 区域信息数据
            
        Returns:
            是否保存成功
        """
        try:
            districts = self.load_district_info()
            
            # 如果没有ID，则生成唯一ID
            if "id" not in district:
                # 生成新的ID
                max_id = max([d.get("id", 0) for d in districts], default=0)
                district["id"] = max_id + 1
            
            # 添加创建时间
            if "create_time" not in district:
                district["create_time"] = self._get_current_time()
            
            # 添加修改时间
            district["modify_time"] = self._get_current_time()
            
            # 检查是否是更新现有记录
            updated = False
            for i, d in enumerate(districts):
                if d.get("id") == district.get("id"):
                    districts[i] = district
                    updated = True
                    break
            
            # 如果是新记录，则添加到列表末尾
            if not updated:
                districts.append(district)
            
            # 保存到文件
            file_path = os.path.join(self.data_dir, "districts.json")
            return self._write_json(file_path, districts)
            
        except Exception as e:
            print(f"保存区域信息时发生错误: {e}")
            traceback.print_exc()
            return False
    
    def delete_district(self, district_id: int) -> bool:
        """
        删除区域信息
        
        Args:
            district_id: 区域ID
            
        Returns:
            是否删除成功
        """
        try:
            districts = self.load_district_info()
            districts = [d for d in districts if d.get("id") != district_id]
            
            file_path = os.path.join(self.data_dir, "districts.json")
            return self._write_json(file_path, districts)
            
        except Exception as e:
            print(f"删除区域信息时发生错误: {e}")
            traceback.print_exc()
            return False
    
    def load_district_info(self) -> List[Dict]:
        """加载区域信息"""
        file_path = os.path.join(self.data_dir, "districts.json")
        return self._read_json(file_path)
    
    def save_district_info(self, district_data: List[Dict]) -> bool:
        """
        保存区域信息
        
        Args:
            district_data: 区域信息数据列表
            
        Returns:
            是否保存成功
        """
        try:
            file_path = os.path.join(self.data_dir, "districts.json")
            return self._write_json(file_path, district_data)
        except Exception as e:
            print(f"保存区域信息时发生错误: {e}")
            traceback.print_exc()
            return False

# 全局数据处理器实例
data_handler = JsonHandler()