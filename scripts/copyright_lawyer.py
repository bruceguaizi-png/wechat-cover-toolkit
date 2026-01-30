#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WeChat Red Packet Cover - Copyright Document Generator
微信红包封面版权证明文档生成器
"""

import argparse
import sys
from datetime import datetime
from pathlib import Path


class CopyrightLawyer:
    """版权证明文档生成器"""

    def __init__(self):
        self.work_name = ""
        self.creator_name = ""
        self.creation_date = datetime.now().strftime("%Y年%m月%d日")
        self.creation_tool = "Midjourney"
        self.purpose = "微信红包封面"

    def set_info(self, work_name: str, creator_name: str, creation_date: str = None, tool: str = "Midjourney"):
        """设置作品信息"""
        self.work_name = work_name
        self.creator_name = creator_name
        if creation_date:
            self.creation_date = creation_date
        self.creation_tool = tool

    def generate_document(self, format_type: str = "simple") -> str:
        """生成版权证明文档"""
        if format_type == "simple":
            return self._generate_simple()
        elif format_type == "formal":
            return self._generate_formal()
        elif format_type == "english":
            return self._generate_english()
        else:
            return self._generate_simple()

    def _generate_simple(self) -> str:
        """生成简化版版权声明"""
        template = f"""
{'='*80}
微信红包封面作品版权声明
{'='*80}

📌 作品信息
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  作品名称: {self.work_name}
  创作者:   {self.creator_name}
  创作时间: {self.creation_date}
  创作工具: {self.creation_tool}
  用途:     {self.purpose}


📜 版权声明
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 本作品由 {self.creator_name} 使用 {self.creation_tool} 工具独立创作完成。

2. 本人对该作品享有完整的著作权，包括但不限于：
   - 发表权
   - 署名权
   - 修改权
   - 复制权
   - 发行权
   - 信息网络传播权

3. 本作品未侵犯任何第三方的知识产权、肖像权或其他合法权益。

4. 本人同意将该作品用于微信红包封面，并授权微信平台在红包封面服务中使用。

5. 本人承诺对上述声明的真实性负责，如有虚假，愿意承担相应的法律责任。


✍️  声明人签名
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  声明人: {self.creator_name}

  日期:   {self.creation_date}


{'='*80}
"""
        return template.strip()

    def _generate_formal(self) -> str:
        """生成正式版版权证明"""
        template = f"""
{'='*80}
作品著作权声明书
{'='*80}


一、作品基本信息
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  作品名称：{self.work_name}
  作品类别：美术作品（数字艺术）
  创作完成日期：{self.creation_date}
  创作工具：{self.creation_tool}（AI 辅助创作工具）
  首次发表日期：{self.creation_date}
  发表地点：中华人民共和国
  用途说明：微信红包封面设计


二、著作权人声明
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

本人 {self.creator_name} 郑重声明：

1. 创作过程说明
   本作品由本人使用 {self.creation_tool} 人工智能辅助创作工具，通过原创性的创意
   构思、主题设计、提示词编写、图像筛选、后期调整等创造性劳动独立完成。

2. 著作权归属
   本人依据《中华人民共和国著作权法》及相关法律法规，对该作品享有完整的著作权，
   包括著作人身权和著作财产权。

3. 原创性声明
   (1) 本作品为本人独立创作，不存在抄袭、剽窃他人作品的情形；
   (2) 本作品未侵犯任何第三方的著作权、商标权、肖像权等合法权益；
   (3) 本作品不含有违反法律法规、公序良俗的内容；
   (4) 本作品的创意、构思、设计均为本人原创。

4. 权利限制说明
   本人知晓并同意，使用 {self.creation_tool} 等 AI 工具创作的作品，在符合该平台
   服务条款的前提下，本人享有对最终作品的著作权。

5. 授权声明
   本人同意将该作品授权用于微信红包封面服务，授权腾讯公司在红包封面功能中使用、
   展示该作品。授权为非独占性授权，本人保留该作品的其他使用权利。

6. 法律责任承诺
   本人对以上声明的真实性、合法性承担全部法律责任。如因本作品产生知识产权纠纷
   或其他法律问题，本人愿意承担全部责任，与微信平台无关。


三、联系方式
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  著作权人：{self.creator_name}

  联系电话：__________________

  电子邮箱：__________________

  通讯地址：__________________


四、声明确认
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  声明人（签字）：{self.creator_name}

  身份证号码：__________________

  声明日期：{self.creation_date}

  （需本人手写签名）


{'='*80}
备注：
1. 本声明书应由著作权人本人亲笔签名，并保存原件备查。
2. 如需公证，可前往当地公证处办理著作权声明公证。
3. 建议保留作品创作过程的相关证据（如 Midjourney 生成记录、提示词等）。
{'='*80}
"""
        return template.strip()

    def _generate_english(self) -> str:
        """生成英文版版权声明"""
        template = f"""
{'='*80}
Copyright Declaration for WeChat Red Packet Cover Design
{'='*80}


I. Work Information
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Work Title:        {self.work_name}
  Creator:           {self.creator_name}
  Creation Date:     {self.creation_date}
  Creation Tool:     {self.creation_tool}
  Purpose:           {self.purpose}


II. Copyright Declaration
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

I, {self.creator_name}, hereby declare that:

1. This work was independently created by me using {self.creation_tool} as an
   AI-assisted creative tool.

2. I hold full copyright to this work, including but not limited to:
   - Right of publication
   - Right of authorship
   - Right of modification
   - Right of reproduction
   - Right of distribution
   - Right of communication through information networks

3. This work does not infringe upon any third party's intellectual property
   rights, portrait rights, or other legitimate rights and interests.

4. I agree to use this work for WeChat red packet covers and authorize the
   WeChat platform to use it within the red packet cover service.

5. I promise to be responsible for the authenticity of the above declaration
   and willing to bear corresponding legal responsibilities if false.


III. Signature
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Declarant:  {self.creator_name}

  Date:       {self.creation_date}


{'='*80}
"""
        return template.strip()

    def save_to_file(self, content: str, filename: str = None, format_type: str = "txt") -> str:
        """保存到文件"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            ext = "md" if format_type == "md" else "txt"
            filename = f"./copyright_declaration_{timestamp}.{ext}"

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)

        return filename


def main():
    parser = argparse.ArgumentParser(
        description="微信红包封面版权证明文档生成器",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python copyright_lawyer.py --name "蛇年赛博朋克红包" --creator "张三"
  python copyright_lawyer.py -n "龙年国潮" -c "李四" --format formal
  python copyright_lawyer.py -n "兔年简约" -c "王五" --save --output copyright.txt
  python copyright_lawyer.py -n "CNY 2025" -c "John" --format english

格式选项:
  simple  - 简化版（默认）
  formal  - 正式版（包含详细法律条款）
  english - 英文版
        """
    )

    parser.add_argument(
        "--name", "-n",
        type=str,
        required=True,
        help="作品名称"
    )

    parser.add_argument(
        "--creator", "-c",
        type=str,
        required=True,
        help="创作者姓名"
    )

    parser.add_argument(
        "--date", "-d",
        type=str,
        help="创作日期（默认: 今天）"
    )

    parser.add_argument(
        "--tool", "-t",
        type=str,
        default="Midjourney",
        help="创作工具（默认: Midjourney）"
    )

    parser.add_argument(
        "--format", "-f",
        type=str,
        choices=["simple", "formal", "english"],
        default="simple",
        help="文档格式（默认: simple）"
    )

    parser.add_argument(
        "--save", "-s",
        action="store_true",
        help="保存到文件"
    )

    parser.add_argument(
        "--output", "-o",
        type=str,
        help="指定输出文件路径"
    )

    parser.add_argument(
        "--markdown", "-m",
        action="store_true",
        help="以 Markdown 格式保存"
    )

    args = parser.parse_args()

    try:
        # 创建生成器
        lawyer = CopyrightLawyer()
        lawyer.set_info(args.name, args.creator, args.date, args.tool)

        # 生成文档
        document = lawyer.generate_document(args.format)

        # 输出到控制台
        print("\n" + document + "\n")

        # 保存到文件
        if args.save or args.output:
            file_format = "md" if args.markdown else "txt"
            filename = lawyer.save_to_file(document, args.output, file_format)
            print(f"\n✅ 版权声明已保存到: {filename}")

        # 使用提示
        print("\n💡 使用建议:")
        print("   1. 仔细阅读版权声明内容，确保信息准确")
        print("   2. 打印后手写签名（正式场合需要）")
        print("   3. 保留 Midjourney 生成记录作为创作证据")
        print("   4. 如需法律效力，建议前往公证处公证")
        print("   5. 上传微信红包封面时可能需要上传此证明\n")

    except Exception as e:
        print(f"\n❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  操作已取消")
        sys.exit(0)
