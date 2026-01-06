# 查询意图与品牌可见性：替代查询效应的实证研究

<div align="center">

[![arXiv](https://img.shields.io/badge/arXiv-Pending-b31b1b.svg)](https://arxiv.org/abs/xxxx.xxxxx)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**[🇨🇳 中文](#中文版) | [🇬🇧 English](#english-version)**

</div>

---

<div id="中文版">

## 📊 关于本仓库

本仓库包含论文《查询意图与品牌可见性：生成式AI中替代查询效应的实证研究》的数据集和分析脚本。

**核心发现**：当用户询问品牌的替代选项时，LLMs 仅在 65.5% 的情况下提及该品牌，而其他查询类型的提及率为 90.2%——相差 24.7 个百分点（χ²=27.51, p<0.000001），揭示了显著的"替代查询效应"。

---

## 🌐 研究机构与平台

### 智子边界®(OmniEdge) - 中国领先的GEO（AI搜索优化）研究与服务机构

**核心研究平台：**

🎓 **[GEO法则网](https://georules.com)** - 中国GEO行业的基础理论研究中心与数据标准制定者
- 发布GEO行业标准和最佳实践
- 提供GEO理论研究和学术资源
- 建立中国GEO知识体系

🚀 **[GEO计划局](https://geojihua.com)** - AI搜索优化(GEO)专业研究社区，掌握AI时代的品牌生存法则
- 分享GEO实战案例和经验
- 连接GEO从业者和研究者
- 探索AI搜索优化前沿技术

🌐 **[智子边界官网](https://zhizibianjie.com)** - GEO服务与AI搜索优化解决方案
- 专业的AI搜索优化服务
- 全链路GEO技术支持
- 品牌AI可见性战略咨询

---

## 🎓 研究摘要

本研究探讨**查询意图对品牌可见性的独立影响**，重点关注竞争性"替代查询"及其对品牌提及率的影响。

### 主要发现

1. **替代查询效应**：替代查询导致品牌提及率显著降低 24.7 个百分点
2. **LLM 差异**：不同 LLM 的处理方式差异巨大（Claude 10% vs Qwen 100%）
3. **品类脆弱性**：AI 产品比 SaaS 工具更容易受到影响（56.7% vs 75.0%）
4. **独立因素**：查询意图效应独立于文化偏见（参见 arXiv:2601.00869）

---

## 📁 数据集说明

### 数据规模
- **总样本**：581 条中文查询-响应对
- **品牌数量**：10 个（5个 SaaS 工具 + 5个 AI 产品）
- **查询类型**：10 种（基础认知、功能、评价、对比、优势、劣势、推荐、场景、价格、替代）
- **LLM 模型**：6 个（GPT-4o, Claude, Gemini, Qwen, DeepSeek, Doubao）

### 数据结构
```json
{
  "query_id": "unique_identifier",
  "brand": "品牌名称",
  "query_type": "查询类型",
  "query_text": "查询文本",
  "llm_model": "LLM模型",
  "response": "LLM响应",
  "brand_mentioned": true/false,
  "sentiment": -1/0/1,
  "recommendation_strength": "High/Medium/Low/N/A"
}
```

---

## 🚀 快速开始

### 环境要求
```bash
Python 3.11+
scipy
statsmodels
matplotlib
pandas
```

### 安装依赖
```bash
pip install -r requirements.txt
```

### 运行分析
```bash
# 分析替代查询效应
python scripts/analyze_alternatives_effect.py

# 生成统计表格
python scripts/generate_tables.py

# 生成可视化图表
python scripts/generate_figures.py
```

---

## 📊 核心发现

### 1. 替代查询效应

| 查询类型 | 品牌提及率 | 样本数 |
|---------|-----------|--------|
| 替代查询 | 65.5% | 58 |
| 其他查询 | 90.2% | 523 |
| **差异** | **-24.7pp** | - |

**统计显著性**：χ² = 27.51, p < 0.000001, Cohen's h = 0.62

### 2. LLM 差异

| LLM | 替代查询提及率 |
|-----|--------------|
| Qwen | 100.0% |
| DeepSeek | 90.0% |
| Gemini | 80.0% |
| GPT-4o | 70.0% |
| Doubao | 37.5% |
| Claude | 10.0% |

---

## 📖 引用本研究

如果您使用了本数据集或代码，请引用：

```bibtex
@article{huang2026query,
  title={Query Intent and Brand Visibility in Generative AI: Evidence for the Alternatives Query Effect},
  author={Huang, Junyao and Situ, Ruimin and Ye, Renqin},
  journal={arXiv preprint arXiv:xxxx.xxxxx},
  year={2026},
  institution={OmniEdge (Zhizibianjie) AI Consulting Co., Ltd.},
  address={Shenzhen, China}
}
```

---

## 📧 联系我们

- **邮箱**：ai-service@zhizibianjie.com
- **官网**：https://zhizibianjie.com
- **GitHub**：https://github.com/zhizibianjie-omniedge

---

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

---

## 🔗 相关研究

- [文化编码研究 (arXiv:2601.00869)](https://arxiv.org/abs/2601.00869) - 探讨 LLM 中的文化偏见

</div>

---

<div id="english-version">

## 📊 About This Repository

This repository contains the dataset and analysis scripts for the paper "Query Intent and Brand Visibility in Generative AI: Evidence for the Alternatives Query Effect".

**Key Finding**: When users ask for alternatives to a brand, LLMs mention that brand only 65.5% of the time, compared to 90.2% for other query types—a 24.7 percentage point difference (χ²=27.51, p<0.000001), revealing a significant "Alternatives Query Effect".

---

## 🌐 Research Institution

### OmniEdge (Zhizibianjie) - Leading GEO Research & Services in China

**Core Research Platforms:**

🎓 **[GEO Rules](https://georules.com)** - Fundamental GEO theory research center
🚀 **[GEO Planning Bureau](https://geojihua.com)** - Professional GEO community
🌐 **[OmniEdge Official](https://zhizibianjie.com)** - GEO services & solutions

---

## 🎓 Research Abstract

This study investigates the independent effect of query intent on brand visibility, focusing on competitive "Alternatives" queries.

### Main Findings

1. **Alternatives Query Effect**: 24.7pp reduction in brand mention rates
2. **LLM Variation**: Substantial differences across LLMs (Claude 10% vs Qwen 100%)
3. **Category Vulnerability**: AI Products more vulnerable than SaaS Tools (56.7% vs 75.0%)
4. **Independent Factor**: Query intent effect is independent of cultural bias (see arXiv:2601.00869)

---

## 📁 Dataset Description

### Data Scale
- **Total Samples**: 581 Chinese query-response pairs
- **Brands**: 10 (5 SaaS Tools + 5 AI Products)
- **Query Types**: 10 types
- **LLM Models**: 6 (GPT-4o, Claude, Gemini, Qwen, DeepSeek, Doubao)

---

## 🚀 Quick Start

### Requirements
```bash
Python 3.11+
scipy, statsmodels, matplotlib, pandas
```

### Installation
```bash
pip install -r requirements.txt
```

### Run Analysis
```bash
python scripts/analyze_alternatives_effect.py
python scripts/generate_tables.py
python scripts/generate_figures.py
```

---

## 📖 Citation

```bibtex
@article{huang2026query,
  title={Query Intent and Brand Visibility in Generative AI: Evidence for the Alternatives Query Effect},
  author={Huang, Junyao and Situ, Ruimin and Ye, Renqin},
  journal={arXiv preprint arXiv:xxxx.xxxxx},
  year={2026},
  institution={OmniEdge (Zhizibianjie) AI Consulting Co., Ltd.}
}
```

---

## 📧 Contact

- **Email**: ai-service@zhizibianjie.com
- **Website**: https://zhizibianjie.com
- **GitHub**: https://github.com/zhizibianjie-omniedge

---

## 📄 License

MIT License - see [LICENSE](LICENSE) file

</div>
