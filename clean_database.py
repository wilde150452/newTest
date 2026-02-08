#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pymysql

# 数据库连接配置
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'xyk150452',
    'database': 'wuxia_novel_platform',
    'charset': 'utf8mb4'
}

def clean_database():
    """清理数据库中的乱码数据"""
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        print("正在清理数据库中的乱码数据...")
        
        # 清空所有数据，重新导入干净的示例数据
        cursor.execute("DELETE FROM chapter")
        cursor.execute("DELETE FROM novel")
        cursor.execute("DELETE FROM read_record")
        cursor.execute("DELETE FROM collection")
        
        # 插入干净的示例数据
        sample_novels = [
            ('射雕英雄传', '金庸', '南宋时期，郭靖的成长故事，一部经典的武侠小说。', '金庸', 1000),
            ('神雕侠侣', '金庸', '杨过与小龙女的爱情故事，感人至深。', '金庸', 800),
            ('倚天屠龙记', '金庸', '张无忌的江湖历险，明教与六大门派的恩怨情仇。', '金庸', 900),
            ('多情剑客无情剑', '古龙', '李寻欢的传奇故事，古龙武侠小说的代表作。', '古龙', 600),
            ('绝代双骄', '古龙', '小鱼儿与花无缺的双胞胎兄弟传奇。', '古龙', 500),
            ('白发魔女传', '梁羽生', '练霓裳与卓一航的爱情悲剧，梁羽生武侠经典。', '梁羽生', 400)
        ]
        
        print("正在插入干净的示例数据...")
        for novel in sample_novels:
            cursor.execute("""
                INSERT INTO novel (title, author, intro, category, read_count) 
                VALUES (%s, %s, %s, %s, %s)
            """, novel)
        
        connection.commit()
        
        # 获取插入的小说ID并添加章节
        cursor.execute("SELECT id, title FROM novel ORDER BY id")
        novels = cursor.fetchall()
        
        sample_chapters = {
            1: [  # 射雕英雄传
                ('风雪惊变', '话说天下大势，分久必合，合久必分。周末七国分争，并入于秦。及秦灭之后，楚、汉分争，又并入于汉。汉朝自高祖斩白蛇而起义，一统天下，后来光武中兴，传至献帝，遂分为三国。', 1),
                ('江南七怪', '江南七怪乃是柯镇恶、朱聪、韩宝驹、南希仁、张阿生、全金发、韩小莹七人。他们各怀绝技，在江南一带颇有名气。', 2),
                ('大漠风沙', '郭靖随母亲李萍流落大漠，在蒙古部落中成长。他天资愚钝，但为人忠厚，得到江南七怪的指点，习得一身武艺。', 3)
            ],
            2: [  # 神雕侠侣
                ('风月无情', '李莫愁的师门恩怨，小龙女的初现。江湖中流传着古墓派的传说，那是一个与世隔绝的地方。', 1),
                ('故人之子', '杨过的身世之谜，郭靖黄蓉的收养之恩。杨过是杨康之子，这个秘密让他在桃花岛的生活并不平静。', 2),
                ('投师终南', '杨过拜师终南山，古墓派的秘密。终南山古墓派有着独特的武功和生活方式，杨过在这里开始了新的生活。', 3)
            ],
            3: [  # 倚天屠龙记
                ('天涯思君不可忘', '张三丰的回忆，武当山的传承。武当派作为武林正派的重要力量，有着悠久的历史。', 1),
                ('武当山顶松柏长', '张无忌的出生，冰火岛的奇遇。张翠山和殷素素在冰火岛生下了张无忌，这个孩子注定不平凡。', 2),
                ('宝刀百炼生玄光', '倚天剑与屠龙刀的传说，江湖的腥风血雨。这两把神兵利器在江湖中引起了无数纷争。', 3)
            ]
        }
        
        for novel_id, chapters in sample_chapters.items():
            for chapter in chapters:
                cursor.execute("""
                    INSERT INTO chapter (novel_id, chapter_name, content, order_num) 
                    VALUES (%s, %s, %s, %s)
                """, (novel_id, chapter[0], chapter[1], chapter[2]))
        
        connection.commit()
        
        # 检查结果
        cursor.execute("SELECT COUNT(*) FROM novel")
        novel_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM chapter")
        chapter_count = cursor.fetchone()[0]
        
        print(f"清理完成！数据库中有 {novel_count} 本小说，{chapter_count} 个章节")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"清理过程中出错: {e}")

if __name__ == '__main__':
    clean_database()
