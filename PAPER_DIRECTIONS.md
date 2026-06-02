# 第一篇论文方向选择

## 推荐方向 A：医学 VQA 多模型评测与提示增强

**题目草案：**  
Low-Cost Evaluation and Prompt Enhancement of Open-Source Multimodal Large Language Models for Medical Visual Question Answering

**适合先做的原因：**

- 数据集清楚：SLAKE、VQA-RAD、PathVQA 可以先跑起来。
- 贡献容易成立：多模型对比、提示增强、答案标准化、错误分析。
- 不需要训练新大模型，适合先把 Prism + Git + LaTeX + 实验记录流程跑通。
- 后续可以迁移到搜广推里的“图文理解 + 排序/推荐”问题。

**风险：**

- 结果可能不够强，所以论文重点要放在稳定评测和错误分析，而不是夸模型效果。
- 医学场景要避免诊断式夸张表达。

## 备选方向 B：医学 VQA 拒答与不确定性校准

**题目草案：**  
When Should Multimodal Models Refuse? A Low-Cost Study of Uncertainty and Abstention in Medical Visual Question Answering

**适合的情况：**

- 如果你想让论文更有“方法问题”，可以研究模型什么时候不该回答。
- 可以围绕拒答、谨慎回答、错误置信度做分析。

**风险：**

- 需要重新设计标注或规则，成稿速度比方向 A 慢。
- 评测标准更难讲清楚。

## 备选方向 C：医学图像问答中的错误类型与安全风险分析

**题目草案：**  
Failure Patterns of Open-Source Multimodal Large Language Models in Medical Visual Question Answering

**适合的情况：**

- 如果实验结果提升不明显，可以转成“失败案例和风险分析”论文。
- 更重视人工检查和案例分类。

**风险：**

- 需要较多人工审查案例。
- 如果没有清晰分类体系，容易变成普通观察报告。

## 暂缓方向 D：搜广推多模态增强

**题目草案：**  
Multimodal Large Language Model Enhanced Product Representation for Recommendation and Advertising

**为什么暂缓：**

- 公开数据、指标复现和工程复杂度更高。
- 适合作为第二篇，在医学 VQA 流程跑通之后复用。

## 当前建议

先选方向 A。它最适合作为第一篇，因为它能最快验证整套本地写作、实验、引用、图表和 LaTeX 编译流程。

