# 引用与致谢

## 引用本模型

> s3lemming (2026). *Mark12 P72 e3 — Z9 Foot Detection Weights* [model weights]. [GitHub](https://github.com/s3lemming/z9-mark12-foot-af).

引用具体实验时请注明 P72 e3、所用提交和指标口径。可下载 [CITATION.cff](CITATION.cff) 和[模型清单](models/model.json)记录版本。原始研究与上游贡献请分别引用。

## 网络结构与测量工具

- 感谢 **RdWing** 和 [YCX81/expeed7-models](https://github.com/YCX81/expeed7-models)。本项目训练与核对使用了固定提交 [a42d18480b2ddc098610d267b046e715d3601661](https://github.com/YCX81/expeed7-models/commit/a42d18480b2ddc098610d267b046e715d3601661) 的 [pcnn.py](https://github.com/YCX81/expeed7-models/blob/a42d18480b2ddc098610d267b046e715d3601661/measurement/pcnn.py) 和 [tnet.py](https://github.com/YCX81/expeed7-models/blob/a42d18480b2ddc098610d267b046e715d3601661/measurement/tnet.py)。前者解析 PCNN，后者提供可训练的网络实现。本地仅调整了后者的包内导入方式。两份脚本署名 © 2026 RdWing，标识为 `AGPL-3.0-only`。仓库没有复制这两份脚本。
- 感谢 **WonderLantern** 的 [e7-bird-network](https://github.com/WonderLantern/e7-bird-network)。上游解析器参考了其 resource744 [命令记录](https://github.com/WonderLantern/e7-bird-network/blob/main/commands.json)。这是解析方法的来源，Mark12 的训练对象是资源 750。
- 模型以 **Nikon Z9 5.32** 的交通工具检测网络为起点。P70 在 P64 h60 基础上用项目自训的 P69 大模型蒸馏，P71 继续五帧联合训练，P72 再做三方向静态微调。P72 的脚部权重由本项目训练。

## 筛选与弱标注

感谢下列研究团队和模型转换、托管维护者。它们参与早期样本筛选与自动参考点生成，推理时无需加载这些模型。

| 用途 | 项目 | 本项目使用的发布版本 |
|---|---|---|
| 人体候选、全身关键点 | [YOLOX](https://github.com/Megvii-BaseDetection/YOLOX)、[MMPose / RTMW](https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose) | [Tau-J/RTMPose](https://huggingface.co/Tau-J/RTMPose/tree/cd4d7095f5cfc9cfc4f46289bee91ea4a1e1d9fd) |
| 姿态交叉核对 | [ViTPose](https://github.com/ViTAE-Transformer/ViTPose) | [JunkyByte/easy_ViTPose](https://huggingface.co/JunkyByte/easy_ViTPose/tree/e83805274e89428969355ec4afffcbc413e79188) |
| 图文语义筛选 | [OpenAI CLIP](https://github.com/openai/CLIP) | [Xenova/clip-vit-base-patch32](https://huggingface.co/Xenova/clip-vit-base-patch32/tree/6b7c523703ae26e39be4b03774966f8571c7f523) |

感谢 [PyTorch](https://pytorch.org/) 和 [NumPy](https://numpy.org/) 社区提供训练、数值处理与权重交换工具。

## 范围与权利

本项目为独立研究，与 Nikon 无隶属关系，亦未获其背书。Nikon、Z9 和 EXPEED 等名称用于说明兼容背景。相关商标、原厂资源及上游成果归各自权利人所有。

公开文件包含 Mark12 数值参数、参数位置、校验工具和说明。原厂控制数据、完整 PCNN、相机固件、训练图像、视频、逐样本标注和第三方教师权重均未随附。上游脚本的许可仅在此说明来源。本次发布未为模型或仓库另行指定开放许可。
