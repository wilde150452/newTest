#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pymysql
from werkzeug.security import generate_password_hash

# 数据库连接配置
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'xyk150452',
    'database': 'wuxia_novel_platform',
    'charset': 'utf8mb4'
}

try:
    # 连接数据库
    connection = pymysql.connect(**config)
    cursor = connection.cursor()
    
    # 插入示例小说数据
    novels_data = [
        ('射雕英雄传', '金庸', '南宋时期，郭靖的成长故事，一部经典的武侠小说。', '金庸', 1000),
        ('神雕侠侣', '金庸', '杨过与小龙女的爱情故事，感人至深。', '金庸', 800),
        ('倚天屠龙记', '金庸', '张无忌的江湖历险，明教与六大门派的恩怨情仇。', '金庸', 900),
        ('多情剑客无情剑', '古龙', '李寻欢的传奇故事，古龙武侠小说的代表作。', '古龙', 600),
        ('绝代双骄', '古龙', '小鱼儿与花无缺的双胞胎兄弟传奇。', '古龙', 500),
        ('白发魔女传', '梁羽生', '练霓裳与卓一航的爱情悲剧，梁羽生武侠经典。', '梁羽生', 400),
        ('七剑下天山', '梁羽生', '天山七剑的江湖传奇。', '梁羽生', 300)
    ]
    
    print("正在插入小说数据...")
    for novel in novels_data:
        cursor.execute("""
            INSERT IGNORE INTO `novel` (`title`, `author`, `intro`, `category`, `read_count`) 
            VALUES (%s, %s, %s, %s, %s)
        """, novel)
    
    connection.commit()
    
    # 获取插入的小说ID
    cursor.execute("SELECT id, title FROM novel ORDER BY id")
    novels = cursor.fetchall()
    
    # 为每本小说添加示例章节
    chapters_data = {
        1: [  # 射雕英雄传
            ('风雪惊变', '话说天下大势，分久必合，合久必分。周末七国分争，并入于秦...', 1),
            ('江南七怪', '江南七怪乃是柯镇恶、朱聪、韩宝驹、南希仁、张阿生、全金发、韩小莹七人...', 2),
            ('大漠风沙', '郭靖随母亲李萍流落大漠，在蒙古部落中成长...', 3)
        ],
        2: [  # 神雕侠侣
            ('风月无情', '李莫愁的师门恩怨，小龙女的初现...', 1),
            ('故人之子', '杨过的身世之谜，郭靖黄蓉的收养之恩...', 2),
            ('投师终南', '杨过拜师终南山，古墓派的秘密...', 3)
        ],
        3: [  # 倚天屠龙记
            ('天涯思君不可忘', '张三丰的回忆，武当山的传承...', 1),
            ('武当山顶松柏长', '张无忌的出生，冰火岛的奇遇...', 2),
            ('宝刀百炼生玄光', '倚天剑与屠龙刀的传说，江湖的腥风血雨...', 3)
        ]
    }
    
    print("正在插入章节数据...")
    for novel_id, chapters in chapters_data.items():
        for chapter in chapters:
            cursor.execute("""
                INSERT INTO `chapter` (`novel_id`, `chapter_name`, `content`, `order_num`) 
                VALUES (%s, %s, %s, %s)
            """, (novel_id, chapter[0], chapter[1], chapter[2]))
    
    connection.commit()
    
    print("示例数据插入完成！")
    
    # 检查数据
    cursor.execute("SELECT COUNT(*) FROM novel")
    novel_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM chapter")
    chapter_count = cursor.fetchone()[0]
    
    print(f"数据库中共有 {novel_count} 本小说，{chapter_count} 个章节")
    
    cursor.close()
    connection.close()
    
except Exception as e:
    print(f"操作出错: {e}")
