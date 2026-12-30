import re

tex_path = "/home/tanishq/Projects/Onion_grading_new/docs/CSE471_PROJECT_REPORT.tex"
with open(tex_path, "r", encoding="utf-8") as f:
    text = f.read()

# Define targets to inject at headings
targets = [
    # Prelims
    (r"\\thispagestyle\{empty\}", r"\\hypertarget{sec:cover}{}\\thispagestyle{empty}"),
    (r"\\section\*\{Acknowledgement\}", r"\\hypertarget{sec:ack}{}\\section*{Acknowledgement}"),
    (r"\\section\*\{Candidate's Declaration\}", r"\\hypertarget{sec:decl}{}\\section*{Candidate's Declaration}"),
    (r"\\section\*\{Index \\& Table of Contents\}", r"\\hypertarget{sec:index}{}\\section*{Index \\& Table of Contents}"),
    
    # Chapter 1
    (r"\\section\{1\. Problem Formulation \\& Macroeconomic Motivation\}", r"\\hypertarget{sec:ch1}{}\\section{1. Problem Formulation \\& Macroeconomic Motivation}"),
    (r"\\subsection\{1\.1 Macroeconomic Criticality \\& Procurement Volatility\}", r"\\hypertarget{sec:ch1_1}{}\\subsection{1.1 Macroeconomic Criticality \\& Procurement Volatility}"),
    (r"\\subsection\{1\.2 The Systemic Breakdown of Manual Mandi Inspection\}", r"\\hypertarget{sec:ch1_2}{}\\subsection{1.2 The Systemic Breakdown of Manual Mandi Inspection}"),
    (r"\\subsection\{1\.3 Formal Problem Statement\}", r"\\hypertarget{sec:ch1_3}{}\\subsection{1.3 Formal Problem Statement}"),
    (r"\\subsection\{1\.4 Key Performance Objectives\}", r"\\hypertarget{sec:ch1_4}{}\\subsection{1.4 Key Performance Objectives}"),
    (r"\\label\{tab:problem_comparison\}", r"\\hypertarget{tab:1_1}{}\\label{tab:problem_comparison}"),

    # Chapter 2
    (r"\\section\{2\. State-of-the-Art Literature Review \\& Critical Gaps\}", r"\\hypertarget{sec:ch2}{}\\section{2. State-of-the-Art Literature Review \\& Critical Gaps}"),
    (r"\\subsection\{2\.1 Critical Examination of Recent IEEE Literature\}", r"\\hypertarget{sec:ch2_1}{}\\subsection{2.1 Critical Examination of Recent IEEE Literature}"),
    (r"\\subsection\{2\.2 Consolidated State-of-the-Art Benchmarking Matrix\}", r"\\hypertarget{sec:ch2_2}{}\\subsection{2.2 Consolidated State-of-the-Art Benchmarking Matrix}"),
    (r"\\subsection\{2\.3 Identified Research Gaps Addressed\}", r"\\hypertarget{sec:ch2_3}{}\\subsection{2.3 Identified Research Gaps Addressed}"),
    (r"\\label\{tab:sota_matrix\}", r"\\hypertarget{tab:2_1}{}\\label{tab:sota_matrix}"),

    # Chapter 3
    (r"\\section\{3\. Proposed Decoupled Two-Stage Solution \\& Core Innovations\}", r"\\hypertarget{sec:ch3}{}\\section{3. Proposed Decoupled Two-Stage Solution \\& Core Innovations}"),
    (r"\\subsection\{3\.1 The Spatial Scale Mismatch Principle \(Why Decouple\?\) \}", r"\\hypertarget{sec:ch3_1}{}\\subsection{3.1 The Spatial Scale Mismatch Principle (Why Decouple?)}"),
    (r"\\subsection\{3\.2 Mathematical Formulation of the Decoupled Architecture\}", r"\\hypertarget{sec:ch3_2}{}\\subsection{3.2 Mathematical Formulation of the Decoupled Architecture}"),
    (r"\\subsection\{3\.3 Computational Efficiency \\& Latency Advantage\}", r"\\hypertarget{sec:ch3_3}{}\\subsection{3.3 Computational Efficiency \\& Latency Advantage}"),
    (r"\\label\{fig:comparison_old_vs_new\}", r"\\hypertarget{fig:3_1}{}\\label{fig:comparison_old_vs_new}"),

    # Chapter 4
    (r"\\section\{4\. End-to-End Pipeline Architecture \\& Component-by-Component Rationale\}", r"\\hypertarget{sec:ch4}{}\\section{4. End-to-End Pipeline Architecture \\& Component-by-Component Rationale}"),
    (r"\\subsection\{4\.1 Complete Architectural Flowchart\}", r"\\hypertarget{sec:ch4_1}{}\\subsection{4.1 Complete Architectural Flowchart}"),
    (r"\\subsection\{4\.2 Exhaustive Functional Justification of Every Pipeline Component\}", r"\\hypertarget{sec:ch4_2}{}\\subsection{4.2 Exhaustive Functional Justification of Every Pipeline Component}"),
    (r"\\label\{fig:pipeline_architecture\}", r"\\hypertarget{fig:4_1}{}\\label{fig:pipeline_architecture}"),

    # Chapter 5
    (r"\\section\{5\. Deep Learning Neural Network Architectures \\& Layer Profiling\}", r"\\hypertarget{sec:ch5}{}\\section{5. Deep Learning Neural Network Architectures \\& Layer Profiling}"),
    (r"\\subsection\{5\.1 Stage 1 Architecture: \\\\texttt\{YOLOv8n-seg\} Instance Segmentation\}", r"\\hypertarget{sec:ch5_1}{}\\subsection{5.1 Stage 1 Architecture: \\texttt{YOLOv8n-seg} Instance Segmentation}"),
    (r"\\subsection\{5\.2 Stage 2 Architecture: \\\\texttt\{YOLOv8n-cls\} Defect Classification\}", r"\\hypertarget{sec:ch5_2}{}\\subsection{5.2 Stage 2 Architecture: \\texttt{YOLOv8n-cls} Defect Classification}"),
    (r"\\subsection\{5\.3 Multi-Task Loss Functions\}", r"\\hypertarget{sec:ch5_3}{}\\subsection{5.3 Multi-Task Loss Functions}"),
    (r"\\label\{tab:model_specs\}", r"\\hypertarget{tab:5_1}{}\\label{tab:model_specs}"),

    # Chapter 6
    (r"\\section\{6\. Mathematical Foundations of Optical Metrology \\& Calibration\}", r"\\hypertarget{sec:ch6}{}\\section{6. Mathematical Foundations of Optical Metrology \\& Calibration}"),
    (r"\\subsection\{6\.1 Planar Perspective Homography Matrix Formulation\}", r"\\hypertarget{sec:ch6_1}{}\\subsection{6.1 Planar Perspective Homography Matrix Formulation}"),
    (r"\\subsection\{6\.2 Optical Tilt Angle Derivation\}", r"\\hypertarget{sec:ch6_2}{}\\subsection{6.2 Optical Tilt Angle Derivation}"),
    (r"\\subsection\{6\.3 Height-Above-Plane Focal Correction\}", r"\\hypertarget{sec:ch6_3}{}\\subsection{6.3 Height-Above-Plane Focal Correction}"),
    (r"\\subsection\{6\.4 Conic Ellipse Fitting \\& Prolate Spheroid Volumetric Weight\}", r"\\hypertarget{sec:ch6_4}{}\\subsection{6.4 Conic Ellipse Fitting \\& Prolate Spheroid Volumetric Weight}"),
    (r"\\subsection\{6\.5 Modified CIELAB Perceptual Color Blemish Quantification\}", r"\\hypertarget{sec:ch6_5}{}\\subsection{6.5 Modified CIELAB Perceptual Color Blemish Quantification}"),

    # Chapter 7
    (r"\\section\{7\. Regulatory Standards Integration \\& Statutory Rule Engine\}", r"\\hypertarget{sec:ch7}{}\\section{7. Regulatory Standards Integration \\& Statutory Rule Engine}"),
    (r"\\subsection\{7\.1 Department of Consumer Affairs \(DoCA\) Buffer Stock Mandates\}", r"\\hypertarget{sec:ch7_1}{}\\subsection{7.1 Department of Consumer Affairs (DoCA) Buffer Stock Mandates}"),
    (r"\\subsection\{7\.2 The 2026 Regulatory Policy Shift\}", r"\\hypertarget{sec:ch7_2}{}\\subsection{7.2 The 2026 Regulatory Policy Shift}"),
    (r"\\subsection\{7\.3 Calibrated Confidence Dual-Gating Logic\}", r"\\hypertarget{sec:ch7_3}{}\\subsection{7.3 Calibrated Confidence Dual-Gating Logic}"),
    (r"\\subsection\{7\.4 Hierarchical AGMARK Commercial Tier Classification\}", r"\\hypertarget{sec:ch7_4}{}\\subsection{7.4 Hierarchical AGMARK Commercial Tier Classification}"),
    (r"\\label\{tab:doca_standards\}", r"\\hypertarget{tab:7_1}{}\\label{tab:doca_standards}"),

    # Chapter 8
    (r"\\section\{8\. Empirical Experimental Results \\& Benchmark Verification\}", r"\\hypertarget{sec:ch8}{}\\section{8. Empirical Experimental Results \\& Benchmark Verification}"),
    (r"\\subsection\{8\.1 Quantitative Model Evaluation Metrics\}", r"\\hypertarget{sec:ch8_1}{}\\subsection{8.1 Quantitative Model Evaluation Metrics}"),
    (r"\\subsection\{8\.2 Empirical Real-World Intake Validation Across Official Test Presets\}", r"\\hypertarget{sec:ch8_2}{}\\subsection{8.2 Empirical Real-World Intake Validation Across Official Test Presets}"),
    (r"\\subsection\{8\.3 Non-Contact Metrology Accuracy Verification\}", r"\\hypertarget{sec:ch8_3}{}\\subsection{8.3 Non-Contact Metrology Accuracy Verification}"),
    (r"\\label\{fig:confusion_matrices\}", r"\\hypertarget{fig:8_1}{}\\label{fig:confusion_matrices}"),
    (r"\\label\{tab:presets_validation\}", r"\\hypertarget{tab:8_1}{}\\label{tab:presets_validation}"),

    # Chapter 9
    (r"\\section\{9\. System Implementation, Edge Deployment \\& Conclusion\}", r"\\hypertarget{sec:ch9}{}\\section{9. System Implementation, Edge Deployment \\& Conclusion}"),
    (r"\\subsection\{9\.1 Production Software Engineering \\& Monorepo Architecture\}", r"\\hypertarget{sec:ch9_1}{}\\subsection{9.1 Production Software Engineering \\& Monorepo Architecture}"),
    (r"\\subsection\{9\.2 Edge Embedded Device Hardware Profiling\}", r"\\hypertarget{sec:ch9_2}{}\\subsection{9.2 Edge Embedded Device Hardware Profiling}"),
    (r"\\subsection\{9\.3 Project Conclusion \\& Future Research Directions\}", r"\\hypertarget{sec:ch9_3}{}\\subsection{9.3 Project Conclusion \\& Future Research Directions}"),
    (r"\\subsection\{9\.4 Formal IEEE Academic References\}", r"\\hypertarget{sec:ch9_4}{}\\subsection{9.4 Formal IEEE Academic References}"),
    (r"\\label\{tab:edge_benchmarks\}", r"\\hypertarget{tab:9_1}{}\\label{tab:edge_benchmarks}")
]

for pat, repl in targets:
    if re.search(pat, text):
        text = re.sub(pat, repl, text, count=1)
    else:
        print(f"Warning: pattern not matched: {pat}")

# Now build the interactive Index table using \hyperlink
interactive_index_table = r"""\begin{tabularx}{\textwidth}{p{0.14\textwidth} X p{0.12\textwidth}}
\toprule
\textbf{Chapter} & \textbf{Title / Subject Matter (Click to Jump)} & \textbf{Page No.} \\
\midrule
\rowcolor{gray!08}
--- & \hyperlink{sec:cover}{\textbf{Cover Page \& Student Verification Metadata}} & \hyperlink{sec:cover}{\textbf{1}} \\
--- & \hyperlink{sec:ack}{\textbf{Acknowledgement \& Candidate's Declaration}} & \hyperlink{sec:ack}{\textbf{2}} \\
\rowcolor{gray!08}
--- & \hyperlink{sec:index}{\textbf{Index \& Table of Contents}} & \hyperlink{sec:index}{\textbf{3}} \\
\midrule
\textbf{Chapter 1} & \hyperlink{sec:ch1}{\textbf{Problem Formulation \& Macroeconomic Motivation}} & \hyperlink{sec:ch1}{\textbf{4}} \\
& \hyperlink{sec:ch1_1}{1.1 Macroeconomic Criticality \& Procurement Volatility} & \hyperlink{sec:ch1_1}{4} \\
& \hyperlink{sec:ch1_2}{1.2 The Systemic Breakdown of Manual Mandi Inspection} & \hyperlink{sec:ch1_2}{4} \\
& \hyperlink{sec:ch1_3}{1.3 Formal Problem Statement} & \hyperlink{sec:ch1_3}{4} \\
& \hyperlink{sec:ch1_4}{1.4 Key Performance Objectives} & \hyperlink{sec:ch1_4}{4} \\
\midrule
\rowcolor{gray!08}
\textbf{Chapter 2} & \hyperlink{sec:ch2}{\textbf{State-of-the-Art Literature Review \& Critical Gaps}} & \hyperlink{sec:ch2}{\textbf{5}} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch2_1}{2.1 Critical Examination of Recent IEEE Literature} & \hyperlink{sec:ch2_1}{5} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch2_2}{2.2 Consolidated State-of-the-Art Benchmarking Matrix} & \hyperlink{sec:ch2_2}{5} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch2_3}{2.3 Identified Research Gaps Addressed} & \hyperlink{sec:ch2_3}{5} \\
\midrule
\textbf{Chapter 3} & \hyperlink{sec:ch3}{\textbf{Proposed Decoupled Two-Stage Solution \& Core Innovations}} & \hyperlink{sec:ch3}{\textbf{6}} \\
& \hyperlink{sec:ch3_1}{3.1 The Spatial Scale Mismatch Principle (Why Decouple?)} & \hyperlink{sec:ch3_1}{6} \\
& \hyperlink{sec:ch3_2}{3.2 Mathematical Formulation of the Decoupled Architecture} & \hyperlink{sec:ch3_2}{6} \\
& \hyperlink{sec:ch3_3}{3.3 Computational Efficiency \& Latency Advantage} & \hyperlink{sec:ch3_3}{6} \\
\midrule
\rowcolor{gray!08}
\textbf{Chapter 4} & \hyperlink{sec:ch4}{\textbf{End-to-End Pipeline Architecture \& Component Rationale}} & \hyperlink{sec:ch4}{\textbf{7}} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch4_1}{4.1 Complete Architectural Flowchart} & \hyperlink{sec:ch4_1}{7} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch4_2}{4.2 Functional Justification of Every Pipeline Component} & \hyperlink{sec:ch4_2}{7} \\
\midrule
\textbf{Chapter 5} & \hyperlink{sec:ch5}{\textbf{Deep Learning Neural Network Architectures \& Layer Profiling}} & \hyperlink{sec:ch5}{\textbf{8}} \\
& \hyperlink{sec:ch5_1}{5.1 Stage 1 Architecture: \texttt{YOLOv8n-seg} Instance Segmentation} & \hyperlink{sec:ch5_1}{8} \\
& \hyperlink{sec:ch5_2}{5.2 Stage 2 Architecture: \texttt{YOLOv8n-cls} Defect Classification} & \hyperlink{sec:ch5_2}{8} \\
& \hyperlink{sec:ch5_3}{5.3 Multi-Task Loss Functions} & \hyperlink{sec:ch5_3}{8} \\
\midrule
\rowcolor{gray!08}
\textbf{Chapter 6} & \hyperlink{sec:ch6}{\textbf{Mathematical Foundations of Optical Metrology \& Calibration}} & \hyperlink{sec:ch6}{\textbf{9}} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch6_1}{6.1 Planar Perspective Homography Matrix Formulation} & \hyperlink{sec:ch6_1}{9} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch6_2}{6.2 Optical Tilt Angle Derivation} & \hyperlink{sec:ch6_2}{9} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch6_3}{6.3 Height-Above-Plane Focal Correction} & \hyperlink{sec:ch6_3}{9} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch6_4}{6.4 Conic Ellipse Fitting \& Prolate Spheroid Volumetric Weight} & \hyperlink{sec:ch6_4}{9} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch6_5}{6.5 Modified CIELAB Perceptual Color Blemish Quantification} & \hyperlink{sec:ch6_5}{9} \\
\midrule
\textbf{Chapter 7} & \hyperlink{sec:ch7}{\textbf{Regulatory Standards Integration \& Statutory Rule Engine}} & \hyperlink{sec:ch7}{\textbf{10}} \\
& \hyperlink{sec:ch7_1}{7.1 Department of Consumer Affairs (DoCA) Buffer Stock Mandates} & \hyperlink{sec:ch7_1}{10} \\
& \hyperlink{sec:ch7_2}{7.2 The 2026 Regulatory Policy Shift} & \hyperlink{sec:ch7_2}{10} \\
& \hyperlink{sec:ch7_3}{7.3 Calibrated Confidence Dual-Gating Logic} & \hyperlink{sec:ch7_3}{10} \\
& \hyperlink{sec:ch7_4}{7.4 Hierarchical AGMARK Commercial Tier Classification} & \hyperlink{sec:ch7_4}{10} \\
\midrule
\rowcolor{gray!08}
\textbf{Chapter 8} & \hyperlink{sec:ch8}{\textbf{Empirical Experimental Results \& Benchmark Verification}} & \hyperlink{sec:ch8}{\textbf{11}} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch8_1}{8.1 Quantitative Model Evaluation Metrics} & \hyperlink{sec:ch8_1}{11} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch8_2}{8.2 Empirical Real-World Intake Validation Across Official Test Presets} & \hyperlink{sec:ch8_2}{11} \\
\rowcolor{gray!08}
& \hyperlink{sec:ch8_3}{8.3 Non-Contact Metrology Accuracy Verification} & \hyperlink{sec:ch8_3}{11} \\
\midrule
\textbf{Chapter 9} & \hyperlink{sec:ch9}{\textbf{System Implementation, Edge Deployment \& Conclusion}} & \hyperlink{sec:ch9}{\textbf{12}} \\
& \hyperlink{sec:ch9_1}{9.1 Production Software Engineering \& Monorepo Architecture} & \hyperlink{sec:ch9_1}{12} \\
& \hyperlink{sec:ch9_2}{9.2 Edge Embedded Device Hardware Profiling} & \hyperlink{sec:ch9_2}{12} \\
& \hyperlink{sec:ch9_3}{9.3 Project Conclusion \& Future Research Directions} & \hyperlink{sec:ch9_3}{12} \\
& \hyperlink{sec:ch9_4}{9.4 Formal IEEE Academic References} & \hyperlink{sec:ch9_4}{12} \\
\bottomrule
\end{tabularx}"""

# Replace the old index table with the interactive version
old_table_match = re.search(r"\\begin\{tabularx\}\{\\textwidth\}\{p\{0\.14\\textwidth\} X p\{0\.12\\textwidth\}\}.*?\\end\{tabularx\}", text, re.DOTALL)
if old_table_match:
    text = text[:old_table_match.start()] + interactive_index_table + text[old_table_match.end():]
    print("Replaced Index table with interactive hyperlinked version.")
else:
    print("Old table not matched for replacement!")

with open(tex_path, "w", encoding="utf-8") as f:
    f.write(text)

print("Saved interactive LaTeX file!")
