# Unified Optical Illusion Research Dataset

A comprehensive dataset combining synthetic parametric optical illusions with real-world illusion images and comprehensive question-answer annotations.

## 📊 Dataset Overview

This unified dataset provides a comprehensive resource for optical illusion research, combining two complementary approaches:

1. **Synthetic Parametric Illusions** - Programmatically generated illusions with controllable parameters
2. **IllusionBench Research Dataset** - Real-world illusion images with human-annotated questions and answers

### Quick Stats
- **Total Images**: ~6,000+ illusion images
- **Categories**: 9 distinct illusion types
- **QA Pairs**: 5,577 question-answer pairs
- **Languages**: English annotations throughout
- **Formats**: PNG images, JSON metadata, SVG graphics

## 🏗️ Dataset Structure

```
Unified_Illusion_Dataset/
├── README.md                          # This file
├── unified_dataset_metadata.json      # Complete dataset metadata
├── illusionbench_analysis.json        # IllusionBench data analysis
├── Synthetic_Illusions/               # Local parametric illusion dataset
│   ├── Color_Brightness_Illusions/
│   │   ├── 01_Checker_Shadow_Illusion/
│   │   │   ├── info.json              # Illusion metadata
│   │   │   └── gradients/             # 100 parameter variations
│   │   ├── 02_Bezold_Effect/
│   │   └── ...
│   ├── Geometric_Length_Illusions/
│   ├── Ambiguous_Figures_Illusions/
│   ├── Grid_Motion_Illusions/
│   ├── metadata/
│   │   └── illusions_catalog.json     # Complete synthetic catalog
│   └── scripts/
│       └── illusion_generator.py      # Generation scripts
└── IllusionBench_Research_Dataset/    # Research dataset with QA
    ├── images/                        # Sample illusion images
    ├── qa_annotations.json            # 5,577 QA pairs
    ├── Closed_inference.py            # Closed-book evaluation
    ├── Opened_inference.py            # Open-ended evaluation
    └── README.md                      # Original IllusionBench docs
```

## 🎯 Dataset Components

### 1. Synthetic Illusions (Generated)

**Purpose**: Controllable parametric illusions for systematic testing

**Categories**:
- **Color & Brightness Illusions** (6 types)
  - Checker Shadow Illusion, Bezold Effect, Simultaneous Contrast, etc.
- **Geometric & Length Illusions** (4 types) 
  - Müller-Lyer, Ebbinghaus, Zöllner, Poggendorff
- **Ambiguous Figure Illusions** (3 types)
  - Penrose Triangle, Necker Cube, Duck-Rabbit
- **Grid & Motion Illusions** (2 types)
  - Hermann Grid, Rotating Snakes

**Features**:
- 100 parametric variations per illusion type
- Controllable intensity, size, rotation, color parameters
- SVG/PNG formats for scalability
- JSON metadata with evaluation questions

### 2. IllusionBench Research Dataset (Real-world)

**Purpose**: Real-world illusion images with comprehensive QA annotations

**Categories**:
- **Classic Cognitive Illusions** (164 images) - Traditional synthetic illusions
- **Real Scene Illusions** (587 images) - Real-world forced perspective illusions  
- **No Illusion** (245 images) - Control images without illusions
- **Ishihara Color Blindness** (26 images) - Color perception tests
- **Trap Illusions** (19 images) - Modified versions of classic illusions

**Features**:
- 5,577 question-answer pairs
- True/False questions (2,213 pairs)
- Multiple choice questions (3,364 pairs) 
- Human-annotated "golden descriptions"
- Difficulty levels (0-2)
- Research-grade evaluation protocols

## 🔬 Usage Scenarios

### Academic Research
- **Visual Perception Studies**: Test theories of visual perception and illusion mechanisms
- **Cognitive Psychology**: Investigate individual differences in illusion susceptibility
- **Neuroscience Research**: Study neural correlates of illusion perception

### AI/ML Applications
- **Vision-Language Model Training**: Train models to understand and describe illusions
- **Robustness Testing**: Evaluate model performance on edge cases and visual tricks
- **Benchmarking**: Compare different architectures on systematic illusion tasks

### Educational Applications
- **Teaching Tool**: Demonstrate principles of visual perception and cognition
- **Interactive Learning**: Create educational apps about optical illusions
- **Research Training**: Provide datasets for student research projects

## 📋 Data Format Specifications

### Synthetic Illusion Metadata
```json
{
  "illusion_info": {
    "id": "01",
    "name": "Checker_Shadow_Illusion",
    "category": "Color_Brightness_Illusions",
    "description": "Adelson's checkerboard shadow illusion",
    "test_question": "Are squares A and B the same shade?",
    "correct_answer": "Yes, they are identical",
    "difficulty_level": "Medium",
    "tags": ["shadow", "contrast", "brightness"]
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

### IllusionBench QA Format
```json
{
  "image_property": {
    "image_name": "10011001.png", 
    "Difficult Level": 0,
    "Category": "B",
    "Description": "Human-annotated description of the illusion..."
  },
  "qa_data": [
    {
      "Question": "The monument is located in Japan.",
      "Question Type": "TF", 
      "Correct Answer": "False"
    }
  ]
}
```

## 🚀 Getting Started

### Quick Start
```python
# Load dataset metadata
import json
with open('unified_dataset_metadata.json', 'r') as f:
    metadata = json.load(f)
    
# Load IllusionBench QA data
with open('IllusionBench_Research_Dataset/qa_annotations.json', 'r') as f:
    qa_data = json.load(f)
    
print(f"Total QA pairs: {sum(len(item['qa_data']) for item in qa_data)}")
```

### Generate Synthetic Variations
```python
# Generate illusion variations
from Synthetic_Illusions.scripts.illusion_generator import IllusionGenerator

generator = IllusionGenerator()
generator.generate_all_illusions()
```

### Evaluation with IllusionBench
```python
# Run closed-book evaluation
python IllusionBench_Research_Dataset/Closed_inference.py \
  --model_name your_model \
  --json_file qa_annotations.json \
  --image_dir images/ \
  --output_file results/ \
  --api_key your_api_key
```

## 📊 Dataset Statistics

### Synthetic Illusions
- **Illusion Types**: 15 implemented, expandable to 50
- **Parameter Variations**: 100 per type
- **Total Synthetic Images**: 1,500+ (expandable to 5,000)
- **File Size**: ~50MB for base dataset

### IllusionBench Component  
- **Real Images**: 1,041 illusion images
- **QA Pairs**: 5,577 annotated questions
- **Categories**: 5 distinct types
- **Languages**: English annotations
- **File Size**: ~930MB total

## 🔧 Technical Requirements

### Dependencies
```bash
pip install pillow numpy datasets huggingface_hub
```

### System Requirements
- **Python**: 3.7+
- **RAM**: 4GB+ for full dataset
- **Storage**: 1GB+ free space
- **GPU**: Optional, for AI model inference

## 📄 License & Attribution

### License Information
- **Synthetic Illusions**: CC BY-SA 4.0 (freely usable with attribution)
- **IllusionBench Data**: Original research dataset license
- **Combined Dataset**: Mixed license - see individual components

### Citation
```bibtex
@dataset{unified_illusion_2025,
  title={Unified Optical Illusion Research Dataset},
  author={Visual Perception Research Team},
  year={2025},
  publisher={Research Dataset},
  note={Combined synthetic and real-world illusion dataset}
}

@article{illusionbench_2025,
  title={IllusionBench: A Large-scale and Comprehensive Benchmark for Visual Illusion Understanding in Vision-Language Models},
  author={Zhang, Yiming and Zhang, Zicheng and Wei, Xinyi and Liu, Xiaohong and Zhai, Guangtao and Min, Xiongkuo},
  journal={arXiv preprint arXiv:2501.00848},
  year={2025}
}
```

## 🤝 Contributing

We welcome contributions to expand and improve this dataset:

1. **Add New Illusion Types**: Implement generators for additional illusions
2. **Improve Annotations**: Enhance metadata and descriptions
3. **Create Evaluation Metrics**: Develop better assessment protocols
4. **Documentation**: Improve documentation and examples

### Development Setup
```bash
git clone <repository-url>
cd Unified_Illusion_Dataset
pip install -r requirements.txt
python -m pytest tests/  # Run tests
```

## 📞 Contact & Support

- **Issues**: Report bugs and feature requests via GitHub issues
- **Discussions**: Join discussions about optical illusion research
- **Collaboration**: Contact research team for collaboration opportunities

## 🔄 Version History

- **v1.0** (2025-01): Initial unified dataset release
  - Combined synthetic and IllusionBench datasets
  - English annotations throughout
  - Comprehensive metadata and documentation

## 🎓 Educational Resources

### Related Research
- [Visual Perception and Illusions](https://example.com/visual-perception)
- [AI Model Evaluation on Visual Tasks](https://example.com/ai-evaluation)
- [Optical Illusion Psychology](https://example.com/illusion-psychology)

### Tutorials
- [Working with Optical Illusion Data](tutorials/basic_usage.md)
- [Training Vision Models on Illusions](tutorials/model_training.md)
- [Creating Custom Illusion Generators](tutorials/custom_generators.md)

---

**Happy researching with optical illusions! 👁️✨**