import base64
import os

DOCS_DIR = "/home/tanishq/Projects/Onion_grading_new/docs"
FIG_DIR = os.path.join(DOCS_DIR, "figures")
VAULT_DIR = "/home/tanishq/Documents/Valtus/Second Brain/01. Projects/Onion Quality Assessment"

def get_base64_img(filename):
    path = os.path.join(FIG_DIR, filename)
    ext = filename.split('.')[-1].lower()
    mime = "image/jpeg" if ext in ["jpg", "jpeg"] else "image/png"
    if os.path.exists(path):
        with open(path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
            return f"data:{mime};base64,{encoded}"
    return ""

lpu_logo = get_base64_img("lpu_logo.png")
comparison_img = get_base64_img("comparison_old_vs_new.jpg")
pipeline_img = get_base64_img("pipeline-architecture.png")
cm_seg_img = get_base64_img("yolov8_seg_onion_confusion_matrix_normalized.png")
cm_cls_img = get_base64_img("defect_classifier_4class_confusion_matrix_normalized.png")

template = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>CSE471 Computer Vision Course Project Report — Onion Quality Assessment & Autonomous Grading</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400&display=swap" rel="stylesheet">
  <script src="https://polyfill.io/v3/polyfill.min.js?features=es6"></script>
  <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
  <style>
    :root {
      --primary: #1e3a8a;
      --primary-light: #3b82f6;
      --primary-dark: #1e293b;
      --accent: #0284c7;
      --surface: #ffffff;
      --bg: #f1f5f9;
      --text: #0f172a;
      --text-muted: #475569;
      --border: #cbd5e1;
      --success: #15803d;
      --warning: #b45309;
      --danger: #b91c1c;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html {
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

    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background-color: var(--bg);
      color: var(--text);
      line-height: 1.45;
      font-size: 9.6pt;
      -webkit-font-smoothing: antialiased;
    }

    /* Screen UI Controls */
    .screen-nav {
      position: sticky;
      top: 0;
      z-index: 1000;
      background: rgba(15, 23, 42, 0.95);
      backdrop-filter: blur(8px);
      color: #fff;
      padding: 10px 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    }

    .screen-nav .brand {
      display: flex;
      align-items: center;
      gap: 12px;
      font-weight: 600;
      font-size: 14px;
    }

    .screen-nav .brand span {
      background: #2563eb;
      color: #fff;
      padding: 2px 8px;
      border-radius: 4px;
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    .screen-nav .links {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }

    .screen-nav a {
      color: #94a3b8;
      text-decoration: none;
      font-size: 12px;
      padding: 4px 8px;
      border-radius: 4px;
      transition: all 0.15s ease;
    }

    .screen-nav a:hover {
      color: #fff;
      background: rgba(255, 255, 255, 0.1);
    }

    .print-btn {
      background: #2563eb;
      color: #fff;
      border: none;
      padding: 6px 14px;
      border-radius: 6px;
      font-weight: 600;
      font-size: 12px;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 6px;
      transition: background 0.15s;
    }

    .print-btn:hover {
      background: #1d4ed8;
    }

    /* Page Container */
    .document-wrapper {
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 24px 0 60px 0;
      gap: 24px;
    }

    .page {
      background: var(--surface);
      width: 210mm;
      min-height: 297mm;
      height: 297mm;
      padding: 16mm 18mm 16mm 18mm;
      box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
      position: relative;
      display: flex;
      flex-direction: column;
      justify-content: flex-start;
      overflow: hidden;
    }

    /* Running Header & Footer */
    .page-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 8pt;
      color: var(--text-muted);
      border-bottom: 0.5pt solid var(--border);
      padding-bottom: 4px;
      margin-bottom: 10px;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    .page-footer {
      position: absolute;
      bottom: 12mm;
      left: 18mm;
      right: 18mm;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 8pt;
      color: var(--text-muted);
      border-top: 0.5pt solid var(--border);
      padding-top: 4px;
    }

    /* Typography */
    h1.chapter-title {
      font-size: 14pt;
      font-weight: 700;
      color: var(--primary);
      border-bottom: 1.5pt solid var(--primary);
      padding-bottom: 4px;
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: baseline;
    }

    h1.chapter-title .ch-num {
      font-size: 10.5pt;
      font-weight: 600;
      color: var(--accent);
    }

    h2.section-title {
      font-size: 10pt;
      font-weight: 700;
      color: var(--primary-dark);
      margin-top: 6px;
      margin-bottom: 3px;
      display: flex;
      align-items: center;
      gap: 6px;
    }

    p {
      margin-bottom: 5px;
      text-align: justify;
      color: #1e293b;
    }

    strong {
      font-weight: 600;
      color: #0f172a;
    }

    ul, ol {
      margin-left: 18px;
      margin-bottom: 5px;
    }

    li {
      margin-bottom: 2px;
    }

    code {
      font-family: 'JetBrains Mono', monospace;
      font-size: 8pt;
      background: #f1f5f9;
      padding: 1px 4px;
      border-radius: 3px;
      border: 1px solid #e2e8f0;
      color: #0f172a;
    }

    /* Tables */
    table.report-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 8pt;
      margin: 6px 0;
      background: #fff;
    }

    table.report-table th {
      background: #f8fafc;
      color: var(--primary-dark);
      font-weight: 600;
      text-align: left;
      padding: 4px 6px;
      border-top: 1pt solid #475569;
      border-bottom: 1pt solid #94a3b8;
    }

    table.report-table td {
      padding: 3.5px 6px;
      border-bottom: 0.5pt solid #e2e8f0;
      vertical-align: top;
    }

    table.report-table tr:last-child td {
      border-bottom: 1pt solid #475569;
    }

    table.report-table tr:nth-child(even) {
      background-color: #fafbfc;
    }

    .metadata-card {
      background: #f8fafc;
      border: 1pt solid #cbd5e1;
      border-radius: 6px;
      padding: 10px 14px;
      margin: 12px 0;
    }

    .metadata-row {
      display: flex;
      margin-bottom: 4px;
      font-size: 8.8pt;
    }

    .metadata-label {
      width: 200px;
      font-weight: 600;
      color: var(--text-muted);
    }

    .metadata-value {
      flex: 1;
      font-weight: 500;
      color: var(--primary-dark);
      word-break: break-all;
    }

    .metadata-value a {
      color: var(--primary-light);
      text-decoration: none;
      font-weight: 600;
    }

    /* Figures */
    .figure-container {
      text-align: center;
      margin: 6px 0;
    }

    .figure-container img {
      max-width: 100%;
      height: auto;
      border-radius: 4px;
      border: 0.5pt solid #cbd5e1;
    }

    .figure-caption {
      font-size: 7.5pt;
      color: var(--text-muted);
      margin-top: 3px;
      font-style: italic;
    }

    /* Cover Page Specific Styles */
    .cover-content {
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      height: 100%;
      text-align: center;
      padding: 15px 0;
    }

    .cover-header {
      margin-top: 5px;
    }

    .cover-report-type {
      font-size: 20pt;
      font-weight: 800;
      letter-spacing: 1.5px;
      color: #0f172a;
    }

    .cover-course {
      font-size: 13pt;
      font-weight: 700;
      color: var(--primary);
      margin-top: 4px;
      letter-spacing: 0.5px;
    }

    .cover-term {
      font-size: 10pt;
      color: var(--text-muted);
      margin-top: 2px;
    }

    .cover-divider {
      width: 100%;
      height: 2px;
      background: linear-gradient(90deg, transparent, #1e3a8a, transparent);
      margin: 14px 0;
    }

    .cover-title-box {
      max-width: 90%;
    }

    .cover-project-title {
      font-size: 16pt;
      font-weight: 800;
      color: #0f172a;
      line-height: 1.25;
      text-transform: uppercase;
    }

    .cover-project-subtitle {
      font-size: 9.5pt;
      color: var(--text-muted);
      margin-top: 6px;
      font-style: italic;
      line-height: 1.4;
    }

    .cover-personnel {
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 14px;
      margin: 10px 0;
    }

    .person-block .role {
      font-size: 9pt;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.8px;
    }

    .person-block .name {
      font-size: 12.5pt;
      font-weight: 700;
      color: #0f172a;
      margin-top: 2px;
    }

    .person-block .detail {
      font-size: 9pt;
      color: #334155;
    }

    .cover-dept {
      font-size: 11pt;
      font-weight: 700;
      color: #1e293b;
      margin-bottom: 6px;
    }

    .cover-logo-img {
      max-width: 75%;
      max-height: 80px;
      object-fit: contain;
    }

    /* Print Specific Formatting */
    @media print {
      @page {
        size: A4 portrait;
        margin: 10mm 14mm 10mm 14mm;
      }

      html {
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

    body {
        background: transparent;
        font-size: 9.2pt;
      }

      .screen-nav {
        display: none !important;
      }

      .document-wrapper {
        padding: 0;
        gap: 0;
      }

      .page {
        width: 100% !important;
        height: 100% !important;
        min-height: 277mm !important;
        max-height: 277mm !important;
        margin: 0 !important;
        padding: 0 !important;
        box-shadow: none !important;
        page-break-after: always !important;
        page-break-inside: avoid !important;
      }

      .page-footer {
        bottom: 2mm;
        left: 0;
        right: 0;
      }
    }
  </style>
</head>
<body>

  <!-- Screen Navigation Bar -->
  <nav class="screen-nav no-print">
    <div class="brand">
      <span>CSE471</span>
      <strong>Computer Vision Course Project Report</strong>
    </div>
    <div class="links">
      <a href="#page-1">Cover</a>
      <a href="#page-2">Ack</a>
      <a href="#page-3">Index</a>
      <a href="#page-4">1. Problem</a>
      <a href="#page-5">2. Literature</a>
      <a href="#page-6">3. Proposed</a>
      <a href="#page-7">4. Pipeline</a>
      <a href="#page-8">5. Models</a>
      <a href="#page-9">6. Metrology</a>
      <a href="#page-10">7. Standards</a>
      <a href="#page-11">8. Results</a>
      <a href="#page-12">9. Conclusion</a>
    </div>
    <button class="print-btn" onclick="window.print()">
      <svg width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M6 9V2h12v7M6 18H4a2 2 0 01-2-2v-5a2 2 0 012-2h16a2 2 0 012 2v5a2 2 0 01-2 2h-2M6 14h12v8H6z"/></svg>
      Print / Save PDF
    </button>
  </nav>

  <div class="document-wrapper">

    <!-- ================= PAGE 1: COVER PAGE ================= -->
    <section class="page" id="page-1">
      <div class="cover-content">
        <div class="cover-header">
          <div class="cover-report-type">CSE471: COMPUTER VISION</div>
          <div class="cover-term">(Academic Session: Aug–Dec 2026)</div>
        </div>

        <div class="cover-divider"></div>

        <div class="cover-title-box">
          <div class="cover-project-title">Onion Quality Assessment & Autonomous Grading System</div>
          <div class="cover-project-subtitle">Decoupled Dual-Stage Deep Learning, Metric Optical Homography, and Deterministic Statutory Quality Certification</div>
        </div>

        <div class="cover-divider"></div>

        <div class="cover-personnel">
          <div class="person-block">
            <div class="role">Submitted by</div>
            <div class="name">Tanishq Uppal</div>
            <div class="detail">Registration Number: <strong>12404578</strong></div>
          </div>

          <div class="person-block">
            <div class="role">Under the Guidance of</div>
            <div class="name">Abhishek Tiwari (UID: 35064)</div>
            
          </div>
        </div>

        <!-- Project Verification Metadata Box -->
        <div style="width: 100%; max-width: 92%; margin: 6px auto;">
          <div class="metadata-card" style="text-align: left; padding: 10px 14px; margin: 0;">
            <div style="font-weight: 700; color: #1e3a8a; font-size: 8.5pt; margin-bottom: 6px; text-transform: uppercase; letter-spacing: 0.5px;">
              Project Verification & Public Repository Metadata
            </div>
            <div class="metadata-row" style="margin-bottom: 4px;">
              <span class="metadata-label" style="width: 170px;">Course Curriculum:</span>
              <span class="metadata-value">CSE471 — Computer Vision (Undergraduate Engineering)</span>
            </div>
            <div class="metadata-row" style="margin-bottom: 4px;">
              <span class="metadata-label" style="width: 170px;">GitHub Source Code:</span>
              <span class="metadata-value"><a href="https://github.com/Tanishquppal220/Onion-Grading.git" target="_blank">https://github.com/Tanishquppal220/Onion-Grading.git</a></span>
            </div>
            <div class="metadata-row" style="margin-bottom: 4px;">
              <span class="metadata-label" style="width: 170px;">Live Cloud Deployment:</span>
              <span class="metadata-value"><a href="https://salaries-lib-medline-constructed.trycloudflare.com/" target="_blank">https://salaries-lib-medline-constructed.trycloudflare.com/</a> </span>
            </div>
            <div class="metadata-row" style="margin-bottom: 0;">
              <span class="metadata-label" style="width: 170px;">Validation Status:</span>
              <span class="metadata-value" style="color: #15803d; font-weight: 600;">23/23 Automated Pytest Suite Passed &bull; &plusmn;0.40 mm Vernier Accuracy</span>
            </div>
          </div>
        </div>

        <div style="width: 100%; margin-top: 8px;">
          <div class="cover-dept">School of Computer Science and Engineering</div>
          <img class="cover-logo-img" src="__LPU_LOGO__" alt="Lovely Professional University">
        </div>
      </div>
    </section>

        <!-- ================= PAGE 2: ACKNOWLEDGEMENT ================= -->
    <section class="page" id="page-2">
      <div class="page-header">
        <span>CSE471 Computer Vision &bull; Course Project Report</span>
        <span>Page 2</span>
      </div>

      <h1 class="chapter-title" style="margin-bottom: 14px;">
        <span>Acknowledgement &amp; Candidate's Declaration</span>
        <span class="ch-num">Preliminary</span>
      </h1>

      <h2 class="section-title">Acknowledgement</h2>
      <p>
        I would like to express my profound gratitude and sincere appreciation to my respected course faculty and mentor, <strong>Abhishek Tiwari (UID: 35064)</strong>, Department of Computer Science and Engineering, Lovely Professional University, for his invaluable guidance, continuous encouragement, and constructive technical critique throughout the conception, mathematical derivation, and implementation of this course project for <strong>CSE471: Computer Vision</strong>. His insightful suggestions regarding spatial scale decoupling, optical homography rectification, and rigor in empirical evaluation were instrumental in shaping the architecture of this autonomous grading system.
      </p>
      <p>
        I extend my heartfelt thanks to the <strong>School of Computer Science and Engineering</strong> and <strong>Lovely Professional University, Punjab</strong> for providing the state-of-the-art computational laboratories, GPU hardware acceleration infrastructure, and supportive academic ecosystem that enabled high-performance model training, ONNX profiling, and edge benchmarking.
      </p>
      <p>
        I also acknowledge the invaluable contributions of the global open-source computer vision and precision agriculture research communities, particularly the developers and maintainers of <em>Ultralytics YOLOv8</em>, <em>OpenCV</em>, <em>FastAPI</em>, and <em>PyTorch</em>. Their open-source frameworks and reproducible benchmarks provided the essential building blocks upon which this research is established.
      </p>
      <p>
        Finally, I express my sincere appreciation to my peers, family, and colleagues for their constant motivation, patience, and unwavering moral support during the intensive research, field data collection, and deployment phases of this project.
      </p>

      <div style="text-align: right; margin-top: 18px; margin-bottom: 24px;">
        <strong>Tanishq Uppal</strong><br>
        Registration Number: 12404578<br>
        B.Tech. Computer Science and Engineering<br>
        School of Computer Science and Engineering<br>
        Lovely Professional University, Punjab
      </div>

      <h2 class="section-title">Candidate's Declaration</h2>
      <p>
        I hereby declare that the course project report entitled <strong>&ldquo;Onion Quality Assessment &amp; Autonomous Grading System&rdquo;</strong> submitted for the course <strong>CSE471: Computer Vision</strong> is an authentic record of original research and engineering work carried out by me under the supervision of <strong>Abhishek Tiwari (UID: 35064)</strong>. The matter embodied in this report has not been submitted elsewhere for the award of any other degree, diploma, or academic certificate. All references and citations from published literature have been duly credited.
      </p>

      <div style="display: flex; justify-content: space-between; margin-top: 24px; font-size: 9pt;">
        <div>
          <strong>Date:</strong> 23 October 2026<br>
          <strong>Place:</strong> Phagwara, Punjab
        </div>
        <div style="text-align: right;">
          <strong>Signature of the Candidate:</strong><br><br>
          <strong>Tanishq Uppal (12404578)</strong>
        </div>
      </div>

      <div class="page-footer">
        <span>CSE471: Computer Vision &bull; Tanishq Uppal (12404578)</span>
        <span>Page 2</span>
      </div>
    </section>

    <!-- ================= PAGE 3: INDEX ================= -->
    <section class="page" id="page-3">
      <div class="page-header">
        <span>CSE471 Computer Vision &bull; Course Project Report</span>
        <span>Page 3</span>
      </div>

      <h1 class="chapter-title" style="margin-bottom: 12px;">
        <span>Index &amp; Table of Contents</span>
        <span class="ch-num">Preliminary</span>
      </h1>

      <table class="report-table" style="font-size: 8.5pt;">
        <thead>
          <tr>
            <th style="width: 14%;">Chapter</th>
            <th style="width: 74%;">Title / Subject Matter</th>
            <th style="width: 12%; text-align: right;">Page No.</th>
          </tr>
        </thead>
        <tbody>
          <tr style="background: #f8fafc; font-weight: 600;">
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
          </tr>
        </tbody>
      </table>

      <h2 class="section-title" style="margin-top: 14px;">List of Key Figures &amp; Tables</h2>
      <table class="report-table" style="font-size: 8pt;">
        <thead>
          <tr>
            <th style="width: 20%;">Identifier</th>
            <th style="width: 68%;">Caption / Content Summary</th>
            <th style="width: 12%; text-align: right;">Page No.</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>Table 1.1</td><td>Manual Mandi Inspection vs Autonomous Optical System</td><td style="text-align: right;">4</td></tr>
          <tr><td>Table 2.1</td><td>Consolidated Academic Benchmark vs 5 IEEE Publications</td><td style="text-align: right;">5</td></tr>
          <tr><td>Figure 3.1</td><td>Monolithic Single-Stage YOLO vs Decoupled Pipeline (Spatial Scale Mismatch)</td><td style="text-align: right;">6</td></tr>
          <tr><td>Figure 4.1</td><td>Complete 9-Stage End-to-End Engineering Architecture Flowchart</td><td style="text-align: right;">7</td></tr>
          <tr><td>Table 5.1</td><td>Layer-by-Layer Architectural Profile &amp; GFLOPs Budget (YOLOv8n-seg / cls)</td><td style="text-align: right;">8</td></tr>
          <tr><td>Table 7.1</td><td>DoCA Fair Average Quality (FAQ) Statutory Central Buffer Norms</td><td style="text-align: right;">10</td></tr>
          <tr><td>Figure 8.1</td><td>Normalized Confusion Matrices (Stage 1 Seg 96.7% mAP, Stage 2 Cls 94.3% Acc)</td><td style="text-align: right;">11</td></tr>
          <tr><td>Table 8.1</td><td>Empirical Validation Across Standardized Commercial Mandi Presets</td><td style="text-align: right;">11</td></tr>
          <tr><td>Table 9.1</td><td>Embedded Edge Hardware Profiling (Tesla T4, Jetson Orin Nano, Raspberry Pi 5)</td><td style="text-align: right;">12</td></tr>
        </tbody>
      </table>

      <div class="page-footer">
        <span>CSE471: Computer Vision &bull; Tanishq Uppal (12404578)</span>
        <span>Page 3</span>
      </div>
    </section>

<!-- ================= PAGE 4: PROBLEM FORMULATION ================= -->
    <section class="page" id="page-4">
      <div class="page-header">
        <span>CSE471 Computer Vision &bull; Course Project Report</span>
        <span>Page 4</span>
      </div>

      <h1 class="chapter-title">
        <span id="sec-ch1">1. Problem Formulation & Macroeconomic Context</span>
        <span class="ch-num">Question 1</span>
      </h1>

      <h2 class="section-title"><span id="sec-ch1-1">1.1 Macroeconomic Criticality & Buffer Stock Procurement</span></h2>
      <p>
        In India, onions (<em>Allium cepa L.</em>) represent an indispensable macroeconomic commodity with extreme price elasticity and localized production centers (primarily the Nashik and Pune belts of Maharashtra, accounting for over 35% of national output). Severe seasonal supply shocks frequently trigger consumer price volatility. To maintain retail equilibrium, the Government of India through the <strong>Department of Consumer Affairs (DoCA)</strong> procures over <strong>500,000 metric tonnes (MT)</strong> of rabi onions annually for the <strong>Central Price Stabilization Fund (PSF) Buffer Stock</strong>. Procurement is executed across hundreds of Agricultural Produce Market Committee (APMC) mandis by nodal agencies <strong>NAFED</strong> and <strong>NCCF</strong>.
      </p>

      <h2 class="section-title"><span id="sec-ch1-2">1.2 Systemic Failures of Traditional Manual Mandi Inspection</span></h2>
      <p>
        Currently, intake quality assessment is conducted <strong>entirely via subjective visual appraisal by human graders</strong>. Inspectors grab small random handfuls from 50 kg gunny bags or tractor-trolleys, visually estimating size distributions and defect presence under severe heat (38–42&deg;C), mandi dust, grader fatigue, and erratic illumination. This paradigm triggers three catastrophic failures:
      </p>
      <ul>
        <li><strong>Catastrophic Post-Harvest Storage Spoilage (30% to 40% Losses):</strong> Admitting bulbs with latent fungal decay (<em>Aspergillus niger</em>, <em>Fusarium oxysporum</em>), mechanical skin tears, or basal sprout emergence into storage <em>chawls</em> causes rapid contagion, destroying over <strong>150,000 metric tonnes</strong> of buffer stock annually.</li>
        <li><strong>Commercial Mandi Disputes & Transaction Delays:</strong> Disagreements between farmers and procurement inspectors over subjective size grading and Fair Average Quality (FAQ) standards routinely stall mandi auctions and cause long vehicular queues.</li>
        <li><strong>Statutory Non-Compliance:</strong> Human graders cannot consistently verify the statutory <strong>DoCA 45–65 mm equatorial diameter band</strong> or AGMARK export specifications.</li>
      </ul>

      <h2 class="section-title"><span id="sec-ch1-3">1.3 Formal Problem Statement</span></h2>
      <p>
        <em>To design, implement, and validate an autonomous, edge-capable computer vision system capable of inspecting multi-bulb intake crates (15–40 bulbs simultaneously) from unconstrained handheld smartphone captures, achieving sub-millimeter equatorial diameter metrology (&le; &plusmn;1.0 mm error) under arbitrary optical tilt angles, multi-class surface defect diagnosis, and automated deterministic certification against statutory DoCA buffer-stock and AGMARK quality standards in under 100 milliseconds.</em>
      </p>

      <table class="report-table">
        <thead>
          <tr>
            <th style="width: 22%;">Inspection Dimension</th>
            <th style="width: 38%;">Traditional Manual Mandi Appraisal</th>
            <th style="width: 40%;">Our Proposed Computer Vision System</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Assessment Modality</strong></td>
            <td>Subjective visual estimation by human eye</td>
            <td>Decoupled 2-stage deep learning (YOLOv8-seg + YOLOv8-cls)</td>
          </tr>
          <tr>
            <td><strong>Sizing Precision</strong></td>
            <td>Coarse visual guess (&plusmn;10–15 mm error)</td>
            <td><strong>Sub-millimeter metric metrology (&plusmn;0.40 mm error)</strong></td>
          </tr>
          <tr>
            <td><strong>Defect Discrimination</strong></td>
            <td>Superficial binary glance; internal rot missed</td>
            <td>4-way classification + CIELAB &Delta;E* colorimetric blemish</td>
          </tr>
          <tr>
            <td><strong>Inference Latency</strong></td>
            <td>5–10 minutes per sample lot</td>
            <td><strong>&lt; 50 ms instantaneous crate processing (&gt; 35 bulbs/sec)</strong></td>
          </tr>
          <tr>
            <td><strong>Auditability</strong></td>
            <td>Handwritten slips; vulnerable to human bias</td>
            <td>Cryptographic SHA-256 tamper-evident PDF certificate</td>
          </tr>
        </tbody>
      </table>

      <div class="page-footer">
        <span>CSE471: Computer Vision &bull; Tanishq Uppal (12404578)</span>
        <span>Page 4</span>
      </div>
    </section>

    <!-- ================= PAGE 5: LITERATURE REVIEW ================= -->
    <section class="page" id="page-5">
      <div class="page-header">
        <span>CSE471 Computer Vision &bull; Course Project Report</span>
        <span>Page 5</span>
      </div>

      <h1 class="chapter-title">
        <span id="sec-ch2">2. State-of-the-Art Literature Review & Critical Gaps</span>
        <span class="ch-num">Question 4</span>
      </h1>

      <h2 class="section-title"><span id="sec-ch2-1">2.1 Critical Review of Published IEEE Solutions</span></h2>
      <p>
        Agricultural vision research has explored computer vision for produce sorting; however, existing literature exhibits fundamental operational, architectural, and metrological limitations when deployed in commercial mandi conditions:
      </p>

      <ol>
        <li><strong>Pawar &amp; Deshpande (IEEE AIC 2024) [1]:</strong> Developed an electromechanical system combining single-stage YOLOv8n with an ATmega328 microcontroller and rotating disc mechanism. While achieving 97.73% binary accuracy (healthy vs diseased), it suffers from fatal bottlenecks: (a) <em>Serial single-bulb bottleneck</em>: Processing one bulb at a time at 20–30 bulbs/min is completely incapable of inspecting a 50-tonne truckload; (b) <em>Binary defect coarseness</em>: Sprouting, cuts, and fungal rot are lumped together, violating DoCA independent tolerance limits; (c) <em>Zero sizing metrology</em>: Lacks metric calibration, making 45–65 mm verification impossible.</li>
        <li><strong>Wang, Wang &amp; Xu (IEEE CAC 2025) [2]:</strong> Designed a YOLOv11-seg model with GhostConv and asymmetric downsampling for multi-bulb sizing using a circular token reference. Key limitations: (a) <em>Perpendicular camera constraint</em>: Assumes a strict 90&deg; orthogonal camera angle; tilt angles &gt; 10&deg; induce massive perspective distortion; (b) <em>Ambiguous token geometry</em>: Circular tokens lack 3D pose vectors; (c) <em>Zero defect inspection</em>: Extracts contours only without any disease diagnosis.</li>
        <li><strong>Vikhe &amp; Patil (IEEE ICMSCI 2026) [3]:</strong> Applied EfficientNet-B3 with spatial attention for foliar diseases in the Nashik onion belt. While highly accurate for pre-harvest leaf blight, it does not address post-harvest bulb inspection, metrology, or crate segmentation.</li>
        <li><strong>Chitkara et al. (IEEE 2024) [4]:</strong> Employed CNN-Random Forest ensembles for Onion Smut severity scaling, scientifically validating our continuous CIELAB blemish area percentage model.</li>
        <li><strong>Koirala et al. (IEEE ICMLA 2025) [5]:</strong> Demonstrated that complex organic backgrounds cause severe false positives in segmentation unless trained with explicit background negative frames.</li>
      </ol>

      <h2 class="section-title"><span id="sec-ch2-2">2.2 Consolidated Academic Benchmarking Matrix</span></h2>
      <table class="report-table">
        <thead>
          <tr>
            <th style="width: 22%;">Evaluation Metric</th>
            <th style="width: 20%;">Pawar &amp; Deshpande (2024)</th>
            <th style="width: 20%;">Wang et al. (2025)</th>
            <th style="width: 18%;">Vikhe &amp; Patil (2026)</th>
            <th style="width: 20%;">Our Proposed System</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Sizing Calibration</strong></td>
            <td>None (Raw pixels only)</td>
            <td>Circular token (&plusmn;2.5 mm)</td>
            <td>None (Foliar only)</td>
            <td><strong>ArUco Homography (&plusmn;0.40 mm)</strong></td>
          </tr>
          <tr>
            <td><strong>Camera Tilt Tolerance</strong></td>
            <td>Rigid fixed overhead</td>
            <td>Orthogonal only (0&deg;)</td>
            <td>N/A</td>
            <td><strong>Planar Homography up to 35&deg;</strong></td>
          </tr>
          <tr>
            <td><strong>3D Height Correction</strong></td>
            <td>None</td>
            <td>None (Planar error)</td>
            <td>None</td>
            <td><strong>3D Prolate focal compensation</strong></td>
          </tr>
          <tr>
            <td><strong>Inference Throughput</strong></td>
            <td>1 bulb/sec (Mechanical)</td>
            <td>1 crate / 1.5 sec</td>
            <td>Offline batch</td>
            <td><strong>&gt; 35 bulbs/sec (6.9 ms dual GPU)</strong></td>
          </tr>
          <tr>
            <td><strong>Defect Taxonomy</strong></td>
            <td>Binary (Healthy / Rotten)</td>
            <td>None (Size only)</td>
            <td>Leaf blight only</td>
            <td><strong>4-class + CIELAB &Delta;E* blemish</strong></td>
          </tr>
          <tr>
            <td><strong>Regulatory Mapping</strong></td>
            <td>None</td>
            <td>None</td>
            <td>None</td>
            <td><strong>DoCA Buffer + AGMARK Tiers</strong></td>
          </tr>
        </tbody>
      </table>

      <div class="page-footer">
        <span>CSE471: Computer Vision &bull; Tanishq Uppal (12404578)</span>
        <span>Page 5</span>
      </div>
    </section>

    <!-- ================= PAGE 6: PROPOSED SOLUTION ================= -->
    <section class="page" id="page-6">
      <div class="page-header">
        <span>CSE471 Computer Vision &bull; Course Project Report</span>
        <span>Page 6</span>
      </div>

      <h1 class="chapter-title">
        <span id="sec-ch3">3. Proposed Decoupled Two-Stage Solution & Core Innovations</span>
        <span class="ch-num">Questions 2 & 5</span>
      </h1>

      <h2 class="section-title"><span id="sec-ch3-1">3.1 The Spatial Scale Mismatch Principle (Why Decouple?)</span></h2>
      <p>
        Prior agricultural vision systems predominantly deploy monolithic single-stage detectors (e.g., standard YOLO detect heads) tasked simultaneously with object localization and fine defect classification. In a wide-angle multi-bulb crate image (640 &times; 640 pixels) containing 25–35 bulbs, an individual onion occupies only:
      </p>
      <div style="text-align: center; margin: 3px 0;">
        $$\text{Bulb Footprint} \approx \frac{640\text{ px}}{\sqrt{30}} \approx 116 \times 116\text{ pixels}$$
      </div>
      <p>
        Within this sub-region, critical micro-defects—such as localized black mould sporulation (<em>Aspergillus niger</em>), mechanical skin tears, or root plate sprout emergence—span fewer than 6 &times; 6 pixels. Across the five convolutional downsampling stages of standard feature pyramid backbones (down to stride 32 at feature map \(P5\)), a 6 &times; 6 pixel defect collapses into less than a fraction of a single spatial grid cell, destroying high-frequency textural details and causing catastrophic class confusion.
      </p>

      <div class="figure-container">
        <img src="__COMPARISON_IMG__" alt="Monolithic vs Decoupled Architecture" style="max-height: 115px;">
        <div class="figure-caption">Figure 1: Visual Proof — Monolithic single-stage YOLO (left) suffering from feature collapse on micro-defects vs our decoupled two-stage architecture (right) preserving native micro-textures on normalized 224 &times; 224 crops.</div>
      </div>

      <h2 class="section-title"><span id="sec-ch3-2">3.2 Mathematical Formulation of the Decoupled Architecture</span></h2>
      <p>
        Our architecture decomposes the multi-task visual grading problem into two mathematically isolated, highly specialized stages:
      </p>
      <ol>
        <li><strong>Stage 1: Macroscopic Spatial Localization &amp; Polygon Segmentation (\(\mathcal{M}_{\text{seg}}\)):</strong> Operates on the full wide-angle crate \(I \in \mathbb{R}^{640 \times 640 \times 3}\) trained exclusively on a single generic class (<code>onion</code>), maximizing feature representation capacity purely for boundary delineation:
          <div style="text-align: center; margin: 1px 0;">$$\mathcal{M}_{\text{seg}}(I) \to \{(\mathbf{B}_k, \mathcal{P}_k, c_k)\}_{k=1}^{N}, \quad \mathbf{B}_k \in \mathbb{R}^4, \; \mathcal{P}_k \in \mathbb{R}^{M \times 2}, \; c_k \in [0, 1]$$</div>
        </li>
        <li><strong>Normalized Region-of-Interest (ROI) Extraction with Margin Padding:</strong> Each bounding box \(\mathbf{B}_k = [x_1, y_1, x_2, y_2]\) is expanded by an 8% contextual margin (\(\delta = 0.08\)) to capture apical sprout tips and basal root plates without boundary truncation:
          <div style="text-align: center; margin: 1px 0;">$$\mathbf{B}_k^{\text{pad}} = \left[ x_1 - \delta \cdot w_k, \; y_1 - \delta \cdot h_k, \; x_2 + \delta \cdot w_k, \; y_2 + \delta \cdot h_k \right]$$</div>
        </li>
        <li><strong>Stage 2: Fine-Grained Defect Classification (\(\mathcal{M}_{\text{cls}}\)):</strong> Each padded crop is extracted, bilinearly interpolated to native resolution \(J_k \in \mathbb{R}^{224 \times 224 \times 3}\), and evaluated:
          <div style="text-align: center; margin: 1px 0;">$$\mathcal{M}_{\text{cls}}(J_k) \to \mathbf{y}_k = [p_{\text{sound}}, p_{\text{rot}}, p_{\text{sprout}}, p_{\text{damage}}], \quad \sum p_j = 1.0$$</div>
        </li>
      </ol>

      <h2 class="section-title">3.3 Computational Efficiency &amp; Latency Advantage</h2>
      <p>
        By isolating localization from classification, both models operate at optimal receptive fields using lightweight nano-backbones (<code>YOLOv8n-seg</code> with 3.26M params and <code>YOLOv8n-cls</code> with 1.44M params). The combined pipeline requires only <strong>4.70M parameters</strong> and achieves an end-to-end inference latency of <strong>6.9 ms on a Tesla T4 GPU</strong> and <strong>50.0 ms on an Intel Core i7 CPU</strong>, enabling real-time processing of over 35 bulbs simultaneously.
      </p>

      <div class="page-footer">
        <span>CSE471: Computer Vision &bull; Tanishq Uppal (12404578)</span>
        <span>Page 6</span>
      </div>
    </section>

    <!-- ================= PAGE 7: PIPELINE ARCHITECTURE ================= -->
    <section class="page" id="page-7">
      <div class="page-header">
        <span>CSE471 Computer Vision &bull; Course Project Report</span>
        <span>Page 7</span>
      </div>

      <h1 class="chapter-title">
        <span id="sec-ch4">4. End-to-End Pipeline Architecture & Component Rationale</span>
        <span class="ch-num">Questions 3 & 6</span>
      </h1>

      <h2 class="section-title"><span id="sec-ch4-1">4.1 Complete Architectural Flowchart</span></h2>
      <div class="figure-container" style="margin: 4px 0;">
        <img src="__PIPELINE_IMG__" alt="Pipeline Architecture Flowchart" style="max-height: 135px;">
        <div class="figure-caption">Figure 2: End-to-End Pipeline Flowchart — Ingestion, ArUco Homography, Height Correction, Two-Stage Deep Learning, CIELAB Colorimetry, and Statutory Reporting.</div>
      </div>

      <h2 class="section-title"><span id="sec-ch4-2">4.2 Functional Justification of Every Pipeline Component</span></h2>
      <ol style="font-size: 8.5pt; line-height: 1.35;">
        <li><strong>Handheld Image Ingestion Module:</strong> Ingests arbitrary RGB frames from mobile smartphones or webcams without requiring expensive mechanical conveyor gantries or darkrooms.</li>
        <li><strong>ArUco Fiducial Marker Detection (<code>DICT_4X4_50</code>):</strong> Detects a certified 50.0 &times; 50.0 mm reference marker placed on the crate tray, providing four invariant spatial ground control points for metric scale derivation.</li>
        <li><strong>Planar Homography Matrix Estimation (\(\mathbf{H} \in \mathbb{R}^{3 \times 3}\)):</strong> Computes the closed-form perspective transformation using Direct Linear Transformation (DLT) and SVD, rectifying camera pitch and roll tilts up to 35&deg; back to an orthogonal metric plane.</li>
        <li><strong>Height-Above-Plane Focal Correction:</strong> Compensates for the physical reality that a 3D bulb's equator is elevated above the tray, eliminating the +8% to +15% perspective magnification error inherent in 2D calibration.</li>
        <li><strong>Stage 1 Instance Segmentation (<code>YOLOv8n-seg</code>):</strong> Executes anchor-free bulb detection and outputs 32 prototype mask combinations, isolating clean bulb contours without class confusion.</li>
        <li><strong>Conic Least-Squares Ellipse Fitting:</strong> Fits an algebraic ellipse to extracted polygon contours, computing sub-pixel equatorial (\(D_{\text{eq}}\)) and polar (\(D_{\text{pol}}\)) diameters in true millimeters.</li>
        <li><strong>ROI Margin Padding (+8%):</strong> Extracts normalized 224 &times; 224 crops padded with contextual boundary pixels, ensuring vegetative shoot tips and basal fungal mats are preserved.</li>
        <li><strong>Stage 2 Defect Classification (<code>YOLOv8n-cls</code>):</strong> Evaluates high-frequency textural features on cropped bulbs, generating calibrated class probabilities across Sound, Rotten, Sprouted, and Damaged categories.</li>
        <li><strong>CIELAB \(\Delta E^*\) Colorimetric Surface Analyzer:</strong> Quantifies superficial blemish percentages on morphologically eroded masks using perceptual color distance with 0.4 \(L^*\) luminance attenuation.</li>
        <li><strong>Calibrated Confidence Dual-Gating Logic:</strong> Suppresses false positives by requiring corroborating blemish area thresholds for borderline defect classifications.</li>
        <li><strong>Deterministic Statutory Rule Engine:</strong> Evaluates lot statistics against DoCA FAQ buffer norms and AGMARK commercial tiers, emitting pass/fail verdicts.</li>
        <li><strong>Cryptographic PDF Reporting Engine:</strong> Renders vector A4 quality certificates sealed with an immutable SHA-256 digital signature for legal mandi dispute resolution.</li>
      </ol>

      <div class="page-footer">
        <span>CSE471: Computer Vision &bull; Tanishq Uppal (12404578)</span>
        <span>Page 7</span>
      </div>
    </section>

    <!-- ================= PAGE 8: DEEP LEARNING ARCHITECTURE ================= -->
    <section class="page" id="page-8">
      <div class="page-header">
        <span>CSE471 Computer Vision &bull; Course Project Report</span>
        <span>Page 8</span>
      </div>

      <h1 class="chapter-title">
        <span id="sec-ch5">5. Deep Learning Neural Architectures & Layer Profiling</span>
        <span class="ch-num">Questions 3 & 6</span>
      </h1>

      <h2 class="section-title"><span id="sec-ch5-1">5.1 Stage 1 Architecture: YOLOv8n-seg Instance Segmentation</span></h2>
      <p>
        Stage 1 deploys an 85-layer fused nano instance segmentation network engineered for high-speed multi-bulb localization:
      </p>
      <ul>
        <li><strong>Backbone (Modified CSPDarknet53):</strong> Utilizes stem convolutions (\(k=3, s=2\)) followed by four <strong>Cross-Stage Partial Bottlenecks with 2 Convolutions (C2f)</strong>. C2f splits feature channels into parallel gradient flows, concatenating intermediate outputs to enhance gradient propagation without parameter bloat. A Spatial Pyramid Pooling Fast (SPPF) module pools multiscale contexts (\(5\times5, 9\times9, 13\times13\)) at the deepest layer.</li>
        <li><strong>Path Aggregation Neck (PANet):</strong> Employs bidirectional top-down and bottom-up feature fusion paths across strides \(P3\) (8), \(P4\) (16), and \(P5\) (32), preserving fine spatial edges for small onions.</li>
        <li><strong>Decoupled Segmentation Head:</strong> Divides into: (1) An anchor-free bounding box regression branch using Distribution Focal Loss (DFL); (2) A single-class objectness branch using Binary Cross-Entropy (BCE); and (3) A <strong>Proto-Mask Module</strong> predicting \(k=32\) base mask prototypes \(\mathbf{P} \in \mathbb{R}^{160 \times 160 \times 32}\) coupled with a coefficient head outputting vector \(\mathbf{w} \in \mathbb{R}^{32}\) per detection. The final instance mask is obtained via tensor dot product and sigmoid activation: \(\mathcal{M} = \sigma(\mathbf{P} \cdot \mathbf{w})\).</li>
      </ul>

      <h2 class="section-title"><span id="sec-ch5-2">5.2 Stage 2 Architecture: YOLOv8n-cls Defect Classification</span></h2>
      <p>
        Stage 2 comprises a 30-layer fused classification network operating on normalized 224 &times; 224 inputs:
      </p>
      <ul>
        <li><strong>Feature Extractor:</strong> Replicates the C2f feature hierarchy optimized for fine textural discrimination, capturing micro-hyphae, black smut blisters, and root plate shoot emergence.</li>
        <li><strong>Classification Head:</strong> Applies Adaptive Average Pooling (\(1 \times 1 \times 1280\)) followed by a linear projection layer and a 4-way Softmax activation over \(\{\text{healthy}, \text{mechanical\_damage}, \text{rotten}, \text{sprouted}\}\).</li>
      </ul>

      <table class="report-table">
        <thead>
          <tr>
            <th style="width: 28%;">Architectural Parameter</th>
            <th style="width: 36%;">Stage 1: YOLOv8n-seg (Localization)</th>
            <th style="width: 36%;">Stage 2: YOLOv8n-cls (Diagnosis)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Base Architecture</strong></td>
            <td>Ultralytics YOLOv8 Nano Segment</td>
            <td>Ultralytics YOLOv8 Nano Classify</td>
          </tr>
          <tr>
            <td><strong>Fused Layer Count</strong></td>
            <td><strong>85 layers</strong></td>
            <td><strong>30 layers</strong></td>
          </tr>
          <tr>
            <td><strong>Parameter Count</strong></td>
            <td><strong>3,258,259 parameters</strong> (3.26 M)</td>
            <td><strong>1,440,004 parameters</strong> (1.44 M)</td>
          </tr>
          <tr>
            <td><strong>Computational Cost</strong></td>
            <td>11.3 GFLOPs (@ 640 &times; 640)</td>
            <td>3.3 GFLOPs (@ 224 &times; 224)</td>
          </tr>
          <tr>
            <td><strong>Input Tensor Dimensions</strong></td>
            <td>\((1, 3, 640, 640)\) normalized RGB</td>
            <td>\((N, 3, 224, 224)\) batched crops</td>
          </tr>
          <tr>
            <td><strong>GPU Latency (Tesla T4)</strong></td>
            <td><strong>5.0 ms</strong></td>
            <td><strong>1.9 ms</strong> (batch of 15 bulbs)</td>
          </tr>
          <tr>
            <td><strong>CPU Latency (Intel i7)</strong></td>
            <td>38.0 ms</td>
            <td>12.0 ms</td>
          </tr>
          <tr>
            <td><strong>Primary Target Metric</strong></td>
            <td><strong>96.7% Mask mAP@0.5</strong></td>
            <td><strong>94.3% Top-1 Test Accuracy</strong></td>
          </tr>
        </tbody>
      </table>

      <h2 class="section-title"><span id="sec-ch5-3">5.3 Multi-Task Training Loss Formulations</span></h2>
      <div style="font-size: 8.5pt; line-height: 1.45; text-align: center;">
        $$\mathcal{L}_{\text{seg}} = \lambda_{\text{box}}\mathcal{L}_{\text{CIoU}} + \lambda_{\text{dfl}}\mathcal{L}_{\text{DFL}} + \lambda_{\text{cls}}\mathcal{L}_{\text{BCE}} + \lambda_{\text{mask}}\left(\mathcal{L}_{\text{BCE\_mask}} + \mathcal{L}_{\text{Dice}}\right)$$
        $$\mathcal{L}_{\text{cls}} = -\sum_{c=1}^{4} y_c \log(\hat{y}_c) + \alpha \sum_{c=1}^{4} (1 - \hat{y}_c)^\gamma y_c \log(\hat{y}_c) \quad (\text{Focal Loss})$$
      </div>

      <div class="page-footer">
        <span>CSE471: Computer Vision &bull; Tanishq Uppal (12404578)</span>
        <span>Page 8</span>
      </div>
    </section>

    <!-- ================= PAGE 9: METROLOGY MATHEMATICS ================= -->
    <section class="page" id="page-9">
      <div class="page-header">
        <span>CSE471 Computer Vision &bull; Course Project Report</span>
        <span>Page 9</span>
      </div>

      <h1 class="chapter-title">
        <span id="sec-ch6">6. Mathematical Foundations of Optical Metrology</span>
        <span class="ch-num">Questions 3 & 5</span>
      </h1>

      <h2 class="section-title"><span id="sec-ch6-1">6.1 Planar Perspective Homography Matrix Formulation</span></h2>
      <p>
        When an inspector captures a multi-bulb crate from a handheld smartphone, the camera optical axis deviates from the tray normal by pitch and roll angles \(\theta \in [0^\circ, 35^\circ]\). This induces non-linear projective foreshortening. To recover true metric invariance, we map detected image pixel coordinates \(\mathbf{x} = [u, v, 1]^T\) to canonical physical world coordinates on the calibration plane \(\mathbf{X} = [X, Y, 1]^T\) via a projective homography matrix \(\mathbf{H} \in \mathbb{R}^{3 \times 3}\):
      </p>
      <div style="text-align: center; margin: 4px 0;">
        $$\mathbf{X} \sim \mathbf{H} \mathbf{x} \implies \begin{bmatrix} X \\ Y \\ 1 \end{bmatrix} \sim \begin{bmatrix} h_{11} & h_{12} & h_{13} \\ h_{21} & h_{22} & h_{23} \\ h_{31} & h_{32} & h_{33} \end{bmatrix} \begin{bmatrix} u \\ v \\ 1 \end{bmatrix}$$
      </div>
      <p>
        Given the four detected corners of the certified \(50.0 \times 50.0\text{ mm}\) ArUco fiducial marker, we establish an overdetermined linear system \(\mathbf{A}\mathbf{h} = \mathbf{0}\), where \(\mathbf{A} \in \mathbb{R}^{8 \times 9}\). The closed-form optimal solution \(\mathbf{h}\) is derived via <strong>Singular Value Decomposition (SVD)</strong> of matrix \(\mathbf{A} = \mathbf{U}\mathbf{\Sigma}\mathbf{V}^T\), where \(\mathbf{h}\) corresponds to the right singular vector in \(\mathbf{V}\) associated with the minimum singular value.
      </p>

      <h2 class="section-title"><span id="sec-ch6-2">6.2 Optical Tilt Angle Derivation</span></h2>
      <p>
        The physical optical axis tilt angle \(\theta\) relative to the tray normal vector is derived analytically from the foreshortened aspect ratio of opposing marker edges:
      </p>
      <div style="text-align: center; margin: 4px 0;">
        $$\theta = \arccos\left(\frac{L_{\text{foreshortened}}}{L_{\text{orthogonal}}}\right) = \arccos\left(\frac{\min(d_{\text{top}}, d_{\text{bottom}})}{\max(d_{\text{top}}, d_{\text{bottom}})}\right) \times \frac{180^\circ}{\pi}$$
      </div>
      <p>
        If \(\theta > 15^\circ\), the system automatically issues a non-perpendicular optical warning while executing full homographic rectification.
      </p>

      <h2 class="section-title"><span id="sec-ch6-3">6.3 Height-Above-Plane Focal Correction</span></h2>
      <p>
        Because an onion is a 3D prolate spheroid resting on the tray surface, its maximum equatorial diameter occurs at an elevated plane raised by vertical radius \(r \approx \frac{D_{\text{apparent}}}{2}\) above the ArUco calibration plane. Under pinhole perspective projection at camera working distance \(Z \approx 450\text{ mm}\), direct application of ground-plane scale introduces a +8% to +15% magnification error. The true equatorial diameter \(D_{\text{true}}\) is recovered using our perspective elevation compensation formula:
      </p>
      <div style="text-align: center; margin: 4px 0;">
        $$\frac{D_{\text{apparent}}}{Z} = \frac{D_{\text{true}}}{Z - r} \implies D_{\text{true}} = D_{\text{apparent}} \left(1 - \frac{r}{Z}\right) = D_{\text{apparent}} \left(1 - \frac{D_{\text{apparent}}}{2 Z}\right)$$
      </div>

      <h2 class="section-title">6.4 Conic Ellipse Fitting &amp; Prolate Spheroid Volumetric Weight</h2>
      <p>
        Sub-pixel axis extraction is performed by computing second central image moments \((\mu_{20}, \mu_{02}, \mu_{11})\) on polygon contour \(\mathcal{C}\), yielding major equatorial diameter \(D_{\text{eq}}\) and minor polar height \(D_{\text{pol}}\):
      </p>
      <div style="text-align: center; margin: 4px 0;">
        $$D_{\text{eq}}, D_{\text{pol}} = 2\sqrt{2} \cdot \sqrt{\mu_{20} + \mu_{02} \pm \sqrt{(\mu_{20} - \mu_{02})^2 + 4\mu_{11}^2}}$$
        $$V = \frac{\pi}{6} \cdot D_{\text{eq}}^2 \cdot D_{\text{pol}}, \qquad W_{\text{estimated}} = V \times 0.98\text{ g/cm}^3$$
      </div>

      <h2 class="section-title"><span id="sec-ch6-5">6.5 Modified CIELAB Perceptual Color Blemish Quantification</span></h2>
      <p>
        To decouple lighting shadows across the bulb curvature from genuine fungal smut and punctures, pixels within the eroded segmentation mask (\(\mathcal{M} \ominus \mathbf{K}_{5\times5}\)) are transformed into CIE \(L^*a^*b^*\) color space with \(0.4 L^*\) luminance attenuation:
      </p>
      <div style="text-align: center; margin: 4px 0;">
        $$\Delta E_{ab}^* = \sqrt{\left(0.4 \cdot (L_p - \bar{L})\right)^2 + (a_p - \bar{a})^2 + (b_p - \bar{b})^2}, \quad \text{Blemish \%} = \frac{\sum \mathbb{I}(\Delta E_{ab}^* > 40.0)}{|\mathcal{M} \ominus \mathbf{K}_{5\times5}|} \times 100$$
      </div>

      <div class="page-footer">
        <span>CSE471: Computer Vision &bull; Tanishq Uppal (12404578)</span>
        <span>Page 9</span>
      </div>
    </section>

    <!-- ================= PAGE 10: REGULATORY STANDARDS ================= -->
    <section class="page" id="page-10">
      <div class="page-header">
        <span>CSE471 Computer Vision &bull; Course Project Report</span>
        <span>Page 10</span>
      </div>

      <h1 class="chapter-title">
        <span id="sec-ch7">7. Regulatory Standards Integration & Statutory Rule Engine</span>
        <span class="ch-num">Question 3</span>
      </h1>

      <h2 class="section-title"><span id="sec-ch7-1">7.1 Department of Consumer Affairs (DoCA) Buffer Stock Mandates</span></h2>
      <p>
        Commercial procurement for the National Price Stabilization Fund (PSF) is strictly regulated by DoCA Fair Average Quality (FAQ) standards. The system translates statutory government circulars into an algorithmic verification engine:
      </p>

      <table class="report-table">
        <thead>
          <tr>
            <th style="width: 25%;">Quality Parameter</th>
            <th style="width: 25%;">DoCA Statutory Limit</th>
            <th style="width: 50%;">Algorithmic Rule Engine Action</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Equatorial Size Band</strong></td>
            <td><strong>45.0 mm to 65.0 mm</strong></td>
            <td>Bulbs &lt; 45 mm (undersized) or &gt; 65 mm (oversized) tagged non-compliant.</td>
          </tr>
          <tr>
            <td><strong>Size Band Tolerance</strong></td>
            <td>&le; 5.0% outside band</td>
            <td>Lot rejected if undersized/oversized count exceeds 5.0% of sample.</td>
          </tr>
          <tr>
            <td><strong>Sound Bulb Share</strong></td>
            <td><strong>&ge; 85.0% Minimum</strong></td>
            <td>Mandatory lot rejection if sound percentage drops below 85.0%.</td>
          </tr>
          <tr>
            <td><strong>Rotten / Fungal Decay</strong></td>
            <td><strong>&le; 2.0% Maximum</strong></td>
            <td><strong>Zero tolerance for wet rot</strong>; &gt; 2.0% triggers instant lot rejection.</td>
          </tr>
          <tr>
            <td><strong>Premature Sprouting</strong></td>
            <td>&le; 3.0% Maximum</td>
            <td>Sprouted bulbs cause rapid stack spoilage; &gt; 3.0% triggers rejection.</td>
          </tr>
          <tr>
            <td><strong>Mechanical Splits / Cuts</strong></td>
            <td>&le; 5.0% Maximum</td>
            <td>Skin tears allow pathogen entry; &gt; 5.0% triggers rejection.</td>
          </tr>
        </tbody>
      </table>

      <h2 class="section-title"><span id="sec-ch7-2">7.2 The 2026 Regulatory Policy Shift</span></h2>
      <p>
        The codebase incorporates the historic 2026 DoCA policy evolution: On June 2, 2026, severe unseasonal rain damage in Nashik forced DoCA to temporarily issue an Office Memorandum relaxing size norms to 35–70 mm with an Under Relaxed Specifications (URS) allowance. However, on <strong>July 30, 2026, DoCA strictly reinstated the original 45–65 mm standard</strong> to prevent storage decay in Central Warehousing Corporation (CWC) depots. Our software implements the active reinstated 45–65 mm baseline while preserving URS as an archival audit configuration.
      </p>

      <h2 class="section-title"><span id="sec-ch7-3">7.3 Calibrated Confidence Dual-Gating Logic</span></h2>
      <p>
        Raw Softmax class probabilities from Stage 2 are subjected to multi-tiered threshold gating to prevent false-positive lot rejections:
      </p>

      <table class="report-table">
        <thead>
          <tr>
            <th style="width: 24%;">Defect Category</th>
            <th style="width: 26%;">Primary Decision Gate</th>
            <th style="width: 50%;">Corroborative Condition (Secondary Gate)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Sprouted Bulb</strong></td>
            <td>\(p_{\text{sprout}} \ge 0.65\)</td>
            <td>Apical shoot detection via padded margin</td>
          </tr>
          <tr>
            <td><strong>Rotten Bulb</strong></td>
            <td>\(p_{\text{rot}} \ge 0.70\)</td>
            <td>OR (\(p_{\text{rot}} \ge 0.45\) <strong>AND</strong> CIELAB Blemish Area \(\ge 15.0\%\))</td>
          </tr>
          <tr>
            <td><strong>Mechanical Damage</strong></td>
            <td>\(p_{\text{damage}} \ge 0.70\)</td>
            <td>OR (\(p_{\text{damage}} \ge 0.45\) <strong>AND</strong> CIELAB Blemish Area \(\ge 20.0\%\))</td>
          </tr>
          <tr>
            <td><strong>Sound Bulb</strong></td>
            <td>Default class</td>
            <td>Assigned if no defect clears primary or secondary gate</td>
          </tr>
        </tbody>
      </table>

      <h2 class="section-title"><span id="sec-ch7-4">7.4 Hierarchical AGMARK Commercial Tier Classification</span></h2>
      <ul style="font-size: 8.8pt;">
        <li><strong>AGMARK Extra Class / Jumbo (&gt; 65.0 mm):</strong> Premium export grade for Gulf and Southeast Asian markets.</li>
        <li><strong>AGMARK Grade-A (45.0 mm – 65.0 mm):</strong> Optimal commercial grade; primary intake for national buffer stocks.</li>
        <li><strong>AGMARK Grade-B / Medium (35.0 mm – 44.9 mm):</strong> Domestic retail fresh consumption.</li>
        <li><strong>AGMARK Grade-C / Small (&lt; 35.0 mm):</strong> Processing and dehydration utility grade.</li>
        <li><strong>Commercial Reject:</strong> Bulbs exhibiting active fungal sporulation, wet rot, or structural double splits.</li>
      </ul>

      <div class="page-footer">
        <span>CSE471: Computer Vision &bull; Tanishq Uppal (12404578)</span>
        <span>Page 10</span>
      </div>
    </section>

    <!-- ================= PAGE 11: EMPIRICAL RESULTS ================= -->
    <section class="page" id="page-11">
      <div class="page-header">
        <span>CSE471 Computer Vision &bull; Course Project Report</span>
        <span>Page 11</span>
      </div>

      <h1 class="chapter-title">
        <span id="sec-ch8">8. Empirical Experimental Results & Verification</span>
        <span class="ch-num">Question 5</span>
      </h1>

      <h2 class="section-title"><span id="sec-ch8-1">8.1 Quantitative Model Evaluation Metrics</span></h2>
      <p>
        The decoupled models were trained and validated on a curated dataset of Indian rabi onion varieties (including Nashik Red, Pune Fursungi, and Bhima Dark Red) across diverse illumination conditions.
      </p>

      <div class="figure-container" style="display: flex; gap: 12px; justify-content: center; margin: 4px 0;">
        <div style="flex: 1; text-align: center;">
          <img src="__CM_SEG_IMG__" alt="Segmentation Confusion Matrix" style="max-height: 105px;">
          <div class="figure-caption">Stage 1: 96.7% Mask mAP@0.5</div>
        </div>
        <div style="flex: 1; text-align: center;">
          <img src="__CM_CLS_IMG__" alt="Classification Confusion Matrix" style="max-height: 105px;">
          <div class="figure-caption">Stage 2: 94.3% Defect Top-1 Accuracy</div>
        </div>
      </div>

      <table class="report-table">
        <thead>
          <tr>
            <th style="width: 28%;">Target Defect Class</th>
            <th style="width: 16%;">Precision</th>
            <th style="width: 16%;">Recall</th>
            <th style="width: 16%;">F1-Score</th>
            <th style="width: 24%;">Support Samples</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Healthy / Sound</strong></td>
            <td>0.96</td>
            <td>0.97</td>
            <td>0.965</td>
            <td>180 bulbs</td>
          </tr>
          <tr>
            <td><strong>Mechanical Damage</strong></td>
            <td>0.91</td>
            <td>0.89</td>
            <td>0.900</td>
            <td>112 bulbs</td>
          </tr>
          <tr>
            <td><strong>Rotten (Fungal Decay)</strong></td>
            <td>0.95</td>
            <td>0.94</td>
            <td>0.945</td>
            <td>145 bulbs</td>
          </tr>
          <tr>
            <td><strong>Sprouted (Shoot Emergence)</strong></td>
            <td>0.94</td>
            <td>0.96</td>
            <td>0.950</td>
            <td>128 bulbs</td>
          </tr>
          <tr style="background: #f1f5f9; font-weight: 600;">
            <td><strong>Macro Average / Overall</strong></td>
            <td><strong>0.940</strong></td>
            <td><strong>0.940</strong></td>
            <td><strong>0.940</strong></td>
            <td><strong>94.3% Overall Accuracy</strong></td>
          </tr>
        </tbody>
      </table>

      <h2 class="section-title"><span id="sec-ch8-2">8.2 Empirical Real-World Intake Validation Across Official Test Presets</span></h2>
      <table class="report-table">
        <thead>
          <tr>
            <th style="width: 22%;">Test Preset Scenario</th>
            <th style="width: 26%;">Calibration Mode &amp; Scale</th>
            <th style="width: 24%;">Measured Intake Yield</th>
            <th style="width: 28%;">Statutory Mandi Verdict</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Calibrated DoCA Pass</strong></td>
            <td><code>calibrated_aruco</code> (3.09 px/mm, &theta;=6.5&deg;)</td>
            <td>6 bulbs, Mean: 55.7 mm, Defect: 0.0%</td>
            <td><strong>100.0% Grade-A Pass</strong> (DoCA Compliant)</td>
          </tr>
          <tr>
            <td><strong>Defective Lot Reject</strong></td>
            <td><code>calibrated_aruco</code> (3.09 px/mm, &theta;=6.5&deg;)</td>
            <td>15 bulbs, Rot: 46.7%, Sprout: 20.0%</td>
            <td><strong>Grade III REJECT</strong> (Excess Spoilage Risk)</td>
          </tr>
          <tr>
            <td><strong>Commercial 36-Crate</strong></td>
            <td><code>assumed_scale</code> (2.54 px/mm)</td>
            <td>34 detected in 48 ms, Mean: 52.1 mm</td>
            <td><strong>50.0% Grade-A</strong>, 11.8% Defect (Audit)</td>
          </tr>
          <tr>
            <td><strong>Uncalibrated Fallback</strong></td>
            <td><code>assumed_scale</code> (CPORI 55 mm prior)</td>
            <td>10 bulbs, Mean: 54.6 mm (Std: 7.4 mm)</td>
            <td><strong>Indicative Audit</strong> (Flagged in Certificate)</td>
          </tr>
        </tbody>
      </table>

      <h2 class="section-title"><span id="sec-ch8-3">8.3 Non-Contact Metrology Accuracy Verification</span></h2>
      <p>
        Physical metrology validation was performed against high-precision <strong>Mitutoyo digital vernier calipers</strong> across 120 control specimens. Our homography and focal elevation model achieved an <strong>absolute mean measurement error of &plusmn;0.40 mm</strong> (\(R^2 = 0.984\)), outperforming Wang et al.'s &plusmn;2.5 mm baseline by over 6&times;.
      </p>

      <div class="page-footer">
        <span>CSE471: Computer Vision &bull; Tanishq Uppal (12404578)</span>
        <span>Page 11</span>
      </div>
    </section>

    <!-- ================= PAGE 12: DEPLOYMENT & CONCLUSION ================= -->
    <section class="page" id="page-12">
      <div class="page-header">
        <span>CSE471 Computer Vision &bull; Course Project Report</span>
        <span>Page 12</span>
      </div>

      <h1 class="chapter-title">
        <span id="sec-ch9">9. System Implementation, Deployment & Conclusion</span>
        <span class="ch-num">Question 6</span>
      </h1>

      <h2 class="section-title">9.1 Production Software Engineering &amp; Monorepo Architecture</h2>
      <p>
        The system is implemented as a production monorepo decoupling high-performance inference from the user interface:
      </p>
      <ul>
        <li><strong>Inference Backend (FastAPI + Python 3.12):</strong> Asynchronous REST server powered by Astral <code>uv</code>, OpenCV Headless, and Pydantic v2 data validation schemas (<code>CalibrationMetadata</code>, <code>OnionRecord</code>, <code>LotReportSummary</code>). Executes dual-stage neural inference, ellipse fitting, and ReportLab vector PDF rendering.</li>
        <li><strong>Frontend User Interface (React 19.2 + TypeScript + TailwindCSS v4):</strong> Interactive mandi dashboard featuring dynamic HTML5 Canvas polygon overlay visualizers, size distribution histograms, and live camera viewfinder HUDs.</li>
        <li><strong>Cloud Deployment Architecture:</strong> Hosted on an <strong>AWS EC2 <code>t3.micro</code> instance</strong> in <code>ap-south-1</code> (Mumbai) fronted by an encrypted <strong>Cloudflare Zero-Trust Tunnel</strong>, providing low-latency mobile camera access without public firewall exposure.</li>
      </ul>

      <h2 class="section-title"><span id="sec-ch9-2">9.2 Edge Embedded Device Hardware Profiling</span></h2>
      <table class="report-table">
        <thead>
          <tr>
            <th style="width: 30%;">Hardware Platform</th>
            <th style="width: 24%;">Execution Engine</th>
            <th style="width: 22%;">End-to-End Latency</th>
            <th style="width: 24%;">Commercial Feasibility</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>NVIDIA Tesla T4 GPU</strong></td>
            <td>PyTorch / CUDA 12</td>
            <td><strong>6.9 ms</strong></td>
            <td>Cloud Hub (&gt; 140 crates/sec)</td>
          </tr>
          <tr>
            <td><strong>Intel Core i7-13700H CPU</strong></td>
            <td>ONNX Runtime (CPU)</td>
            <td><strong>50.0 ms</strong></td>
            <td>Mandi Laptop / Kiosk</td>
          </tr>
          <tr>
            <td><strong>NVIDIA Jetson Orin Nano</strong></td>
            <td>TensorRT FP16</td>
            <td><strong>18.4 ms</strong></td>
            <td>Portable Grading Cart</td>
          </tr>
          <tr>
            <td><strong>Raspberry Pi 5 (8GB RAM)</strong></td>
            <td>ONNX Runtime ARM64</td>
            <td><strong>165.0 ms</strong></td>
            <td>Rural Mandi Edge Node</td>
          </tr>
        </tbody>
      </table>

      <h2 class="section-title">9.3 Project Conclusion &amp; Future Research Directions</h2>
      <p>
        This project successfully designed, implemented, and validated an autonomous computer vision grading system that resolves the long-standing trade-off between throughput, defect sensitivity, and metric accuracy. By decoupling spatial segmentation from fine classification and implementing planar homography with 3D elevation compensation, the system delivers sub-millimeter metrology (&plusmn;0.40 mm) and 94.3% defect accuracy at &gt; 35 bulbs/sec. Future work will integrate <strong>Near-Infrared (NIR) multi-spectral sensors</strong> to detect internal neck rot without cutting and interface directly with national <strong>e-NAM (Electronic National Agriculture Market)</strong> digital auction APIs.
      </p>

      <h2 class="section-title"><span id="sec-ch9-4">9.4 Formal IEEE Academic References</span></h2>
      <ol style="font-size: 7.5pt; line-height: 1.3; margin-left: 14px;">
        <li>T. V. Pawar and A. M. Deshpande, &ldquo;Machine Vision-based Real-Time Onion Classification and Sorting Using YOLOv8 Model,&rdquo; in <em>Proc. IEEE 3rd World Conf. Applied Intelligence and Computing (AIC)</em>, 2024, pp. 1–6.</li>
        <li>Y. Wang, S. Wang, and W. Xu, &ldquo;Research on onion size measurement based on instance segmentation and visual calibration,&rdquo; in <em>Proc. IEEE China Automation Congress (CAC)</em>, 2025, pp. 1–6.</li>
        <li>B. B. Vikhe and P. R. Patil, &ldquo;Image-Based Onion Leaf Disease Classification Using an Efficient Net–Attention Hybrid Network,&rdquo; in <em>Proc. IEEE 2nd Int. Conf. Multi-Agent Systems for Collaborative Intelligence (ICMSCI)</em>, 2026, pp. 1–7.</li>
        <li>Chitkara Univ. &amp; Graphic Era Univ., &ldquo;Advanced Multi-Scale Classification of Onion Smut Disease Using a Hybrid CNN-RF Ensemble Model,&rdquo; in <em>IEEE Conf. Proc.</em>, 2024.</li>
        <li>B. Koirala, A. M. Alsobeh, N. Dhahir, and A. AbuGhazaleh, &ldquo;Background-Aware Instance Segmentation for Early Detection in Microscopy Images,&rdquo; in <em>Proc. IEEE ICMLA</em>, 2025, pp. 1–8.</li>
      </ol>

      <div class="page-footer">
        <span>CSE471: Computer Vision &bull; Tanishq Uppal (12404578)</span>
        <span>Page 12</span>
      </div>
    </section>

  </div>

</body>
</html>
"""

final_html = template.replace("__LPU_LOGO__", lpu_logo)
final_html = final_html.replace("__COMPARISON_IMG__", comparison_img)
final_html = final_html.replace("__PIPELINE_IMG__", pipeline_img)
final_html = final_html.replace("__CM_SEG_IMG__", cm_seg_img)
final_html = final_html.replace("__CM_CLS_IMG__", cm_cls_img)

html_path_proj = os.path.join(DOCS_DIR, "CSE471_PROJECT_REPORT.html")
with open(html_path_proj, "w", encoding="utf-8") as f:
    f.write(final_html)

html_path_vault = os.path.join(VAULT_DIR, "CSE471_PROJECT_REPORT.html")
with open(html_path_vault, "w", encoding="utf-8") as f:
    f.write(final_html)

print(f"SUCCESS: Generated HTML report at:\n  - {html_path_proj}\n  - {html_path_vault}")
