# 应用启动文件
from app import create_app
import os

# 创建应用实例
app = create_app()

if __name__ == '__main__':
    # 开发环境配置
    debug_mode = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    
    print("武侠小说在线阅读平台启动中...")
    print(f"调试模式: {'开启' if debug_mode else '关闭'}")
    print("访问地址: http://localhost:5000")
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=debug_mode
    )
