# src/main.py
import argparse
import os
import shutil
from openpyxl import load_workbook
from utils import build_folder_name, ensure_directory_exists
# from src.utils import build_folder_name, ensure_directory_exists

def process_excel(source_path: str, output_dir: str, template_file: str):
    """
    处理 Excel 文件，按游戏名称和日期创建文件夹，并复制模板文件
    :param source_path: 输入 Excel 路径
    :param output_dir: 输出目录
    :param template_file: 待复制的模板文件（如截图）
    """
    ensure_directory_exists(output_dir)

    wb = load_workbook(source_path)
    ws = wb["sheet1"]

    for row in ws.iter_rows(min_row=2, values_only=True):  # 跳过标题
        game, date, _ = row
        folder_name = build_folder_name(game, date)
        if not folder_name:
            print(f"跳过无效行: 游戏={game}, 日期={date}")
            continue

        target_folder = os.path.join(output_dir, folder_name)
        ensure_directory_exists(target_folder)

        # 复制模板文件
        target_file = os.path.join(target_folder, "screenshot.png")
        shutil.copy(template_file, target_file)
        print(f"✅ 创建文件夹: {target_folder}")

def main():
    parser = argparse.ArgumentParser(description="Excel 数据处理工具")
    parser.add_argument("--input", required=True, help="输入 Excel 文件路径")
    parser.add_argument("--output", required=True, help="输出目录")
    parser.add_argument("--template", required=True, help="模板文件路径（如截图）")

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"❌ 输入文件不存在: {args.input}")
        exit(1)

    if not os.path.exists(args.template):
        print(f"❌ 模板文件不存在: {args.template}")
        exit(1)

    print(f"🚀 开始处理: {args.input}")
    process_excel(args.input, args.output, args.template)
    print("🎉 处理完成！")

if __name__ == "__main__":
    main()