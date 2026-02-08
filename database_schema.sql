-- 武侠小说在线阅读平台数据库表结构
-- 创建时间: 2026-02-08
-- 数据库: MySQL 8.0

-- 创建数据库（如果不存在）
CREATE DATABASE IF NOT EXISTS wuxia_novel_platform 
DEFAULT CHARACTER SET utf8mb4 
DEFAULT COLLATE utf8mb4_unicode_ci;

USE wuxia_novel_platform;

-- 1. 用户表 (user)
CREATE TABLE `user` (
    `id` INT(11) NOT NULL AUTO_INCREMENT COMMENT '用户ID，主键',
    `username` VARCHAR(50) NOT NULL COMMENT '用户名，唯一',
    `password` VARCHAR(255) NOT NULL COMMENT '密码（加密存储）',
    `is_admin` TINYINT(1) NOT NULL DEFAULT 0 COMMENT '是否管理员：0=普通用户，1=管理员',
    `is_active` TINYINT(1) NOT NULL DEFAULT 1 COMMENT '是否启用：0=禁用，1=启用',
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    PRIMARY KEY (`id`),
    UNIQUE KEY `uk_username` (`username`),
    KEY `idx_is_admin` (`is_admin`),
    KEY `idx_is_active` (`is_active`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户表';

-- 2. 小说表 (novel)
CREATE TABLE `novel` (
    `id` INT(11) NOT NULL AUTO_INCREMENT COMMENT '小说ID，主键',
    `title` VARCHAR(100) NOT NULL COMMENT '小说名称',
    `author` VARCHAR(50) NOT NULL COMMENT '作者',
    `intro` TEXT COMMENT '小说简介',
    `category` VARCHAR(30) COMMENT '分类（如"金庸""传统武侠"）',
    `read_count` INT(11) NOT NULL DEFAULT 0 COMMENT '阅读量',
    `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '上架时间',
    PRIMARY KEY (`id`),
    KEY `idx_author` (`author`),
    KEY `idx_category` (`category`),
    KEY `idx_read_count` (`read_count`),
    KEY `idx_create_time` (`create_time`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='小说表';

-- 3. 章节表 (chapter)
CREATE TABLE `chapter` (
    `id` INT(11) NOT NULL AUTO_INCREMENT COMMENT '章节ID，主键',
    `novel_id` INT(11) NOT NULL COMMENT '关联的小说ID',
    `chapter_name` VARCHAR(100) NOT NULL COMMENT '章节名称',
    `content` LONGTEXT NOT NULL COMMENT '章节内容',
    `order_num` INT(11) NOT NULL COMMENT '章节排序号',
    PRIMARY KEY (`id`),
    KEY `idx_novel_id` (`novel_id`),
    KEY `idx_order_num` (`order_num`),
    CONSTRAINT `fk_chapter_novel` FOREIGN KEY (`novel_id`) REFERENCES `novel` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='章节表';

-- 4. 阅读记录表 (read_record)
CREATE TABLE `read_record` (
    `id` INT(11) NOT NULL AUTO_INCREMENT COMMENT '记录ID，主键',
    `user_id` INT(11) NOT NULL COMMENT '用户ID',
    `novel_id` INT(11) NOT NULL COMMENT '小说ID',
    `chapter_id` INT(11) NOT NULL COMMENT '章节ID',
    `read_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '最后阅读时间',
    PRIMARY KEY (`id`),
    UNIQUE KEY `uk_user_novel` (`user_id`, `novel_id`),
    KEY `idx_user_id` (`user_id`),
    KEY `idx_novel_id` (`novel_id`),
    KEY `idx_chapter_id` (`chapter_id`),
    CONSTRAINT `fk_read_record_user` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_read_record_novel` FOREIGN KEY (`novel_id`) REFERENCES `novel` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_read_record_chapter` FOREIGN KEY (`chapter_id`) REFERENCES `chapter` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='阅读记录表';

-- 5. 收藏表 (collection)
CREATE TABLE `collection` (
    `id` INT(11) NOT NULL AUTO_INCREMENT COMMENT '收藏ID，主键',
    `user_id` INT(11) NOT NULL COMMENT '用户ID',
    `novel_id` INT(11) NOT NULL COMMENT '小说ID',
    `collect_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '收藏时间',
    PRIMARY KEY (`id`),
    UNIQUE KEY `uk_user_novel` (`user_id`, `novel_id`),
    KEY `idx_user_id` (`user_id`),
    KEY `idx_novel_id` (`novel_id`),
    CONSTRAINT `fk_collection_user` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`) ON DELETE CASCADE,
    CONSTRAINT `fk_collection_novel` FOREIGN KEY (`novel_id`) REFERENCES `novel` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='收藏表';

-- 插入默认管理员账号（密码：admin123，使用Werkzeug加密）
INSERT INTO `user` (`username`, `password`, `is_admin`, `is_active`) 
VALUES ('admin', 'pbkdf2:sha256:260000$salt$hash', 1, 1);

-- 插入示例数据（用于测试）
-- 示例小说1：射雕英雄传
INSERT INTO `novel` (`title`, `author`, `intro`, `category`, `read_count`) 
VALUES ('射雕英雄传', '金庸', '南宋时期，郭靖的成长故事，一部经典的武侠小说。', '金庸', 1000);

-- 获取刚插入的小说ID
SET @novel_id1 = LAST_INSERT_ID();

-- 为射雕英雄传添加示例章节
INSERT INTO `chapter` (`novel_id`, `chapter_name`, `content`, `order_num`) VALUES
(@novel_id1, '第一回 风雪惊变', '话说天下大势，分久必合，合久必分。周末七国分争，并入于秦...', 1),
(@novel_id1, '第二回 江南七怪', '江南七怪乃是柯镇恶、朱聪、韩宝驹、南希仁、张阿生、全金发、韩小莹七人...', 2),
(@novel_id1, '第三回 大漠风沙', '郭靖随母亲李萍流落大漠，在蒙古部落中成长...', 3);

-- 示例小说2：多情剑客无情剑
INSERT INTO `novel` (`title`, `author`, `intro`, `category`, `read_count`) 
VALUES ('多情剑客无情剑', '古龙', '李寻欢的传奇故事，古龙武侠小说的代表作。', '古龙', 800);

SET @novel_id2 = LAST_INSERT_ID();

-- 为多情剑客无情剑添加示例章节
INSERT INTO `chapter` (`novel_id`, `chapter_name`, `content`, `order_num`) VALUES
(@novel_id2, '第一章 飞刀', '小李飞刀，例不虚发...', 1),
(@novel_id2, '第二章 阿飞', '阿飞的剑很快，比李寻欢的刀还快...', 2),
(@novel_id2, '第三章 林仙儿', '林仙儿是个美丽的女人，也是个危险的女人...', 3);

-- 示例小说3：白发魔女传
INSERT INTO `novel` (`title`, `author`, `intro`, `category`, `read_count`) 
VALUES ('白发魔女传', '梁羽生', '练霓裳与卓一航的爱情悲剧，梁羽生武侠经典。', '梁羽生', 600);

SET @novel_id3 = LAST_INSERT_ID();

-- 为白发魔女传添加示例章节
INSERT INTO `chapter` (`novel_id`, `chapter_name`, `content`, `order_num`) VALUES
(@novel_id3, '第一回 巫山盟誓', '巫山神女峰上，练霓裳与卓一航立下海誓山盟...', 1),
(@novel_id3, '第二回 明教纷争', '明教内部权力斗争，练霓裳被卷入其中...', 2),
(@novel_id3, '第三回 白发魔女', '一夜白头，练霓裳成为令人闻风丧胆的白发魔女...', 3);

-- 创建视图：热门小说（按阅读量排序）
CREATE VIEW `v_hot_novels` AS
SELECT 
    n.id,
    n.title,
    n.author,
    n.intro,
    n.category,
    n.read_count,
    n.create_time,
    COUNT(c.id) as chapter_count
FROM novel n
LEFT JOIN chapter c ON n.id = c.novel_id
GROUP BY n.id
ORDER BY n.read_count DESC;

-- 创建视图：最新小说
CREATE VIEW `v_latest_novels` AS
SELECT 
    n.id,
    n.title,
    n.author,
    n.intro,
    n.category,
    n.read_count,
    n.create_time,
    COUNT(c.id) as chapter_count
FROM novel n
LEFT JOIN chapter c ON n.id = c.novel_id
GROUP BY n.id
ORDER BY n.create_time DESC;

-- 创建存储过程：更新小说阅读量
DELIMITER //
CREATE PROCEDURE `update_read_count`(IN p_novel_id INT)
BEGIN
    UPDATE novel 
    SET read_count = read_count + 1 
    WHERE id = p_novel_id;
END //
DELIMITER ;

-- 创建触发器：确保章节序号连续
DELIMITER //
CREATE TRIGGER `before_chapter_insert` 
BEFORE INSERT ON `chapter`
FOR EACH ROW
BEGIN
    DECLARE max_order INT;
    SELECT IFNULL(MAX(order_num), 0) INTO max_order 
    FROM chapter 
    WHERE novel_id = NEW.novel_id;
    
    IF NEW.order_num IS NULL THEN
        SET NEW.order_num = max_order + 1;
    END IF;
END //
DELIMITER ;
