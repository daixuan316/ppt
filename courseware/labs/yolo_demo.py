"""
现场演示 1：YOLO 目标检测（3 行代码的"完整版"）

用法：
    python yolo_demo.py                  # 打开摄像头，实时框人
    python yolo_demo.py --source 教室.jpg  # 用一张图片
    python yolo_demo.py --source ./照片    # 用整个文件夹
    python yolo_demo.py --source 0 --conf 0.5   # 提高置信度阈值

课前准备（重要）：
    1. pip install ultralytics
    2. 第一次运行会下载 yolo11n.pt（约 5MB）
       如果网络不通，手动下载后放到本文件同目录：
       https://github.com/ultralytics/assets/releases
"""
import argparse
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent if HERE.name == "labs" else HERE
LOCAL_MODEL = ROOT / "models" / "yolo11n.pt"


def main() -> int:
    ap = argparse.ArgumentParser(description="YOLO 现场演示")
    ap.add_argument("--source", default="0", help="0=摄像头，或图片/文件夹/视频路径")
    ap.add_argument("--model", default=str(LOCAL_MODEL) if LOCAL_MODEL.exists() else "yolo11n.pt",
                    help="权重文件（默认优先用课件包里的 models/yolo11n.pt）")
    ap.add_argument("--conf", type=float, default=0.25, help="置信度阈值 0~1")
    ap.add_argument("--save", action="store_true", help="保存标注后的结果")
    args = ap.parse_args()

    src = args.source
    if src != "0" and not src.isdigit() and not Path(src).exists():
        print(f"[X] 找不到输入：{src}")
        print("    提示：--source 0 表示摄像头；也可以传图片、文件夹或视频路径。")
        return 1

    try:
        from ultralytics import YOLO
    except ImportError:
        print("[X] 没有安装 ultralytics，请先运行： pip install ultralytics")
        return 1

    print(f"[1/3] 加载模型 {args.model} ...")
    t0 = time.time()
    try:
        model = YOLO(args.model)
    except Exception as e:
        print(f"[X] 模型加载失败：{e}")
        print("    多半是权重下载不了。手动下载 yolo11n.pt 放到本目录，")
        print("    然后运行： python yolo_demo.py --model yolo11n.pt")
        return 1
    print(f"      完成（{time.time() - t0:.1f}s）")

    show = True
    if src == "0":
        print("[2/3] 打开摄像头 —— 按 q 退出窗口")
    else:
        print(f"[2/3] 推理 {src}")
        show = False

    print(f"[3/3] 开始识别（置信度阈值 {args.conf}）...\n")
    results = model.predict(
        source=src,
        conf=args.conf,
        show=show,
        save=args.save,
        project=str(HERE / "out"),
        name="predict",
        verbose=False,
    )

    # 把结果打印成表格，方便投屏讲解"框 + 类别 + 置信度"
    for r in results:
        names = r.names
        boxes = r.boxes
        print(f"  {Path(str(r.path)).name}: 检出 {len(boxes)} 个目标")
        for b in boxes[:12]:
            cls = names[int(b.cls)]
            conf = float(b.conf)
            x1, y1, x2, y2 = [round(float(v)) for v in b.xyxy[0]]
            print(f"    - {cls:<12} 置信度 {conf:.2f}   位置 ({x1},{y1})-({x2},{y2})")
        print()

    if args.save:
        print(f"结果已保存到：{HERE / 'out' / 'predict'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
