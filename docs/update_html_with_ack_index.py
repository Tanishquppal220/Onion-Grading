import re

with open("/home/tanishq/Projects/Onion_grading_new/docs/build_html_report.py", "r", encoding="utf-8") as f:
    code = f.read()

# Update screen nav links
old_nav = """    <div class="links">
      <a href="#page-1">Cover</a>
      <a href="#page-2">1. Problem</a>
      <a href="#page-3">2. Literature</a>
      <a href="#page-4">3. Proposed</a>
      <a href="#page-5">4. Pipeline</a>
      <a href="#page-6">5. Models</a>
      <a href="#page-7">6. Metrology</a>
      <a href="#page-8">7. Standards</a>
      <a href="#page-9">8. Results</a>
      <a href="#page-10">9. Conclusion</a>
    </div>"""

new_nav = """    <div class="links">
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
    </div>"""

code = code.replace(old_nav, new_nav)

# Acknowledgement and Index HTML sections
ack_index_html = """    <!-- ================= PAGE 2: ACKNOWLEDGEMENT ================= -->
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
"""

# Shift page ids in existing chapters from page-2..10 to page-4..12
# We do reverse replacement to avoid collision
for p in range(10, 1, -1):
    new_p = p + 2
    code = code.replace(f'id="page-{p}"', f'id="page-{new_p}"')
    code = code.replace(f'<span>Page {p}</span>', f'<span>Page {new_p}</span>')
    code = re.sub(rf'<!-- =+ PAGE {p}: ([^=]+) =+ -->', rf'<!-- ================= PAGE {new_p}: \1 ================= -->', code)

# Insert ack_index_html right before PAGE 4 (which was PAGE 2)
p4_marker = '<!-- ================= PAGE 4: PROBLEM FORMULATION ================= -->'
code = code.replace(p4_marker, ack_index_html + "\n" + p4_marker)

with open("/home/tanishq/Projects/Onion_grading_new/docs/build_html_report.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated build_html_report.py with Acknowledgement and Index!")
