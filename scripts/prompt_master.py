#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WeChat Red Packet Cover - NanoBanana Prompt Generator
微信红包封面 NanoBanana Prompt 生成器
"""

import argparse
import sys
from datetime import datetime


class PromptMaster:
    """生成适配 NanoBanana 的红包封面 Prompt（自然语言风格）"""

    TEMPLATE = """
Create a masterpiece vertical poster design for a WeChat red packet cover. {theme} The composition should be vertical with a spacious clean area at the top 30% reserved for user information overlay. The artwork should have a festive and celebratory atmosphere with rich cultural elements. Use vivid colors and ensure ultra-detailed, high-quality professional digital art at 8k resolution.
""".strip()

    STYLE_KEYWORDS = {
        "赛博朋克": "The style should be cyberpunk with neon lights and futuristic technology elements",
        "中国风": "The style should be traditional Chinese with ink painting aesthetics and elegant calligraphy elements",
        "简约": "The style should be minimalist with clean lines and modern aesthetics",
        "国潮": "The style should be Chinese trendy (Guochao), featuring a modern fusion with traditional Chinese elements",
        "水墨": "The style should be Chinese ink wash painting with flowing brushstrokes",
        "卡通": "The style should be cute cartoon with playful characters and vibrant colors",
        "3D": "The style should be 3D rendered with volumetric lighting and realistic materials",
        "剪纸": "The style should be paper cutting art in Chinese folk art tradition",
        "喜庆": "The style should be festive and celebratory with lucky symbols in red and gold colors",
    }

    ZODIAC_ELEMENTS = {
        "鼠": "It should feature a rat or mouse with a clever expression",
        "牛": "It should feature an ox or bull with a strong presence",
        "虎": "It should feature a tiger with majestic power",
        "兔": "It should feature a rabbit with gentle grace",
        "龙": "It should feature a dragon with auspicious symbolism",
        "蛇": "It should feature a snake with elegant curves and sophisticated form",
        "马": "It should feature a majestic Horse with dynamic posture and graceful movement",
        "羊": "It should feature a sheep or goat with a peaceful presence",
        "猴": "It should feature a monkey with a playful spirit",
        "鸡": "It should feature a rooster with a proud stance",
        "狗": "It should feature a dog with a loyal character",
        "猪": "It should feature a pig with prosperity symbolism",
    }

    def __init__(self):
        pass

    def enhance_theme(self, user_input: str) -> str:
        """增强用户输入的主题描述（自然语言风格）"""
        parts = []

        # 检测并增强生肖元素
        zodiac_found = False
        for zodiac, enhancement in self.ZODIAC_ELEMENTS.items():
            if zodiac in user_input or f"{zodiac}年" in user_input:
                parts.append(enhancement)
                if f"{zodiac}年" in user_input:
                    parts.append("celebrating the Lunar New Year.")
                zodiac_found = True
                break

        # 检测并增强风格关键词
        style_found = False
        for keyword, enhancement in self.STYLE_KEYWORDS.items():
            if keyword in user_input:
                parts.append(enhancement + ".")
                style_found = True
                break

        # 如果没有检测到预设关键词，将用户输入作为自定义主题
        if not zodiac_found and not style_found:
            parts.append(f"The theme is: {user_input}.")

        return " ".join(parts)

    def generate(self, user_input: str, custom_ratio: str = "3:4", mode: str = "nanobanana") -> str:
        """生成完整的 NanoBanana Prompt（自然语言风格）"""
        enhanced_theme = self.enhance_theme(user_input)
        prompt = self.TEMPLATE.format(theme=enhanced_theme)

        # 添加宽高比说明（自然语言）
        if custom_ratio == "3:4":
            prompt += " The aspect ratio should be 3:4, suitable for vertical mobile display."
        else:
            prompt += f" The aspect ratio should be {custom_ratio}."

        # 添加模型参数提示
        prompt += f"\n\n--model {mode}"

        return prompt

    def save_to_file(self, prompt: str, filename: str = None):
        """保存 Prompt 到文件"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"./nanobanana_prompt_{timestamp}.txt"

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(prompt)

        return filename


def main():
    parser = argparse.ArgumentParser(
        description="微信红包封面 NanoBanana Prompt 生成器（自然语言风格）",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python prompt_master.py "赛博朋克风格的马年"
  python prompt_master.py "简约中国风马年" --ratio 9:16
  python prompt_master.py "喜庆的马年红包" --save
  python prompt_master.py "3D卡通马年" --ratio 3:4 --output my_prompt.txt
  python prompt_master.py "国潮马年" --model nanobanana

生肖关键词: 鼠牛虎兔龙蛇马羊猴鸡狗猪
风格关键词: 赛博朋克、中国风、简约、国潮、水墨、卡通、3D、剪纸、喜庆
        """
    )

    parser.add_argument(
        "theme",
        type=str,
        help="红包封面主题描述（如：赛博朋克风格的马年）"
    )

    parser.add_argument(
        "--ratio", "-r",
        type=str,
        default="3:4",
        help="图片宽高比（默认: 3:4，适合手机竖屏）"
    )

    parser.add_argument(
        "--save", "-s",
        action="store_true",
        help="保存 Prompt 到文件"
    )

    parser.add_argument(
        "--output", "-o",
        type=str,
        help="指定输出文件路径"
    )

    parser.add_argument(
        "--model", "-m",
        type=str,
        default="nanobanana",
        help="指定模型（默认: nanobanana）"
    )

    args = parser.parse_args()

    # 生成 Prompt
    master = PromptMaster()
    prompt = master.generate(args.theme, args.ratio, args.model)

    # 输出到控制台
    print("\n" + "="*80)
    print("🎨 NanoBanana Prompt 已生成 (自然语言风格):")
    print("="*80)
    print(prompt)
    print("="*80 + "\n")

    # 保存到文件
    if args.save or args.output:
        filename = master.save_to_file(prompt, args.output)
        print(f"✅ Prompt 已保存到: {filename}\n")

    # 使用提示
    print("💡 使用提示:")
    print("   1. 复制上面的 Prompt 到 NanoBanana (Flowith.io)")
    print("   2. 等待生成后选择最满意的图片")
    print("   3. 使用 image_shrinker.py 压缩图片")
    print("   4. 上传到微信红包封面平台\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  操作已取消")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)
