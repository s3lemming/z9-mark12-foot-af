# Mark12 · Z9 脚部检测模型

**P72 第 3 轮（e3）** · [下载 FP16 权重](models/mark12-p72-e3-750.npz) · [改动与评测](CHANGELOG.md) · [引用与致谢](ACKNOWLEDGMENTS.md)

Mark12 沿用 Nikon Z9 5.32 的 750 检测网络，把原交通工具检测器的第 0 类训练为可见脚部区域。这个版本优先改善相机旋转 90° 后的首选框。横拍和两个竖拍方向共用一份权重，推理时无需教师网络或方向切换。

**仅供离线研究。** 仓库提供模型参数和资源校验工具，不含固件或安装包。更换检测权重并不会自动增加机身菜单、改变追踪逻辑或保证镜头合焦。机身上的解析、取景框、追踪与实际合焦仍需独立验证。

## 与上一版相比

| 同一批样本 | P71 | P72 e3 | 变化 |
|---|---:|---:|---:|
| 三个方向首选命中 / 2,832 | 1,382 | **1,561** | +6.32 个百分点 |
| 三个方向命中同一只脚 / 944 | 196 | **280** | +84 张 |
| 负样本出框 / 1,755 | 134 | 132 | −2 个视图 |
| 连续五帧命中同侧 / 579 | 249 | 246 | −3 个窗口 |

与 P71 逐个视图配对，P72 新命中 265 个，丢失 86 个，净增 179 个。其中 173 个净增命中来自两个旋转方向。视频没有显示同样的改善。计分使用自动参考点，以上结果不能换算为相机合焦率。[查看六版比较和计分规则](CHANGELOG.md)

## 读取与校验

在仓库根目录运行。验证环境为 Python 3.12.10 和 NumPy 2.2.6。

```sh
python -m pip install numpy==2.2.6
python mark12.py
```

单独下载 [NPZ 文件](models/mark12-p72-e3-750.npz) 也可以直接读取。下例假设保留仓库目录结构。

```python
import numpy as np

with np.load("models/mark12-p72-e3-750.npz", allow_pickle=False) as model:
    print(model["W"].shape)  # (2147, 16, 16)
    print(model["B"].shape)  # (91, 16)
```

| 数组 | 数据类型 | 内容 |
|---|---|---|
| `W`、`B` | 小端 FP16 | 按原网络执行流排列的权重矩阵和偏置向量，合计 551,088 个值 |
| `W_offsets`、`B_offsets` | 小端 uint32 | 每个矩阵或向量在完整 PCNN 资源内的起始字节偏移，从 0 计 |

[模型清单](models/model.json)列出了输入、输出、各数组摘要和文件长度。输入为 384 × 256 RGB，像素按 uint8 / 256 缩放。两路输出的通道、高、宽为 `26 × 16 × 24` 和 `26 × 8 × 12`。NPZ 保存全部参数，运行网络还需对应的计算图与解码器。

## 可选 · 在本地还原独立 PCNN

如果已有原版 Z9 5.32 的**独立 750 资源**，可用它提供原始网络结构。输入必须是完整的 1,130,288 字节 PCNN 文件。不要传入相机升级包、MAIN 模块或仅含模型主体的数据。

```sh
python mark12.py --base original-750.pcnn
python mark12.py --base original-750.pcnn --out mark12-750.pcnn
```

第一条命令只在内存中校验。第二条会先检查原件、权重和结果的 SHA-256，再创建新文件。程序拒绝覆盖已有文件，不写入相机。

| 文件 | SHA-256 |
|---|---|
| 发布的 NPZ | `b039d63711f7296b9d363d2db8ca4fb79c932b84e623e41d0b408cebd3b87d8f` |
| 自备原版 750 PCNN | `a80116d8b84c4a826ac666a62e8c374f1ac1a1d2169a5ad109edc30da42feb48` |
| 还原的 Mark12 PCNN | `f03dbbc858474cb0ed955e4870a72a4f17cc0f53763f9220a7df32487011463b` |

[文件校验清单](SHA256SUMS) · [引用格式](CITATION.cff) · [上游来源与权利说明](ACKNOWLEDGMENTS.md)

## English

Mark12 P72 e3 is a foot detector trained on the Z9 resource 750 architecture. The [NPZ](models/mark12-p72-e3-750.npz) contains all FP16 parameters and their offsets. Run `python mark12.py` with NumPy to verify the weights. To reconstruct the standalone model, supply your own matching Z9 5.32 resource with `--base`. This repository contains no firmware or training images. Camera autofocus performance remains unverified.
