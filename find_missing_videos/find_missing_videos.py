
import os
import shutil

def get_video_files(folder_path):
    """获取文件夹中所有的视频文件，返回文件名集合"""
    video_extensions = {'.mp4', '.avi', '.mov', '.mkv', '.flv', '.wmv', '.rmvb', '.mpeg', '.mpg'}
    video_files = set()

    # 遍历文件夹中的所有文件
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            # 获取文件扩展名
            ext = os.path.splitext(file)[1].lower()
            if ext in video_extensions:
                video_files.add(file)

    return video_files

def copy_missing_files(source_folder, target_folder, missing_files, new_folder):
    """复制缺失的文件到新文件夹"""
    # 创建新文件夹（如果不存在）
    os.makedirs(new_folder, exist_ok=True)

    count = 0
    # 遍历源文件夹中的所有文件
    for root, dirs, files in os.walk(source_folder):
        for file in files:
            if file in missing_files:
                # 构建源文件和目标文件的完整路径
                source_path = os.path.join(root, file)
                target_path = os.path.join(new_folder, file)

                # 避免文件名冲突
                if os.path.exists(target_path):
                    name, ext = os.path.splitext(file)
                    target_path = os.path.join(new_folder, f"{name}_copy{ext}")

                # 复制文件
                shutil.copy2(source_path, target_path)
                count += 1
                print(f"已复制: {file}")

    return count

def main():
    # 请在这里修改为你的文件夹路径
    folder1 = "C:Users\Administrator\Desktop\包含视频文件夹"  # 包含所有视频的文件夹
    folder2 = "C:Users\Administrator\Desktop\被包含视频文件夹"  # 被包含的文件夹
    new_folder = "C:Users\Administrator\Desktop\缺失视频文件夹"  # 存放缺失视频的新文件夹

    # 验证文件夹是否存在
    if not os.path.isdir(folder1):
        print(f"错误: 文件夹 '{folder1}' 不存在")
        return
    if not os.path.isdir(folder2):
        print(f"错误: 文件夹 '{folder2}' 不存在")
        return

    # 获取两个文件夹中的视频文件
    print("正在扫描视频文件...")
    folder1_videos = get_video_files(folder1)
    folder2_videos = get_video_files(folder2)

    print(f"在文件夹1中找到 {len(folder1_videos)} 个视频文件")
    print(f"在文件夹2中找到 {len(folder2_videos)} 个视频文件")

    # 找出文件夹1有而文件夹2没有的视频文件
    missing_videos = folder1_videos - folder2_videos

    if not missing_videos:
        print("没有找到缺失的视频文件，两个文件夹的视频内容完全相同")
        return

    print(f"找到 {len(missing_videos)} 个文件夹2中没有的视频文件")

    # 复制缺失的文件到新文件夹
    print("正在复制文件...")
    copied_count = copy_missing_files(folder1, folder2, missing_videos, new_folder)

    print(f"操作完成！共复制了 {copied_count} 个文件到 {new_folder}")

if __name__ == "__main__":
    main()
