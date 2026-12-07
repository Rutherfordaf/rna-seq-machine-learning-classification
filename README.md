# rna-seq-machine-learning-classification

Tumor-Educated Platelet RNA-seq Cancer Classification
An end-to-end data science workflow using public RNA-seq data from GEO accession GSE68086 to identify transcriptomic differences between cancer and healthy samples and develop machine learning classifiers for cancer detection.

Overview
Tumor-educated platelets (TEPs) undergo transcriptional changes in response to cancer and have been proposed as a potential liquid-biopsy platform. This project reanalyzes the GSE68086 cohort using a reproducible Python-based workflow encompassing RNA-seq quality control, differential expression analysis, pathway enrichment, and machine learning classification.

The primary objective was to determine whether platelet RNA expression profiles could distinguish cancer patients from healthy controls while accounting for technical factors such as sequencing batch effects.

Key Questions
Can platelet RNA expression profiles distinguish cancer from healthy samples?
Which genes show the strongest differential expression between cohorts?
What biological pathways are associated with these transcriptomic changes?
How well do supervised machine learning models perform on unseen samples?
Is predictive performance robust to potential batch effects?
Workflow
Data Acquisition
Public RNA-seq count matrix from GEO (GSE68086)
Clinical metadata integration
Gene annotation mapping
Quality Control
Data integrity validation
Library size assessment
Gene biotype characterization
Low-count gene filtering
Exploratory Analysis
DESeq2 normalization
Principal component analysis (PCA)
Sample correlation analysis
Batch effect assessment
Statistical Analysis
Differential expression using PyDESeq2
Multiple-testing correction
Effect size estimation
Functional Interpretation
Gene set enrichment analysis (GSEA)
Over-representation analysis (ORA)
Hallmark, GO, and KEGG pathway analysis
Machine Learning
Leakage-free train/test separation
Stratified cross-validation
Logistic Regression
Random Forest
Support Vector Machine (SVM)
Model comparison and evaluation
Batch sensitivity analysis
Key Results
Metric	Result
Samples	285
Filtered Genes	6,958
Differentially Expressed Genes (FDR < 0.05)	4,894
Best Cross-Validated ROC AUC	0.952
Held-Out Test ROC AUC	0.976
Key findings include:

Strong transcriptomic separation between cancer and healthy samples.
Robust classifier performance on an independent held-out test set.
Predictive performance remained high after restricting analyses to less-confounded sequencing batches.
Differential expression and enrichment analyses identified broad biological differences between cohorts.
Repository Structure
├── notebooks/
│   └── TEP_DE_ML_analysis.ipynb
│
├── reports/
│   └── TEP_DE_ML_analysis.html
│
├── scripts/
│   ├── download_data.py
│   └── run_notebook.py
│
├── src/
│   ├── io.py
│   ├── preprocessing.py
│   ├── differential_expression.py
│   ├── modeling.py
│   └── visualization.py
│
├── figures/
├── results/
│
├── requirements.txt
├── README.md
└── LICENSE
Technologies
Python
pandas
NumPy
scikit-learn
PyDESeq2
gseapy
matplotlib
seaborn
Reproducibility
The workflow supports reproducible execution through:

Automated data acquisition
Fixed random seeds
Version-controlled dependencies
End-to-end notebook execution
Exported figures and results
Example commands:

python scripts/download_data.py
python scripts/run_notebook.py
Limitations
Performance estimates are based on a single public cohort.
Sequencing batch and collection center are partially confounded.
Independent external validation would be required before clinical use.
Functional enrichment analyses describe transcriptomic patterns and should not be interpreted as direct measurements of tumor biology.
Author
Alex Rutherford

Bioinformatics • Machine Learning • Computational Biology • Data Science

LinkedIn: https://linkedin.com/in/AlexFRutherford
