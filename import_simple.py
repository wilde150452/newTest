#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pymysql
import os

# 数据库连接配置
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'xyk150452',
    'database': 'wuxia_novel_platform',
    'charset': 'utf8mb4'
}

# 简化的SQL语句
sql_statements = [
    # 用户表
    """
    CREATE TABLE IF NOT EXISTS `user` (
        `id` INT(11) NOT NULL AUTO_INCREMENT COMMENT '用户ID，主键',
        `username` VARCHAR(50) NOT NULL COMMENT '用户名，唯一',
        `password` VARCHAR(255) NOT NULL COMMENT '密码（加密存储）',
        `is_admin` TINYINT(1) NOT NULL DEFAULT 0 COMMENT '是否管理员：0=普通用户，1=管理员',
        `is_active` TINYINT(1) NOT NULL DEFAULT 1 COMMENT '是否启用：0=禁用，1=启用',
        `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
        PRIMARY KEY (`id`),
        UNIQUE KEY `uk_username` (`username`)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户表'
    """,
    
    # 小说表
    """
    CREATE TABLE IF NOT EXISTS `novel` (
        `id` INT(11) NOT NULL AUTO_INCREMENT COMMENT '小说ID，主键',
        `title` VARCHAR(100) NOT NULL COMMENT '小说名称',
        `author` VARCHAR(50) NOT NULL COMMENT '作者',
        `intro` TEXT COMMENT '小说简介',
        `category` VARCHAR(30) COMMENT '分类（如"金庸""传统武侠"）',
        `read_count` INT(11) NOT NULL DEFAULT 0 COMMENT '阅读量',
        `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '上架时间',
        PRIMARY KEY (`id`)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='小说表'
    """,
    
    # 章节表
    """
    CREATE TABLE IF NOT EXISTS `chapter` (
        `id` INT(11) NOT NULL AUTO_INCREMENT COMMENT '章节ID，主键',
        `novel_id` INT(11) NOT NULL COMMENT '关联的小说ID',
        `chapter_name` VARCHAR(100) NOT NULL COMMENT '章节名称',
        `content` LONGTEXT NOT NULL COMMENT '章节内容',
        `order_num` INT(11) NOT NULL COMMENT '章节排序号',
        PRIMARY KEY (`id`),
        KEY `idx_novel_id` (`novel_id`),
        KEY `idx_order_num` (`order_num`),
        CONSTRAINT `fk_chapter_novel` FOREIGN KEY (`novel_id`) REFERENCES `novel` (`id`) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='章节表'
    """,
    
    # 阅读记录表
    """
    CREATE TABLE IF NOT EXISTS `read_record` (
        `id` INT(11) NOT NULL AUTO_INCREMENT COMMENT '记录ID，主键',
        `user_id` INT(11) NOT NULL COMMENT '用户ID',
        `novel_id` INT(11) NOT NULL COMMENT '小说ID',
        `chapter_id` INT(11) NOT NULL COMMENT '章节ID',
        `read_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '最后阅读时间',
        PRIMARY KEY (`id`),
        UNIQUE KEY `uk_user_novel` (`user_id`, `novel_id`),
        CONSTRAINT `fk_read_record_user` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`) ON DELETE CASCADE,
        CONSTRAINT `fk_read_record_novel` FOREIGN KEY (`novel_id`) REFERENCES `novel` (`id`) ON DELETE CASCADE,
        CONSTRAINT `fk_read_record_chapter` FOREIGN KEY (`chapter_id`) REFERENCES `chapter` (`id`) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='阅读记录表'
    """,
    
    # 收藏表
    """
    CREATE TABLE IF NOT EXISTS `collection` (
        `id` INT(11) NOT NULL AUTO_INCREMENT COMMENT '收藏ID，主键',
        `user_id` INT(11) NOT NULL COMMENT '用户ID',
        `novel_id` INT(11) NOT NULL COMMENT '小说ID',
        `collect_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '收藏时间',
        PRIMARY KEY (`id`),
        UNIQUE KEY `uk_user_novel` (`user_id`, `novel_id`),
        CONSTRAINT `fk_collection_user` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`) ON DELETE CASCADE,
        CONSTRAINT `fk_collection_novel` FOREIGN KEY (`novel_id`) REFERENCES `novel` (`id`) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='收藏表'
    """
]

try:
    # 连接数据库
    connection = pymysql.connect(**config)
    cursor = connection.cursor()
    
    # 执行SQL语句
    for i, statement in enumerate(sql_statements):
        print(f"正在创建表 {i+1}/5...")
        try:
            cursor.execute(statement)
            connection.commit()
            print(f"表 {i+1} 创建成功")
        except pymysql.Error as e:
            print(f"创建表 {i+1} 时出错: {e}")
            connection.rollback()
    
    print("\n数据库表创建完成！")
    
    # 检查表是否创建成功
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    print(f"成功创建 {len(tables)} 个表:")
    for table in tables:
        print(f"  - {table[0]}")
    
    # 插入默认管理员账号
    print("\n正在插入默认管理员账号...")
    from werkzeug.security import generate_password_hash
    admin_password = generate_password_hash('admin123')
    
    cursor.execute("""
        INSERT IGNORE INTO `user` (`username`, `password`, `is_admin`, `is_active`) 
        VALUES ('admin', %s, 1, 1)
    """, (admin_password,))
    connection.commit()
    print("默认管理员账号插入成功 (admin/admin123)")
    
    cursor.close()
    connection.close()
    
except Exception as e:
    print(f"操作出错: {e}")
