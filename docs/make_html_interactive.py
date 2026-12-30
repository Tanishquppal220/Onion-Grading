with open("/home/tanishq/Projects/Onion_grading_new/docs/build_html_report.py", "r", encoding="utf-8") as f:
    code = f.read()

# Add smooth scroll and toc-link styling in CSS
css_addon = """    html {
      scroll-behavior: smooth;
    }

    .toc-link {
      color: inherit;
      text-decoration: none;
      display: inline-block;
      transition: color 0.15s ease;
    }

    .toc-link:hover {
      color: #2563eb !important;
      text-decoration: underline;
    }
"""

if ".toc-link {" not in code:
    code = code.replace("    body {", css_addon + "\n    body {")

# Add IDs to headings
heading_ids = [
    # Chapter 1
    ('<span>1. Problem Formulation & Macroeconomic Context</span>', '<span id="sec-ch1">1. Problem Formulation & Macroeconomic Context</span>'),
    ('1.1 Macroeconomic Criticality & Buffer Stock Procurement', '<span id="sec-ch1-1">1.1 Macroeconomic Criticality & Buffer Stock Procurement</span>'),
    ('1.2 Systemic Failures of Traditional Manual Mandi Inspection', '<span id="sec-ch1-2">1.2 Systemic Failures of Traditional Manual Mandi Inspection</span>'),
    ('1.3 Formal Problem Statement', '<span id="sec-ch1-3">1.3 Formal Problem Statement</span>'),
    
    # Chapter 2
    ('<span>2. State-of-the-Art Literature Review & Critical Gaps</span>', '<span id="sec-ch2">2. State-of-the-Art Literature Review & Critical Gaps</span>'),
    ('2.1 Critical Review of Published IEEE Solutions', '<span id="sec-ch2-1">2.1 Critical Review of Published IEEE Solutions</span>'),
    ('2.2 Consolidated Academic Benchmarking Matrix', '<span id="sec-ch2-2">2.2 Consolidated Academic Benchmarking Matrix</span>'),

    # Chapter 3
    ('<span>3. Proposed Decoupled Two-Stage Solution & Core Innovations</span>', '<span id="sec-ch3">3. Proposed Decoupled Two-Stage Solution & Core Innovations</span>'),
    ('3.1 The Spatial Scale Mismatch Principle (Why Decouple?)', '<span id="sec-ch3-1">3.1 The Spatial Scale Mismatch Principle (Why Decouple?)</span>'),
    ('3.2 Mathematical Formulation of the Decoupled Architecture', '<span id="sec-ch3-2">3.2 Mathematical Formulation of the Decoupled Architecture</span>'),
    ('3.3 Computational Efficiency & Latency Advantage', '<span id="sec-ch3-3">3.3 Computational Efficiency & Latency Advantage</span>'),

    # Chapter 4
    ('<span>4. End-to-End Pipeline Architecture & Component Rationale</span>', '<span id="sec-ch4">4. End-to-End Pipeline Architecture & Component Rationale</span>'),
    ('4.1 Complete Architectural Flowchart', '<span id="sec-ch4-1">4.1 Complete Architectural Flowchart</span>'),
    ('4.2 Functional Justification of Every Pipeline Component', '<span id="sec-ch4-2">4.2 Functional Justification of Every Pipeline Component</span>'),

    # Chapter 5
    ('<span>5. Deep Learning Neural Architectures & Layer Profiling</span>', '<span id="sec-ch5">5. Deep Learning Neural Architectures & Layer Profiling</span>'),
    ('5.1 Stage 1 Architecture: YOLOv8n-seg Instance Segmentation', '<span id="sec-ch5-1">5.1 Stage 1 Architecture: YOLOv8n-seg Instance Segmentation</span>'),
    ('5.2 Stage 2 Architecture: YOLOv8n-cls Defect Classification', '<span id="sec-ch5-2">5.2 Stage 2 Architecture: YOLOv8n-cls Defect Classification</span>'),
    ('5.3 Multi-Task Training Loss Formulations', '<span id="sec-ch5-3">5.3 Multi-Task Training Loss Formulations</span>'),

    # Chapter 6
    ('<span>6. Mathematical Foundations of Optical Metrology</span>', '<span id="sec-ch6">6. Mathematical Foundations of Optical Metrology</span>'),
    ('6.1 Planar Perspective Homography Matrix Formulation', '<span id="sec-ch6-1">6.1 Planar Perspective Homography Matrix Formulation</span>'),
    ('6.2 Optical Tilt Angle Derivation', '<span id="sec-ch6-2">6.2 Optical Tilt Angle Derivation</span>'),
    ('6.3 Height-Above-Plane Focal Correction', '<span id="sec-ch6-3">6.3 Height-Above-Plane Focal Correction</span>'),
    ('6.4 Conic Ellipse Fitting & Prolate Spheroid Volumetric Weight', '<span id="sec-ch6-4">6.4 Conic Ellipse Fitting & Prolate Spheroid Volumetric Weight</span>'),
    ('6.5 Modified CIELAB Perceptual Color Blemish Quantification', '<span id="sec-ch6-5">6.5 Modified CIELAB Perceptual Color Blemish Quantification</span>'),

    # Chapter 7
    ('<span>7. Regulatory Standards Integration & Statutory Rule Engine</span>', '<span id="sec-ch7">7. Regulatory Standards Integration & Statutory Rule Engine</span>'),
    ('7.1 Department of Consumer Affairs (DoCA) Buffer Stock Mandates', '<span id="sec-ch7-1">7.1 Department of Consumer Affairs (DoCA) Buffer Stock Mandates</span>'),
    ('7.2 The 2026 Regulatory Policy Shift', '<span id="sec-ch7-2">7.2 The 2026 Regulatory Policy Shift</span>'),
    ('7.3 Calibrated Confidence Dual-Gating Logic', '<span id="sec-ch7-3">7.3 Calibrated Confidence Dual-Gating Logic</span>'),
    ('7.4 Hierarchical AGMARK Commercial Tier Classification', '<span id="sec-ch7-4">7.4 Hierarchical AGMARK Commercial Tier Classification</span>'),

    # Chapter 8
    ('<span>8. Empirical Experimental Results & Verification</span>', '<span id="sec-ch8">8. Empirical Experimental Results & Verification</span>'),
    ('8.1 Quantitative Model Evaluation Metrics', '<span id="sec-ch8-1">8.1 Quantitative Model Evaluation Metrics</span>'),
    ('8.2 Empirical Real-World Intake Validation Across Official Test Presets', '<span id="sec-ch8-2">8.2 Empirical Real-World Intake Validation Across Official Test Presets</span>'),
    ('8.3 Non-Contact Metrology Accuracy Verification', '<span id="sec-ch8-3">8.3 Non-Contact Metrology Accuracy Verification</span>'),

    # Chapter 9
    ('<span>9. System Implementation, Deployment & Conclusion</span>', '<span id="sec-ch9">9. System Implementation, Deployment & Conclusion</span>'),
    ('9.1 Production Software Engineering & Monorepo Architecture', '<span id="sec-ch9-1">9.1 Production Software Engineering & Monorepo Architecture</span>'),
    ('9.2 Edge Embedded Device Hardware Profiling', '<span id="sec-ch9-2">9.2 Edge Embedded Device Hardware Profiling</span>'),
    ('9.3 Project Conclusion & Future Research Directions', '<span id="sec-ch9-3">9.3 Project Conclusion & Future Research Directions</span>'),
    ('9.4 Formal IEEE Academic References', '<span id="sec-ch9-4">9.4 Formal IEEE Academic References</span>'),
]

for orig, repl in heading_ids:
    code = code.replace(orig, repl)

# Replace table rows in Page 3 with clickable <a href="#..."> links
interactive_html_table = """          <tr style="background: #f8fafc; font-weight: 600;">
            <td>---</td>
            <td><a class="toc-link" href="#page-1">Cover Page &amp; Student Verification Metadata</a></td>
            <td style="text-align: right;"><a class="toc-link" href="#page-1">1</a></td>
          </tr>
          <tr>
            <td>---</td>
            <td><a class="toc-link" href="#page-2">Acknowledgement &amp; Candidate's Declaration</a></td>
            <td style="text-align: right;"><a class="toc-link" href="#page-2">2</a></td>
          </tr>
          <tr style="background: #f8fafc; font-weight: 600;">
            <td>---</td>
            <td><a class="toc-link" href="#page-3">Index &amp; Table of Contents</a></td>
            <td style="text-align: right;"><a class="toc-link" href="#page-3">3</a></td>
          </tr>
          <tr>
            <td><strong>Chapter 1</strong></td>
            <td><a class="toc-link" href="#page-4"><strong>Problem Formulation &amp; Macroeconomic Motivation</strong></a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch1-1" style="font-size: 8pt; color: #475569;">1.1 Macroeconomic Criticality &amp; Buffer Procurement</a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch1-2" style="font-size: 8pt; color: #475569;">1.2 Systemic Failures of Manual Inspection</a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch1-3" style="font-size: 8pt; color: #475569;">1.3 Formal Problem Statement</a>
            </td>
            <td style="text-align: right;"><a class="toc-link" href="#page-4"><strong>4</strong></a></td>
          </tr>
          <tr style="background: #f8fafc;">
            <td><strong>Chapter 2</strong></td>
            <td><a class="toc-link" href="#page-5"><strong>State-of-the-Art Literature Review &amp; Critical Gaps</strong></a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch2-1" style="font-size: 8pt; color: #475569;">2.1 Critical Review of Published IEEE Literature</a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch2-2" style="font-size: 8pt; color: #475569;">2.2 Consolidated Academic Benchmarking Matrix</a>
            </td>
            <td style="text-align: right;"><a class="toc-link" href="#page-5"><strong>5</strong></a></td>
          </tr>
          <tr>
            <td><strong>Chapter 3</strong></td>
            <td><a class="toc-link" href="#page-6"><strong>Proposed Decoupled Two-Stage Solution &amp; Core Innovations</strong></a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch3-1" style="font-size: 8pt; color: #475569;">3.1 The Spatial Scale Mismatch Principle</a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch3-2" style="font-size: 8pt; color: #475569;">3.2 Decoupled Mathematical Formulation</a>
            </td>
            <td style="text-align: right;"><a class="toc-link" href="#page-6"><strong>6</strong></a></td>
          </tr>
          <tr style="background: #f8fafc;">
            <td><strong>Chapter 4</strong></td>
            <td><a class="toc-link" href="#page-7"><strong>End-to-End Pipeline Architecture &amp; Component Rationale</strong></a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch4-1" style="font-size: 8pt; color: #475569;">4.1 Complete Architectural Flowchart</a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch4-2" style="font-size: 8pt; color: #475569;">4.2 Functional Justification of Pipeline Modules</a>
            </td>
            <td style="text-align: right;"><a class="toc-link" href="#page-7"><strong>7</strong></a></td>
          </tr>
          <tr>
            <td><strong>Chapter 5</strong></td>
            <td><a class="toc-link" href="#page-8"><strong>Deep Learning Neural Network Architectures &amp; Layer Profiling</strong></a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch5-1" style="font-size: 8pt; color: #475569;">5.1 Stage 1 YOLOv8n-seg Instance Segmentation</a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch5-2" style="font-size: 8pt; color: #475569;">5.2 Stage 2 YOLOv8n-cls Defect Classification</a>
            </td>
            <td style="text-align: right;"><a class="toc-link" href="#page-8"><strong>8</strong></a></td>
          </tr>
          <tr style="background: #f8fafc;">
            <td><strong>Chapter 6</strong></td>
            <td><a class="toc-link" href="#page-9"><strong>Mathematical Foundations of Optical Metrology &amp; Calibration</strong></a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch6-1" style="font-size: 8pt; color: #475569;">6.1 Planar Homography H via DLT/SVD</a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch6-3" style="font-size: 8pt; color: #475569;">6.3 Height-Above-Plane Focal Correction</a>
            </td>
            <td style="text-align: right;"><a class="toc-link" href="#page-9"><strong>9</strong></a></td>
          </tr>
          <tr>
            <td><strong>Chapter 7</strong></td>
            <td><a class="toc-link" href="#page-10"><strong>Regulatory Standards Integration &amp; Statutory Rule Engine</strong></a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch7-1" style="font-size: 8pt; color: #475569;">7.1 DoCA Buffer Stock FAQ Norms</a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch7-3" style="font-size: 8pt; color: #475569;">7.3 Calibrated Dual-Gating Logic</a>
            </td>
            <td style="text-align: right;"><a class="toc-link" href="#page-10"><strong>10</strong></a></td>
          </tr>
          <tr style="background: #f8fafc;">
            <td><strong>Chapter 8</strong></td>
            <td><a class="toc-link" href="#page-11"><strong>Empirical Experimental Results &amp; Benchmark Verification</strong></a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch8-1" style="font-size: 8pt; color: #475569;">8.1 Quantitative Model Evaluation (96.7% mAP)</a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch8-2" style="font-size: 8pt; color: #475569;">8.2 Real-World Intake Scenarios Validation</a>
            </td>
            <td style="text-align: right;"><a class="toc-link" href="#page-11"><strong>11</strong></a></td>
          </tr>
          <tr>
            <td><strong>Chapter 9</strong></td>
            <td><a class="toc-link" href="#page-12"><strong>System Implementation, Edge Deployment &amp; Conclusion</strong></a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch9-1" style="font-size: 8pt; color: #475569;">9.1 Production Software Engineering</a><br>
                &nbsp;&bull;&nbsp;<a class="toc-link" href="#sec-ch9-2" style="font-size: 8pt; color: #475569;">9.2 Edge Embedded Device Hardware Profiling</a>
            </td>
            <td style="text-align: right;"><a class="toc-link" href="#page-12"><strong>12</strong></a></td>
          </tr>"""

# Replace the table rows inside the index table
old_table_rows = """          <tr style="background: #f8fafc; font-weight: 600;">
            <td>---</td>
            <td>Cover Page &amp; Student Verification Metadata</td>
            <td style="text-align: right;">1</td>
          </tr>
          <tr>
            <td>---</td>
            <td>Acknowledgement &amp; Candidate's Declaration</td>
            <td style="text-align: right;">2</td>
          </tr>
          <tr style="background: #f8fafc; font-weight: 600;">
            <td>---</td>
            <td>Index &amp; Table of Contents</td>
            <td style="text-align: right;">3</td>
          </tr>
          <tr>
            <td><strong>Chapter 1</strong></td>
            <td><strong>Problem Formulation &amp; Macroeconomic Motivation</strong></td>
            <td style="text-align: right;"><strong>4</strong></td>
          </tr>
          <tr style="background: #f8fafc; font-weight: 600;">
            <td><strong>Chapter 2</strong></td>
            <td><strong>State-of-the-Art Literature Review &amp; Critical Gaps</strong></td>
            <td style="text-align: right;"><strong>5</strong></td>
          </tr>
          <tr>
            <td><strong>Chapter 3</strong></td>
            <td><strong>Proposed Decoupled Two-Stage Solution &amp; Core Innovations</strong></td>
            <td style="text-align: right;"><strong>6</strong></td>
          </tr>
          <tr style="background: #f8fafc; font-weight: 600;">
            <td><strong>Chapter 4</strong></td>
            <td><strong>End-to-End Pipeline Architecture &amp; Component-by-Component Rationale</strong></td>
            <td style="text-align: right;"><strong>7</strong></td>
          </tr>
          <tr>
            <td><strong>Chapter 5</strong></td>
            <td><strong>Deep Learning Neural Network Architectures &amp; Layer Profiling</strong></td>
            <td style="text-align: right;"><strong>8</strong></td>
          </tr>
          <tr style="background: #f8fafc; font-weight: 600;">
            <td><strong>Chapter 6</strong></td>
            <td><strong>Mathematical Foundations of Optical Metrology &amp; Calibration</strong></td>
            <td style="text-align: right;"><strong>9</strong></td>
          </tr>
          <tr>
            <td><strong>Chapter 7</strong></td>
            <td><strong>Regulatory Standards Integration &amp; Statutory Rule Engine</strong></td>
            <td style="text-align: right;"><strong>10</strong></td>
          </tr>
          <tr style="background: #f8fafc; font-weight: 600;">
            <td><strong>Chapter 8</strong></td>
            <td><strong>Empirical Experimental Results &amp; Benchmark Verification</strong></td>
            <td style="text-align: right;"><strong>11</strong></td>
          </tr>
          <tr>
            <td><strong>Chapter 9</strong></td>
            <td><strong>System Implementation, Edge Deployment &amp; Conclusion</strong></td>
            <td style="text-align: right;"><strong>12</strong></td>
          </tr>"""

code = code.replace(old_table_rows, interactive_html_table)

with open("/home/tanishq/Projects/Onion_grading_new/docs/build_html_report.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated build_html_report.py with interactive anchor links!")
