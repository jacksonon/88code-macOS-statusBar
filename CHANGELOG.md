# GGCode macOS 状态栏应用 - 更新说明

## 概述
已将原PackyCode应用完全迁移到88code.ai新接口，并重命名为GGCode。

## 主要修改内容

### 1. 接口迁移
- ✅ Base URL: `www.packycode.com` → `www.88code.ai`
- ✅ 订阅接口: `/admin-api/cc-admin/system/subscription/my`
- ✅ 模型统计接口: `/admin-api/cc-admin/user/model-stats`
- ✅ 控制台链接: `https://www.88code.ai/user-dashboard`

### 2. 数据结构适配
- ✅ 订阅信息从新接口获取（`currentCredits`, `creditLimit`, `isActive`）
- ✅ 今日花费从模型统计接口汇总（所有模型的`formatted.total`）
- ✅ 今日请求数从模型统计接口汇总（所有模型的`requests`）
- ✅ 余额显示使用`currentCredits`（剩余额度）

### 3. UI简化
- ✅ 移除账号类型选项（Shared/Private/Codex）
- ✅ 移除七日日均统计
- ✅ 移除标题格式选项
- ✅ 移除延迟监控菜单
- ✅ 标题仅显示：已用金额/总额（如：`0.5/165`）

### 4. 推广链接更新
- ✅ 新推广链接: `https://www.88code.ai/register?ref=3JQWCD`

### 5. 应用重命名
- ✅ 应用名: PackyCode → GGCode
- ✅ 配置目录: `~/.packycode` → `~/.ggcode`
- ✅ 类名: `PackycodeStatusApp` → `GGCodeStatusApp`
- ✅ 构建产物: `GGCode.app`

## 使用说明

### 本地运行
```bash
python3 main.py
```

### 构建应用
```bash
# 构建
bash build_app.sh

# 构建并打开
bash build_app.sh --open

# 清理后构建
bash build_app.sh --clean
```

### 配置Token
1. 启动应用后，点击状态栏图标
2. 选择"设置 Token..."
3. 输入您的88code.ai Token

## GitHub Actions自动构建

### 触发方式

**方式1: 推送Tag（推荐）**
```bash
# 创建并推送tag
git tag v1.0.0
git push origin v1.0.0

# 将自动构建并发布release
```

**方式2: 手动触发**
1. 进入GitHub仓库的Actions页面
2. 选择"Build GGCode macOS app"工作流
3. 点击"Run workflow"
4. 选择参数：
   - `publish`: 是否发布release（默认false）
   - `tag`: 自定义tag（可选）
   - `release_name`: Release标题（可选）
   - `prerelease`: 是否标记为预发布（默认false）
   - `draft`: 是否创建为草稿（默认false）

### 构建产物
- `GGCode-macOS.zip` - 应用压缩包
- `GGCode-macOS.zip.sha256` - SHA256校验文件

### 自动发布
当推送tag（如`v1.0.0`）时，workflow会自动：
1. 构建应用
2. 生成zip和sha256
3. 创建GitHub Release
4. 上传构建产物

## 配置迁移

如果您之前使用PackyCode，配置文件位于`~/.packycode/config.json`。

GGCode使用新的配置目录`~/.ggcode/config.json`，首次运行会自动创建。

您需要重新设置Token。

## 数据展示

### 菜单信息
- **状态**: 正常/无数据
- **每日**: 已用/限额/剩余
- **请求数**: 今日请求总数
- **周期**: 已用/限额/剩余
- **周期日期**: XX.XX - XX.XX (剩余X天)
- **余额**: 剩余额度
- **Token到期**: 到期时间

### 状态栏标题
显示格式：`已用/总额`
- 示例: `0.5/165` 表示已用0.5美元，总额165美元

### 进度圆环
- **每日进度**: 基于今日花费/每日限额（如有）
- **周期进度**: 基于周期已用/周期总额

## 故障排查

### 无法获取数据
1. 检查Token是否正确设置
2. 检查网络连接
3. 查看菜单中的错误提示

### 配置文件位置
- 新配置: `~/.ggcode/config.json`
- 旧配置: `~/.packycode/config.json`（已废弃）

### 日志查看
```bash
# macOS系统日志
log show --predicate 'process == "Python" OR process == "GGCode"' --last 5m
```

## 开发相关

### 技术栈
- Python 3.11+
- rumps (macOS菜单栏应用框架)
- requests (HTTP客户端)
- py2app (打包工具)

### 项目结构
```
.
├── main.py                 # 主程序
├── setup.py               # py2app配置
├── requirements.txt       # 依赖
├── build_app.sh          # 构建脚本
├── VERSION               # 版本号
├── assets/
│   └── icon.png         # 应用图标
└── .github/
    └── workflows/
        └── build-macos.yml  # GitHub Actions配置
```

### API接口
1. **订阅信息**: `GET /admin-api/cc-admin/system/subscription/my`
2. **模型统计**: `GET /admin-api/cc-admin/user/model-stats?startDate=...&endDate=...&period=daily`

## 许可证
继承原PackyCode项目许可证。
