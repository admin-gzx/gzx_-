import os
import glob
import subprocess
import random
from pathlib import Path
import sys


def concatenate_videos_with_audio_subfolders(parent_folder, output_folder, num_subfolders=4):
    """
    从指定数量的子文件夹中按顺序各取一个视频拼接，并从audio文件夹的子文件夹中
    随机选择一个，将其中的.mov、.mp3和.srt文件与视频合成
    """
    # 创建输出文件夹（如果不存在）
    Path(output_folder).mkdir(parents=True, exist_ok=True)

    # 获取所有子文件夹
    subfolders = [f.path for f in os.scandir(parent_folder) if f.is_dir()]

    # 检查是否存在audio文件夹
    audio_folder = os.path.join(parent_folder, "audio")
    if not os.path.exists(audio_folder) or not os.path.isdir(audio_folder):
        raise ValueError(f"父文件夹中未找到audio子文件夹: {audio_folder}")

    # 获取audio文件夹中的所有子文件夹
    audio_subfolders = [f.path for f in os.scandir(audio_folder) if f.is_dir()]
    if not audio_subfolders:
        raise ValueError(f"audio文件夹中未找到任何子文件夹: {audio_folder}")
    print(f"在audio文件夹中找到 {len(audio_subfolders)} 个子文件夹")

    # 过滤出视频子文件夹（排除audio文件夹）
    video_subfolders = [f for f in subfolders if os.path.abspath(f) != os.path.abspath(audio_folder)]

    # 确保视频子文件夹数量正确
    if len(video_subfolders) != num_subfolders:
        raise ValueError(
            f"预期找到{num_subfolders}个视频子文件夹，但实际找到{len(video_subfolders)}个（已排除audio文件夹）")

    # 按名称排序视频子文件夹，确保顺序一致
    video_subfolders.sort()
    print(f"找到的视频子文件夹（按顺序）: {video_subfolders}")

    # 获取每个视频子文件夹中的所有视频文件
    video_files_per_folder = []
    for folder in video_subfolders:
        # 支持常见的视频格式
        video_extensions = ['*.mp4', '*.avi', '*.mov', '*.mkv', '*.flv', '*.wmv']
        video_files = []
        for ext in video_extensions:
            video_files.extend(glob.glob(os.path.join(folder, ext)))

        if not video_files:
            raise ValueError(f"视频子文件夹 {folder} 中未找到任何视频文件")

        # 按名称排序视频文件
        video_files.sort()
        video_files_per_folder.append(video_files)
        print(f"视频子文件夹 {folder} 中找到 {len(video_files)} 个视频文件")

    # 确定可以拼接的视频组数（由视频数量最少的子文件夹决定）
    min_videos = min(len(files) for files in video_files_per_folder)
    print(f"总共可以拼接 {min_videos} 个视频文件")

    # 处理每组视频
    for i in range(min_videos):
        try:
            # 从每个视频子文件夹取第i个视频
            selected_videos = [folder_files[i] for folder_files in video_files_per_folder]

            # 随机选择一个audio子文件夹
            selected_audio_subfolder = random.choice(audio_subfolders)
            print(f"为第 {i + 1} 个视频随机选择的音频子文件夹: {os.path.basename(selected_audio_subfolder)}")

            # 在选中的音频子文件夹中查找所需文件
            mov_files = glob.glob(os.path.join(selected_audio_subfolder, "*.mov"))
            mp3_files = glob.glob(os.path.join(selected_audio_subfolder, "*.mp3"))
            srt_files = glob.glob(os.path.join(selected_audio_subfolder, "*.srt"))

            # 检查必要的文件
            if not mp3_files:
                raise ValueError(f"选中的音频子文件夹 {selected_audio_subfolder} 中未找到mp3文件")

            # 选择第一个找到的文件（如果有多个）
            selected_mov = mov_files[0] if mov_files else None
            selected_mp3 = mp3_files[0] if mp3_files else None
            selected_srt = srt_files[0] if srt_files else None

            # 再次检查必要文件
            if not selected_mp3:
                raise ValueError(f"选中的音频子文件夹 {selected_audio_subfolder} 中未找到有效的mp3文件")

            print(f"  选中的文件:")
            if selected_mov:
                print(f"  - MOV: {os.path.basename(selected_mov)}")
            print(f"  - MP3: {os.path.basename(selected_mp3)}")
            if selected_srt:
                print(f"  - SRT: {os.path.basename(selected_srt)}")

            # 创建临时文件列表，供FFmpeg使用
            temp_list_file = os.path.join(output_folder, f"temp_video_list_{i}.txt")
            with open(temp_list_file, 'w', encoding='utf-8') as f:
                for video in selected_videos:
                    # 使用绝对路径确保FFmpeg能正确找到文件
                    f.write(f"file '{os.path.abspath(video)}'\n")

            # 输出文件名
            output_filename = os.path.join(output_folder, f"final_video_{i + 1}.mp4")

            print(f"正在处理第 {i + 1}/{min_videos} 个视频...")

            # 第一步：拼接视频（不带音频）
            temp_concat_video = os.path.join(output_folder, f"temp_concat_{i}.mp4")
            concat_cmd = [
                'ffmpeg', '-y',  # -y 表示覆盖现有文件
                '-f', 'concat',
                '-safe', '0',
                '-i', temp_list_file,
                '-c:v', 'copy',  # 复制视频流
                '-an',  # 移除音频
                temp_concat_video
            ]

            # 执行拼接命令
            result = subprocess.run(
                concat_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=True
            )

            # 第二步：处理所有元素的合并
            # 构建输入部分
            final_cmd = ['ffmpeg', '-y']
            input_index = 0

            # 添加拼接好的视频
            final_cmd.extend(['-i', temp_concat_video])
            video_input_index = input_index
            input_index += 1

            # 添加MP3音频
            final_cmd.extend(['-i', selected_mp3])
            audio_input_index = input_index
            input_index += 1

            # 添加MOV文件（如果有）
            mov_input_index = None
            if selected_mov:
                final_cmd.extend(['-i', selected_mov])
                mov_input_index = input_index
                input_index += 1

            # 添加字幕文件（如果有）
            srt_input_index = None
            if selected_srt:
                final_cmd.extend(['-i', selected_srt])
                srt_input_index = input_index
                input_index += 1

            # 构建滤镜
            filter_complex = []
            # 视频滤镜
            if mov_input_index is not None:
                # 叠加视频
                filter_complex.append(f"[{video_input_index}:v][{mov_input_index}:v]overlay=0:0[v]")
            else:
                # 仅使用主视频
                filter_complex.append(f"[{video_input_index}:v]copy[v]")

            # 音频滤镜 - 使用明确的索引
            filter_complex.append(f"[{audio_input_index}:0]copy[a]")

            # 添加滤镜参数
            final_cmd.extend(['-filter_complex', ';'.join(filter_complex)])

            # 设置输出映射
            final_cmd.extend(['-map', '[v]', '-map', '[a]'])

            # 处理字幕
            if srt_input_index is not None:
                final_cmd.extend([
                    '-c:s', 'mov_text',  # 字幕编码
                    '-map', f'{srt_input_index}:s'  # 映射字幕流
                ])

            # 编码设置
            final_cmd.extend([
                '-c:v', 'libx264',  # 视频编码
                '-c:a', 'aac',  # 音频编码
                '-crf', '23',  # 视频质量
                '-preset', 'medium'  # 编码速度/质量权衡
            ])

            # 添加最短参数和输出文件
            final_cmd.extend(['-shortest', output_filename])

            # 执行最终合并命令
            result = subprocess.run(
                final_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=True
            )

            print(f"成功生成最终视频: {output_filename}")

        except subprocess.CalledProcessError as e:
            # 尝试用不同编码解码错误信息
            error_output = ""
            for encoding in ['utf-8', 'gbk', 'latin-1']:
                try:
                    error_output = e.stderr.decode(encoding)
                    break
                except UnicodeDecodeError:
                    continue
            print(f"处理视频时出错: {error_output}")
        except Exception as e:
            print(f"处理视频时发生意外错误: {str(e)}")
        finally:
            # 确保临时文件被删除
            try:
                if 'temp_list_file' in locals() and os.path.exists(temp_list_file):
                    os.remove(temp_list_file)
                if 'temp_concat_video' in locals() and os.path.exists(temp_concat_video):
                    os.remove(temp_concat_video)
            except:
                pass

    print("所有视频处理完成！")


if __name__ == "__main__":
    # 手动设置父文件夹路径和输出文件夹路径
    parent_dir = "C://Users//Administrator//Desktop//父文件夹"
    output_dir = "C://Users//Administrator//Desktop//输出文件夹"

    try:
        # 检查父文件夹是否存在
        if not os.path.exists(parent_dir):
            raise ValueError(f"父文件夹不存在: {parent_dir}")

        # 创建输出文件夹（如果不存在）
        Path(output_dir).mkdir(parents=True, exist_ok=True)

        concatenate_videos_with_audio_subfolders(parent_dir, output_dir)
    except Exception as e:
        print(f"发生错误: {str(e)}")
        sys.exit(1)
