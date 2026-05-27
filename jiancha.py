import os

def get_relative_files(folder):
    """递归获取文件夹内所有文件的相对路径（统一为正斜杠）"""
    files = set()
    for root, _, filenames in os.walk(folder):
        for f in filenames:
            rel = os.path.relpath(os.path.join(root, f), folder)
            files.add(rel.replace(os.sep, '/'))
    return files

# 你的两个文件夹路径（已使用原始字符串避免转义问题）
dir_images = r'E:/tuhua_kang/ssj/shantihuapo/train/images'
dir_labels  = r'E:/tuhua_kang/ssj/shantihuapo/train/labels'

set_img = get_relative_files(dir_images)
set_lab = get_relative_files(dir_labels)

if set_img == set_lab:
    print("✅ 两个文件夹内的文件名称完全一致（递归比较相对路径）")
else:
    print("❌ 不一致")
    only_img = sorted(set_img - set_lab)
    only_lab = sorted(set_lab - set_img)
    if only_img:
        print(f"\n仅在 images 中的文件（{len(only_img)} 个）:")
        for f in only_img:
            print(f"  {f}")
    if only_lab:
        print(f"\n仅在 labels 中的文件（{len(only_lab)} 个）:")
        for f in only_lab:
            print(f"  {f}")