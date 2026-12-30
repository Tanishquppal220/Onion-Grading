import re

tex_path = "/home/tanishq/Projects/Onion_grading_new/docs/CSE471_PROJECT_REPORT.tex"
with open(tex_path, "r", encoding="utf-8") as f:
    content = f.read()

# Remove the broken part if already partially added
# We can find the cover page end:
cover_end = r"""    {\large \textbf{School of Computer Science and Engineering}}\\[0.35cm]
    \includegraphics[width=0.68\textwidth,height=3.8cm,keepaspectratio]{figures/lpu_logo.png}
\end{center}
\clearpage"""

ch1_start = r"""% ==============================================================================
% PAGE 2: CHAPTER 1 - PROBLEM FORMULATION & MACROECONOMIC CONTEXT
% ==============================================================================
\section{1. Problem Formulation \& Macroeconomic Motivation}"""

new_sections = r"""% ==============================================================================
% PAGE 2: ACKNOWLEDGEMENT & CANDIDATE DECLARATION
% ==============================================================================
\section*{Acknowledgement}
\vspace{0.25cm}
I would like to express my profound gratitude and sincere appreciation to my respected course faculty and mentor, \textbf{Abhishek Tiwari (UID: 35064)}, Department of Computer Science and Engineering, Lovely Professional University, for his invaluable guidance, continuous encouragement, and constructive technical critique throughout the conception, mathematical derivation, and implementation of this course project for \textbf{CSE471: Computer Vision}. His insightful suggestions regarding spatial scale decoupling, optical homography rectification, and rigor in empirical evaluation were instrumental in shaping the architecture of this autonomous grading system.

I extend my heartfelt thanks to the \textbf{School of Computer Science and Engineering} and \textbf{Lovely Professional University, Punjab} for providing the state-of-the-art computational laboratories, GPU hardware acceleration infrastructure, and supportive academic ecosystem that enabled high-performance model training, ONNX profiling, and edge benchmarking.

I also acknowledge the invaluable contributions of the global open-source computer vision and precision agriculture research communities, particularly the developers and maintainers of \textit{Ultralytics YOLOv8}, \textit{OpenCV}, \textit{FastAPI}, and \textit{PyTorch}. Their open-source frameworks and reproducible benchmarks provided the essential building blocks upon which this research is established.

Finally, I express my sincere appreciation to my peers, family, and colleagues for their constant motivation, patience, and unwavering moral support during the intensive research, field data collection, and deployment phases of this project.

\vspace{0.8cm}
\begin{flushright}
    \textbf{Tanishq Uppal}\\
    Registration Number: 12404578\\
    B.Tech. Computer Science and Engineering\\
    School of Computer Science and Engineering\\
    Lovely Professional University, Punjab
\end{flushright}

\vspace{0.6cm}
\section*{Candidate's Declaration}
\vspace{0.2cm}
I hereby declare that the course project report entitled \textbf{``Onion Quality Assessment \& Autonomous Grading System''} submitted for the course \textbf{CSE471: Computer Vision} is an authentic record of original research and engineering work carried out by me under the supervision of \textbf{Abhishek Tiwari (UID: 35064)}. The matter embodied in this report has not been submitted elsewhere for the award of any other degree, diploma, or academic certificate. All references and citations from published literature have been duly credited.

\vspace{0.6cm}
\noindent\begin{tabular}{@{}ll@{}}
\textbf{Date:} 23 October 2026 \hspace{4cm} & \textbf{Signature of the Candidate:}\\[0.3cm]
\textbf{Place:} Phagwara, Punjab & \textbf{Tanishq Uppal (12404578)}
\end{tabular}

\clearpage

% ==============================================================================
% PAGE 3: INDEX & TABLE OF CONTENTS
% ==============================================================================
\section*{Index \& Table of Contents}
\vspace{0.2cm}

\begin{tabularx}{\textwidth}{p{0.14\textwidth} X p{0.12\textwidth}}
\toprule
\textbf{Chapter} & \textbf{Title / Subject Matter} & \textbf{Page No.} \\
\midrule
\rowcolor{gray!08}
--- & \textbf{Cover Page \& Student Verification Metadata} & \textbf{1} \\
--- & \textbf{Acknowledgement \& Candidate's Declaration} & \textbf{2} \\
\rowcolor{gray!08}
--- & \textbf{Index \& Table of Contents} & \textbf{3} \\
\midrule
\textbf{Chapter 1} & \textbf{Problem Formulation \& Macroeconomic Motivation} & \textbf{4} \\
& 1.1 Macroeconomic Criticality \& Procurement Volatility & 4 \\
& 1.2 The Systemic Breakdown of Manual Mandi Inspection & 4 \\
& 1.3 Formal Problem Statement & 4 \\
& 1.4 Key Performance Objectives & 4 \\
\midrule
\rowcolor{gray!08}
\textbf{Chapter 2} & \textbf{State-of-the-Art Literature Review \& Critical Gaps} & \textbf{5} \\
\rowcolor{gray!08}
& 2.1 Critical Examination of Recent IEEE Literature & 5 \\
\rowcolor{gray!08}
& 2.2 Consolidated State-of-the-Art Benchmarking Matrix & 5 \\
\rowcolor{gray!08}
& 2.3 Identified Research Gaps Addressed & 5 \\
\midrule
\textbf{Chapter 3} & \textbf{Proposed Decoupled Two-Stage Solution \& Core Innovations} & \textbf{6} \\
& 3.1 The Spatial Scale Mismatch Principle (Why Decouple?) & 6 \\
& 3.2 Mathematical Formulation of the Decoupled Architecture & 6 \\
& 3.3 Computational Efficiency \& Latency Advantage & 6 \\
\midrule
\rowcolor{gray!08}
\textbf{Chapter 4} & \textbf{End-to-End Pipeline Architecture \& Component-by-Component Rationale} & \textbf{7} \\
\rowcolor{gray!08}
& 4.1 Complete Architectural Flowchart & 7 \\
\rowcolor{gray!08}
& 4.2 Exhaustive Functional Justification of Every Pipeline Component & 7 \\
\midrule
\textbf{Chapter 5} & \textbf{Deep Learning Neural Network Architectures \& Layer Profiling} & \textbf{8} \\
& 5.1 Stage 1 Architecture: \texttt{YOLOv8n-seg} Instance Segmentation & 8 \\
& 5.2 Stage 2 Architecture: \texttt{YOLOv8n-cls} Defect Classification & 8 \\
& 5.3 Multi-Task Loss Functions & 8 \\
\midrule
\rowcolor{gray!08}
\textbf{Chapter 6} & \textbf{Mathematical Foundations of Optical Metrology \& Calibration} & \textbf{9} \\
\rowcolor{gray!08}
& 6.1 Planar Perspective Homography Matrix Formulation & 9 \\
\rowcolor{gray!08}
& 6.2 Optical Tilt Angle Derivation & 9 \\
\rowcolor{gray!08}
& 6.3 Height-Above-Plane Focal Correction & 9 \\
\rowcolor{gray!08}
& 6.4 Conic Ellipse Fitting \& Prolate Spheroid Volumetric Weight & 9 \\
\rowcolor{gray!08}
& 6.5 Modified CIELAB Perceptual Color Blemish Quantification & 9 \\
\midrule
\textbf{Chapter 7} & \textbf{Regulatory Standards Integration \& Statutory Rule Engine} & \textbf{10} \\
& 7.1 Department of Consumer Affairs (DoCA) Buffer Stock Mandates & 10 \\
& 7.2 The 2026 Regulatory Policy Shift & 10 \\
& 7.3 Calibrated Confidence Dual-Gating Logic & 10 \\
& 7.4 Hierarchical AGMARK Commercial Tier Classification & 10 \\
\midrule
\rowcolor{gray!08}
\textbf{Chapter 8} & \textbf{Empirical Experimental Results \& Benchmark Verification} & \textbf{11} \\
\rowcolor{gray!08}
& 8.1 Quantitative Model Evaluation Metrics & 11 \\
\rowcolor{gray!08}
& 8.2 Empirical Real-World Intake Validation Across Official Test Presets & 11 \\
\rowcolor{gray!08}
& 8.3 Non-Contact Metrology Accuracy Verification & 11 \\
\midrule
\textbf{Chapter 9} & \textbf{System Implementation, Edge Deployment \& Conclusion} & \textbf{12} \\
& 9.1 Production Software Engineering \& Monorepo Architecture & 12 \\
& 9.2 Edge Embedded Device Hardware Profiling & 12 \\
& 9.3 Project Conclusion \& Future Research Directions & 12 \\
& 9.4 Formal IEEE Academic References & 12 \\
\bottomrule
\end{tabularx}

\clearpage"""

# First strip any broken previous insert between cover_end and ch1_start
idx_cover = content.find(cover_end)
idx_ch1 = content.find(r"\section{1. Problem Formulation \& Macroeconomic Motivation}")

if idx_cover != -1 and idx_ch1 != -1:
    header_part = content[:idx_cover + len(cover_end)]
    body_part = content[idx_ch1:]
    
    # Also update the page numbering comments for chapters
    # Replace comments like % PAGE 2: CHAPTER 1 with % PAGE 4: CHAPTER 1 etc.
    full_text = header_part + "\n\n" + new_sections + "\n\n" + body_part
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(full_text)
    print("Updated tex file cleanly!")
else:
    print(f"Indices not found: cover={idx_cover}, ch1={idx_ch1}")
