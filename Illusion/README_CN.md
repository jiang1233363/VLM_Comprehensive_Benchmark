# 统一光学错觉研究数据集

一个综合性数据集，结合了参数化合成光学错觉和真实世界错觉图像，以及全面的问答标注。

## 📊 数据集概览

这个统一数据集为光学错觉研究提供了全面的资源，结合了两种互补的方法：

1. **合成参数化错觉** - 程序化生成的可控参数错觉
2. **IllusionBench研究数据集** - 真实世界错觉图像，带有人工标注的问答对

### 快速统计
- **总图像数**: 约6,000+张错觉图像
- **类别数**: 9种不同的错觉类型
- **问答对**: 5,577个问答对
- **语言**: 全英文标注
- **格式**: PNG图像、JSON元数据、SVG图形

## 🏗️ 数据集结构

```
Unified_Illusion_Dataset/
├── README.md                          # 英文说明文档
├── README_CN.md                       # 中文说明文档（本文件）
├── unified_dataset_metadata.json      # 完整数据集元数据
├── illusionbench_analysis.json        # IllusionBench数据分析
├── Synthetic_Illusions/               # 本地参数化错觉数据集
│   ├── Color_Brightness_Illusions/    # 颜色亮度错觉
│   │   ├── 01_Checker_Shadow_Illusion/
│   │   │   ├── info.json              # 错觉元数据
│   │   │   └── gradients/             # 100个参数变化
│   │   ├── 02_Bezold_Effect/          # 贝佐尔德效应
│   │   └── ...
│   ├── Geometric_Length_Illusions/    # 几何长度错觉
│   ├── Ambiguous_Figures_Illusions/   # 歧义图形错觉
│   ├── Grid_Motion_Illusions/         # 网格运动错觉
│   ├── metadata/
│   │   └── illusions_catalog.json     # 完整合成目录
│   └── scripts/
│       └── illusion_generator.py      # 生成脚本
└── IllusionBench_Research_Dataset/    # 研究数据集（带问答）
    ├── images/                        # 示例错觉图像
    ├── qa_annotations.json            # 5,577个问答对
    ├── Closed_inference.py            # 封闭式评估
    ├── Opened_inference.py            # 开放式评估
    └── README.md                      # 原始IllusionBench文档
```

## 🎯 数据集组件

### 1. 合成错觉（生成型）

**目的**: 用于系统性测试的可控参数化错觉

**类别**:
- **颜色与亮度错觉** (6种)
  - 棋盘阴影错觉、贝佐尔德效应、同时对比错觉等
- **几何与长度错觉** (4种) 
  - 缪勒-莱尔错觉、艾宾浩斯错觉、佐尔纳错觉、波根多夫错觉
- **歧义图形错觉** (3种)
  - 彭罗斯三角、内克尔立方体、鸭兔错觉
- **网格与运动错觉** (2种)
  - 赫尔曼网格、旋转蛇错觉

**特性**:
- 每种错觉类型100个参数变化
- 可控制强度、大小、旋转、颜色参数
- SVG/PNG格式，可扩展
- JSON元数据，含评估问题

### 2. IllusionBench研究数据集（真实世界）

**目的**: 真实世界错觉图像，带有全面的问答标注

**类别**:
- **经典认知错觉** (164张图像) - 传统合成错觉
- **真实场景错觉** (587张图像) - 真实世界强制透视错觉  
- **无错觉** (245张图像) - 无错觉的对照图像
- **石原色盲测试** (26张图像) - 色彩感知测试
- **陷阱错觉** (19张图像) - 经典错觉的修改版本

**特性**:
- 5,577个问答对
- 真假判断题 (2,213对)
- 选择题 (3,364对) 
- 人工标注的"黄金描述"
- 难度等级 (0-2)
- 研究级评估协议

## 🔬 使用场景

### 学术研究
- **视觉感知研究**: 测试视觉感知和错觉机制理论
- **认知心理学**: 研究错觉感知的个体差异
- **神经科学研究**: 研究错觉感知的神经相关性

### AI/ML应用
- **视觉语言模型训练**: 训练模型理解和描述错觉
- **鲁棒性测试**: 评估模型在边缘情况和视觉陷阱上的表现
- **基准测试**: 在系统性错觉任务上比较不同架构

### 教育应用
- **教学工具**: 展示视觉感知和认知原理
- **互动学习**: 创建关于光学错觉的教育应用
- **研究培训**: 为学生研究项目提供数据集

## 📋 数据格式规范

### 合成错觉元数据
```json
{
  "illusion_info": {
    "id": "01",
    "name": "Checker_Shadow_Illusion",
    "category": "Color_Brightness_Illusions",
    "description": "阿德尔森的棋盘阴影错觉",
    "test_question": "方块A和B是同一个灰度吗？",
    "correct_answer": "是的，它们是相同的",
    "difficulty_level": "中等",
    "tags": ["阴影", "对比", "亮度"]
  },
  "gradient_parameters": {
    "total_variations": 100,
    "parameter_ranges": {
      "intensity": [0.1, 1.0],
      "contrast": [0.5, 2.0]
    }
  }
}
```

### IllusionBench问答格式
```json
{
  "image_property": {
    "image_name": "10011001.png", 
    "Difficult Level": 0,
    "Category": "B",
    "Description": "人工标注的错觉描述..."
  },
  "qa_data": [
    {
      "Question": "纪念碑位于日本。",
      "Question Type": "TF", 
      "Correct Answer": "False"
    }
  ]
}
```

## 🚀 快速开始

### 基本使用
```python
# 加载数据集元数据
import json
with open('unified_dataset_metadata.json', 'r', encoding='utf-8') as f:
    metadata = json.load(f)
    
# 加载IllusionBench问答数据
with open('IllusionBench_Research_Dataset/qa_annotations.json', 'r', encoding='utf-8') as f:
    qa_data = json.load(f)
    
print(f"总问答对数: {sum(len(item['qa_data']) for item in qa_data)}")
```

### 生成合成变化
```python
# 生成错觉变化
from Synthetic_Illusions.scripts.illusion_generator import IllusionGenerator

generator = IllusionGenerator()
generator.generate_all_illusions()
```

### 使用IllusionBench评估
```python
# 运行封闭式评估
python IllusionBench_Research_Dataset/Closed_inference.py \
  --model_name 你的模型 \
  --json_file qa_annotations.json \
  --image_dir images/ \
  --output_file results/ \
  --api_key 你的API密钥
```

## 📊 数据集统计

### 合成错觉
- **错觉类型**: 15种已实现，可扩展至50种
- **参数变化**: 每种100个
- **合成图像总数**: 1,500+张（可扩展至5,000张）
- **文件大小**: 基础数据集约50MB

### IllusionBench组件  
- **真实图像**: 1,041张错觉图像
- **问答对**: 5,577个标注问题
- **类别**: 5个不同类型
- **语言**: 英文标注
- **文件大小**: 总计约930MB

## 🔧 技术要求

### 依赖项
```bash
pip install pillow numpy datasets huggingface_hub
```

### 系统要求
- **Python**: 3.7+
- **内存**: 4GB+（用于完整数据集）
- **存储**: 1GB+可用空间
- **GPU**: 可选，用于AI模型推理

## 📄 许可证与引用

### 许可信息
- **合成错觉**: CC BY-SA 4.0（可自由使用，需注明出处）
- **IllusionBench数据**: 原始研究数据集许可证
- **合并数据集**: 混合许可证 - 见各个组件

### 引用格式
```bibtex
@dataset{unified_illusion_2025,
  title={统一光学错觉研究数据集},
  author={视觉感知研究团队},
  year={2025},
  publisher={研究数据集},
  note={合成与真实世界错觉的组合数据集}
}

@article{illusionbench_2025,
  title={IllusionBench: A Large-scale and Comprehensive Benchmark for Visual Illusion Understanding in Vision-Language Models},
  author={Zhang, Yiming and Zhang, Zicheng and Wei, Xinyi and Liu, Xiaohong and Zhai, Guangtao and Min, Xiongkuo},
  journal={arXiv preprint arXiv:2501.00848},
  year={2025}
}
```

## 🤝 贡献指南

我们欢迎为扩展和改进此数据集做出贡献：

1. **添加新错觉类型**: 为其他错觉实现生成器
2. **改进标注**: 增强元数据和描述
3. **创建评估指标**: 开发更好的评估协议
4. **文档**: 改进文档和示例

### 开发设置
```bash
git clone <仓库地址>
cd Unified_Illusion_Dataset
pip install -r requirements.txt
python -m pytest tests/  # 运行测试
```

## 📞 联系与支持

- **问题**: 通过GitHub issues报告错误和功能请求
- **讨论**: 参与光学错觉研究讨论
- **合作**: 联系研究团队进行合作机会

## 🔄 版本历史

- **v1.0** (2025-01): 初始统一数据集发布
  - 合并合成和IllusionBench数据集
  - 全英文标注
  - 全面的元数据和文档

## 🎓 教育资源

### 相关研究
- [视觉感知与错觉](https://example.com/visual-perception)
- [AI模型在视觉任务上的评估](https://example.com/ai-evaluation)
- [光学错觉心理学](https://example.com/illusion-psychology)

### 教程
- [使用光学错觉数据](tutorials/basic_usage.md)
- [在错觉上训练视觉模型](tutorials/model_training.md)
- [创建自定义错觉生成器](tutorials/custom_generators.md)

## 🔍 数据集详细信息

### 错觉类型详细说明

#### 颜色亮度错觉类
1. **棋盘阴影错觉**: 测试在阴影条件下对颜色的感知
2. **贝佐尔德效应**: 周围颜色对中心颜色感知的影响
3. **同时对比错觉**: 不同背景上的灰色方块看起来不同
4. **康斯维特错觉**: 亮度梯度创造不同色调的错觉
5. **怀特错觉**: 条纹影响感知亮度
6. **阿德尔森棋盘错觉**: 带圆柱阴影的经典棋盘错觉

#### 几何长度错觉类
1. **缪勒-莱尔错觉**: 箭头影响感知线条长度
2. **艾宾浩斯错觉**: 周围圆圈影响中心圆的大小感知
3. **佐尔纳错觉**: 对角线笔画使平行线看起来不平行
4. **波根多夫错觉**: 矩形后面的对角线看起来错位

#### 歧义图形错觉类
1. **彭罗斯三角**: 在3D中不可能存在的三角形
2. **内克尔立方体**: 具有模糊深度感知的线框立方体
3. **鸭兔错觉**: 可以看作鸭子或兔子的图形

#### 网格运动错觉类
1. **赫尔曼网格错觉**: 网格交叉点出现暗点
2. **旋转蛇错觉**: 静态图案看起来在旋转

### 使用建议

#### 研究用途
- 使用合成错觉进行参数化研究
- 使用IllusionBench进行标准化评估
- 结合两者进行全面的模型测试

#### 教学用途
- 从简单的几何错觉开始
- 逐步介绍更复杂的歧义图形
- 使用问答数据进行互动学习

#### 开发用途
- 训练数据：使用大量合成变化
- 测试数据：使用标注的真实图像
- 基准测试：使用标准化的评估协议

---

**祝你在光学错觉研究中取得成功！👁️✨**

> 注：本数据集旨在推进视觉感知和人工智能研究。如果你使用此数据集发表研究成果，请按照上述格式进行引用。