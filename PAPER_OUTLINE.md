# First Paper Outline

## Working Title

Low-Cost Evaluation and Prompt Enhancement of Open-Source Multimodal Large Language Models for Medical Visual Question Answering

## Core Question

Without training a new model or using large compute resources, how well can open-source multimodal large language models answer medical image questions, and can simple prompt enhancement make their answers more reliable?

## Positioning

This is an application-oriented empirical paper. It should not claim to introduce a new foundation model. The paper should focus on controlled evaluation, reproducibility, prompt comparison, answer normalization, and manually checked error analysis.

## Candidate Models

- Qwen2.5-VL
- InternVL3 or InternVL3.5
- LLaVA-OneVision
- Optional if resources allow: MiniCPM-V, Phi Vision, Gemma Vision

## Candidate Datasets

- Primary: SLAKE, VQA-RAD, PathVQA
- Backup or extension: PMC-VQA, MIMIC-CXR-VQA, Kvasir-VQA-x1

## Chapter Outline

1. Introduction
   - Explain why medical visual question answering matters.
   - Explain why open-source multimodal models are worth evaluating.
   - Explain why low-cost evaluation is useful for researchers with limited compute.
   - State contributions: multi-model evaluation, prompt enhancement, answer normalization, and error analysis.

2. Related Work
   - Open-source multimodal large language models.
   - Medical visual question answering datasets.
   - Low-cost evaluation and prompt engineering.

3. Method
   - Unified input format: image, question, reference answer, dataset name, optional question type.
   - Baseline prompt and enhanced prompt.
   - Answer normalization and metric calculation.
   - Error categories: visual misrecognition, terminology mismatch, unsupported certainty, incomplete answer, and format mismatch.

4. Experiments
   - Dataset split and preprocessing.
   - Model inference setting.
   - Main comparison table.
   - Prompt enhancement comparison.
   - Ablation study.
   - Representative success and failure cases.

5. Discussion
   - What current models can answer reliably.
   - Where prompt enhancement helps.
   - Where models remain unsafe or unstable.
   - Practical limits of using general multimodal models in medical scenarios.

6. Conclusion
   - Summarize verified findings.
   - State that all numerical claims depend on completed experiments.
   - Point to future transfer of the same workflow to search, recommendation, and advertising.

## Minimum Completion Standard

- At least two public datasets.
- At least three open-source multimodal models.
- At least one prompt enhancement ablation.
- Manual error analysis with representative cases.
- All references verified through DOI, arXiv, publisher page, OpenAlex, or Semantic Scholar.
- IEEE PDF compiles locally through the Prism + Git + LaTeX workflow.

