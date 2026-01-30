#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WeChat Red Packet Cover - Image Shrinker
微信红包封面图片压缩工具
"""

import argparse
import os
import sys
from pathlib import Path
from PIL import Image
from io import BytesIO


class ImageShrinker:
    """微信红包封面图片处理器"""

    # 微信红包封面标准尺寸
    TARGET_WIDTH = 957
    TARGET_HEIGHT = 1278
    MAX_FILE_SIZE = 500 * 1024  # 500KB

    def __init__(self, input_path: str, output_path: str = None):
        self.input_path = Path(input_path)
        self.output_path = Path(output_path) if output_path else None

        if not self.input_path.exists():
            raise FileNotFoundError(f"输入文件不存在: {input_path}")

        if not self.input_path.is_file():
            raise ValueError(f"输入路径不是文件: {input_path}")

    def get_output_path(self) -> Path:
        """生成输出文件路径"""
        if self.output_path:
            return self.output_path

        # 自动生成输出路径
        stem = self.input_path.stem
        suffix = self.input_path.suffix
        parent = self.input_path.parent
        return parent / f"{stem}_wechat_cover{suffix}"

    def resize_and_crop(self, img: Image.Image) -> Image.Image:
        """调整图片到目标尺寸（居中裁剪）"""
        original_width, original_height = img.size
        target_ratio = self.TARGET_WIDTH / self.TARGET_HEIGHT
        original_ratio = original_width / original_height

        # 转换为 RGB 模式（如果是 RGBA 或其他模式）
        if img.mode != 'RGB':
            # 如果有透明通道，使用白色背景
            if img.mode == 'RGBA':
                background = Image.new('RGB', img.size, (255, 255, 255))
                background.paste(img, mask=img.split()[3])  # 使用 alpha 通道作为蒙版
                img = background
            else:
                img = img.convert('RGB')

        # 计算缩放尺寸（保证至少一边达到目标尺寸）
        if original_ratio > target_ratio:
            # 原图更宽，以高度为准
            new_height = self.TARGET_HEIGHT
            new_width = int(original_width * (new_height / original_height))
        else:
            # 原图更高，以宽度为准
            new_width = self.TARGET_WIDTH
            new_height = int(original_height * (new_width / original_width))

        # 缩放图片
        img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)

        # 居中裁剪到目标尺寸
        left = (new_width - self.TARGET_WIDTH) // 2
        top = (new_height - self.TARGET_HEIGHT) // 2
        right = left + self.TARGET_WIDTH
        bottom = top + self.TARGET_HEIGHT

        img = img.crop((left, top, right, bottom))

        return img

    def compress_to_size(self, img: Image.Image, output_path: Path, max_size: int = None) -> dict:
        """压缩图片到指定大小以下"""
        if max_size is None:
            max_size = self.MAX_FILE_SIZE

        quality = 95
        step = 5
        min_quality = 60

        while quality >= min_quality:
            # 保存到内存缓冲区
            buffer = BytesIO()
            img.save(buffer, format='JPEG', quality=quality, optimize=True)
            size = buffer.tell()

            # 检查文件大小
            if size <= max_size:
                # 保存到文件
                with open(output_path, 'wb') as f:
                    f.write(buffer.getvalue())

                return {
                    'success': True,
                    'quality': quality,
                    'size': size,
                    'size_kb': round(size / 1024, 2)
                }

            # 降低质量重试
            quality -= step

        # 如果降到最低质量还是太大，尝试最后一次
        buffer = BytesIO()
        img.save(buffer, format='JPEG', quality=min_quality, optimize=True)
        size = buffer.tell()

        with open(output_path, 'wb') as f:
            f.write(buffer.getvalue())

        return {
            'success': size <= max_size,
            'quality': min_quality,
            'size': size,
            'size_kb': round(size / 1024, 2)
        }

    def process(self) -> dict:
        """处理图片（完整流程）"""
        # 打开图片
        print(f"📂 正在读取图片: {self.input_path}")
        img = Image.open(self.input_path)

        original_size = self.input_path.stat().st_size
        print(f"📊 原始尺寸: {img.size[0]}x{img.size[1]}, 文件大小: {round(original_size/1024, 2)} KB")

        # 调整尺寸
        print(f"🔧 正在调整到微信红包封面尺寸: {self.TARGET_WIDTH}x{self.TARGET_HEIGHT}")
        img = self.resize_and_crop(img)

        # 压缩
        output_path = self.get_output_path()
        print(f"🗜️  正在压缩到 {self.MAX_FILE_SIZE // 1024} KB 以下...")
        result = self.compress_to_size(img, output_path)

        result['output_path'] = str(output_path)
        result['original_size_kb'] = round(original_size / 1024, 2)

        return result


def main():
    parser = argparse.ArgumentParser(
        description="微信红包封面图片压缩工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python image_shrinker.py input.jpg
  python image_shrinker.py input.png --output cover.jpg
  python image_shrinker.py photo.jpg --max-size 400

说明:
  - 目标尺寸: 957x1278 (微信红包封面标准尺寸)
  - 默认最大文件大小: 500KB
  - 输出格式: JPEG
  - 裁剪方式: 居中裁剪
        """
    )

    parser.add_argument(
        "input",
        type=str,
        help="输入图片路径"
    )

    parser.add_argument(
        "--output", "-o",
        type=str,
        help="输出图片路径（默认: 原文件名_wechat_cover.jpg）"
    )

    parser.add_argument(
        "--max-size", "-m",
        type=int,
        help="最大文件大小（KB，默认: 500）"
    )

    args = parser.parse_args()

    try:
        # 创建处理器
        shrinker = ImageShrinker(args.input, args.output)

        # 设置最大文件大小
        if args.max_size:
            shrinker.MAX_FILE_SIZE = args.max_size * 1024

        # 处理图片
        print("\n" + "="*80)
        result = shrinker.process()
        print("="*80 + "\n")

        # 显示结果
        if result['success']:
            print("✅ 处理成功!")
            print(f"📁 输出文件: {result['output_path']}")
            print(f"📏 尺寸: {shrinker.TARGET_WIDTH}x{shrinker.TARGET_HEIGHT}")
            print(f"📦 文件大小: {result['size_kb']} KB (原始: {result['original_size_kb']} KB)")
            print(f"🎨 JPEG 质量: {result['quality']}")
            print(f"💾 压缩率: {round((1 - result['size'] / (result['original_size_kb'] * 1024)) * 100, 1)}%")
        else:
            print("⚠️  警告: 无法压缩到目标大小以下")
            print(f"📁 输出文件: {result['output_path']}")
            print(f"📦 当前文件大小: {result['size_kb']} KB")
            print(f"🎨 JPEG 质量: {result['quality']} (已达最低)")
            print("\n💡 建议: 尝试使用更小的原始图片或提高 --max-size 参数")

        print("\n📋 下一步:")
        print("   1. 预览生成的图片，检查效果")
        print("   2. 使用 copyright_lawyer.py 生成版权声明")
        print("   3. 上传到微信红包封面平台\n")

    except Exception as e:
        print(f"\n❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  操作已取消")
        sys.exit(0)
