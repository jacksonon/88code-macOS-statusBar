#!/usr/bin/env python3
"""测试 token 设置功能"""

import sys
import rumps

def test_window():
    """测试 rumps.Window 是否正常工作"""
    print("创建测试窗口...")
    try:
        win = rumps.Window(
            title="测试窗口",
            message="这是一个测试消息，请输入一些文本：",
            default_text="默认文本",
            ok="确定",
            cancel="取消",
        )
        print("窗口创建成功")
        print("准备显示窗口（这会阻塞直到用户关闭窗口）...")
        # 注意：在非GUI应用中运行可能会失败
        # res = win.run()
        # print(f"用户点击了: {res.clicked}")
        # print(f"用户输入: {res.text}")
    except Exception as e:
        print(f"错误: {type(e).__name__}: {e}")
        return False
    return True

if __name__ == "__main__":
    print("测试 rumps.Window 功能")
    print("-" * 50)
    success = test_window()
    if success:
        print("\n✓ 基础测试通过")
        print("\n注意：实际的 .run() 调用需要在 rumps.App 上下文中执行")
        print("如果在 .app 中仍然无法弹出窗口，可能是以下原因：")
        print("1. 应用没有获得辅助功能权限")
        print("2. macOS 安全设置阻止了弹窗")
        print("3. 应用正在后台运行，需要切换到前台")
    else:
        print("\n✗ 测试失败")
        sys.exit(1)
