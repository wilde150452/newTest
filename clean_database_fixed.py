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
        
        # 禁用外键检查
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        
        # 清空所有数据
        cursor.execute("DELETE FROM chapter")
        cursor.execute("DELETE FROM novel")
        cursor.execute("DELETE FROM read_record")
        cursor.execute("DELETE FROM collection")
        
        # 重新启用外键检查
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        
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
        novel_ids = []
        for novel in sample_novels:
            cursor.execute("""
                INSERT INTO novel (title, author, intro, category, read_count) 
                VALUES (%s, %s, %s, %s, %s)
            """, novel)
            novel_ids.append(cursor.lastrowid)
        
        connection.commit()
        
        # 插入章节
        sample_chapters = [
            (novel_ids[0], '风雪惊变', '话说天下大势，分久必合，合久必分。周末七国分争，并入于秦。及秦灭之后，楚、汉分争，又并入于汉。汉朝自高祖斩白蛇而起义，一统天下，后来光武中兴，传至献帝，遂分为三国。', 1),
            (novel_ids[0], '江南七怪', '江南七怪乃是柯镇恶、朱聪、韩宝驹、南希仁、张阿生、全金发、韩小莹七人。他们各怀绝技，在江南一带颇有名气。', 2),
            (novel_ids[0], '大漠风沙', '郭靖随母亲李萍流落大漠，在蒙古部落中成长。他天资愚钝，但为人忠厚，得到江南七怪的指点，习得一身武艺。', 3),
            
            (novel_ids[1], '风月无情', '李莫愁的师门恩怨，小龙女的初现。江湖中流传着古墓派的传说，那是一个与世隔绝的地方。', 1),
            (novel_ids[1], '故人之子', '杨过的身世之谜，郭靖黄蓉的收养之恩。杨过是杨康之子，这个秘密让他在桃花岛的生活并不平静。', 2),
            (novel_ids[1], '投师终南', '杨过拜师终南山，古墓派的秘密。终南山古墓派有着独特的武功和生活方式，杨过在这里开始了新的生活。', 3),
            
            (novel_ids[2], '天涯思君不可忘', '张三丰的回忆，武当山的传承。武当派作为武林正派的重要力量，有着悠久的历史。', 1),
            (novel_ids[2], '武当山顶松柏长', '张无忌的出生，冰火岛的奇遇。张翠山和殷素素在冰火岛生下了张无忌，这个孩子注定不平凡。', 2),
            (novel_ids[2], '宝刀百炼生玄光', '倚天剑与屠龙刀的传说，江湖的腥风血雨。这两把神兵利器在江湖中引起了无数纷争。', 3),
            
            (novel_ids[3], '小李飞刀', '李寻欢，人称小李飞刀，例不虚发。他的飞刀绝技在江湖中无人不知，无人不晓。', 1),
            (novel_ids[3], '多情剑客', '李寻欢虽然多情，但剑法无情。他的一生充满了传奇色彩，是江湖中的传奇人物。', 2),
            (novel_ids[3], '无情剑', '李寻欢的剑法快如闪电，狠如雷霆。他的无情剑法让敌人闻风丧胆。', 3),
            
            (novel_ids[4], '双骄出世', '小鱼儿与花无缺，一对双胞胎兄弟，却有着截然不同的命运。', 1),
            (novel_ids[4], '移花宫', '移花宫的两个弟子，小鱼儿和花无缺，在江湖中各自成长。', 2),
            (novel_ids[4], '兄弟相认', '小鱼儿与花无缺终于相认，兄弟联手闯荡江湖。', 3),
            
            (novel_ids[5], '白发魔女', '练霓裳，人称白发魔女，武功高强，性格孤傲。', 1),
            (novel_ids[5], '武当卓一航', '卓一航是武当派的弟子，为人正直，武艺高强。', 2),
            (novel_ids[5], '爱情悲剧', '练霓裳与卓一航的爱情故事，最终以悲剧收场。', 3)
        ]
        
        for chapter in sample_chapters:
            cursor.execute("""
                INSERT INTO chapter (novel_id, chapter_name, content, order_num) 
                VALUES (%s, %s, %s, %s)
            """, chapter)
        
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
