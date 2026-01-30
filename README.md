# 微信封面工具包

```
 __      __        .__          __
/  \    /  \  ____ |  |   ____ |  | __
\   \/\/   /_/ __ \|  |  /  _ \|  |/ /
 \        / \  ___/|  |_(  <_> )    <
  \__/\  /   \___  >____/\____/|__|_ \
       \/        \/                 \/
   ____
  / ___|_____   _____ _ __
 | |   / _ \ \ / / _ \ '__|
 | |__| (_) \ V /  __/ |
  \____\___/ \_/ \___|_|

  _____           _ _    _ _
 |_   _|__   ___ | | | _(_) |_
   | |/ _ \ / _ \| | |/ / | __|
   | | (_) | (_) | |   <| | |_
   |_|\___/ \___/|_|_|\_\_|\__|
```

## 📖 简介

微信封面工具包是一套用于处理微信红包封面和朋友圈封面图片的 Python 工具集。提供图片裁剪、压缩、验证等功能，帮助你快速制作符合微信规范的封面图片。

## ✨ 功能特性

### 🖼️ 图片处理工具

- **copyright_lawyer.py** - 微信红包封面版权检查工具
  - 验证图片是否符合微信红包封面尺寸规范
  - 检查图片文件大小是否在允许范围内
  - 支持批量检查多张图片

- **image_shrinker.py** - 图片智能压缩工具
  - 在保持图片质量的前提下压缩文件大小
  - 支持自定义目标文件大小
  - 自动调整压缩参数以达到最佳效果

- **prompt_master.py** - AI 提示词生成助手
  - 为 AI 图片生成工具提供优化的提示词
  - 支持多种风格和场景的提示词模板
  - 帮助生成更符合微信封面规范的图片

## 🚀 快速开始

### 1. 安装

运行安装脚本自动配置环境：

```bash
./install.sh
```

安装脚本会自动：
- 检查 Python 3 环境
- 创建虚拟环境
- 安装所需依赖包

### 2. 激活虚拟环境

**macOS / Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
source venv/Scripts/activate
```

### 3. 使用工具

#### 检查图片规格
```bash
python scripts/copyright_lawyer.py image.jpg
```

#### 压缩图片
```bash
python scripts/image_shrinker.py image.jpg --target-size 100
```

#### 生成 AI 提示词
```bash
python scripts/prompt_master.py
```

### 4. 退出虚拟环境

```bash
deactivate
```

## 📋 系统要求

- Python 3.8 或更高版本
- Pillow >= 10.0.0

## 🎯 微信封面规范

### 红包封面
- **尺寸要求**: 957 × 1278 像素
- **文件大小**: ≤ 300KB
- **格式**: JPG / PNG

### 朋友圈封面
- **尺寸要求**: 1280 × 1184 像素
- **文件大小**: ≤ 500KB
- **格式**: JPG / PNG

## 🔧 Skill 模式

本项目同时作为 FlowithOS 的 Skill 模块存在。在 Claude Code 环境中，可以通过以下方式使用：

### Skill 集成
- **位置**: `.claude/skills/wechat-redpacket-cover/`
- **文档**: `SKILL.md` - 包含详细的使用说明和最佳实践
- **自动化**: 可通过 Claude Code 自动调用相关脚本

### 在 Claude Code 中使用
1. 将图片放置在项目目录中
2. 在对话中请求处理图片
3. Claude Code 会自动调用相应的工具脚本
4. 根据提示完成图片处理流程

## 📝 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

版权所有 © 2026 Bruce Guai / Flowith

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📮 联系方式

- 项目主页: Flowith OS
- 作者: Bruce Guai

---

**提示**: 处理图片前请确保拥有图片的使用权，避免版权纠纷。
