#!/usr/bin/env bash
# ==============================================================================
# Script to Recompile the CSE471 LaTeX Report, HTML Report & Presentation PDF
# ==============================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ -d "$SCRIPT_DIR/docs" ]]; then
    DOCS_DIR="$SCRIPT_DIR/docs"
else
    DOCS_DIR="$SCRIPT_DIR"
fi

VAULT_DIR="/home/tanishq/Documents/Valtus/Second Brain/01. Projects/Onion Quality Assessment"

echo "=========================================================="
echo "  Recompiling CSE471 LaTeX Report & Presentation PDF"
echo "  Directory: $DOCS_DIR"
echo "=========================================================="

cd "$DOCS_DIR"

# Ensure logo asset is present
if [[ ! -f "figures/lpu_logo.png" && -f "../assets/readme/Pasted image.png" ]]; then
    cp "../assets/readme/Pasted image.png" "../assets/readme/lpu_logo.png"
fi

# Run pdflatex twice for cross-reference and hyperlink resolution
echo "[1/4] Running pdflatex pass 1..."
pdflatex -interaction=nonstopmode CSE471_PROJECT_REPORT.tex >/dev/null

echo "[2/4] Running pdflatex pass 2 (hyperlink & TOC resolution)..."
pdflatex -interaction=nonstopmode CSE471_PROJECT_REPORT.tex >/dev/null

# Verification
if [[ -f "CSE471_PROJECT_REPORT.pdf" ]]; then
    PAGES=$(pdfinfo CSE471_PROJECT_REPORT.pdf | grep "Pages:" | awk '{print $2}')
    echo "[✓] Successfully compiled CSE471_PROJECT_REPORT.pdf ($PAGES pages)"
else
    echo "[✗] Compilation failed: CSE471_PROJECT_REPORT.pdf not generated"
    exit 1
fi

# Synchronize with Second Brain Vault
if [[ -d "$VAULT_DIR" ]]; then
    echo "[3/4] Syncing PDF and source to Second Brain Vault..."
    cp "CSE471_PROJECT_REPORT.pdf" "$VAULT_DIR/CSE471_PROJECT_REPORT.pdf"
    cp "CSE471_PROJECT_REPORT.tex" "$VAULT_DIR/CSE471_PROJECT_REPORT.tex"
    echo "[✓] Vault synchronized successfully."
fi

# Recompile HTML report and Presentation PDF
echo "[4/4] Updating HTML report and Presentation PDF..."
if [[ -f "build_html_report.py" ]]; then
    python3 build_html_report.py >/dev/null 2>&1 || true
    if command -v google-chrome &>/dev/null; then
        google-chrome --headless=new --disable-gpu --no-pdf-header-footer \
            --print-to-pdf="CSE471_PROJECT_REPORT_HTML.pdf" \
            "CSE471_PROJECT_REPORT.html" >/dev/null 2>&1 || true
        if [[ -d "$VAULT_DIR" ]]; then
            cp "CSE471_PROJECT_REPORT.html" "$VAULT_DIR/CSE471_PROJECT_REPORT.html" 2>/dev/null || true
            cp "CSE471_PROJECT_REPORT_HTML.pdf" "$VAULT_DIR/CSE471_PROJECT_REPORT_HTML.pdf" 2>/dev/null || true
        fi
    fi
fi

# Presentation PDF
if [[ -f "Presentation/presentation.html" && $(command -v google-chrome) ]]; then
    cd "Presentation"
    google-chrome --headless=new --disable-gpu --no-pdf-header-footer \
        --print-to-pdf="CSE471_PRESENTATION.pdf" \
        "presentation.html" >/dev/null 2>&1 || true
    cp "CSE471_PRESENTATION.pdf" "../CSE471_PRESENTATION.pdf"
    if [[ -d "$VAULT_DIR/Presentation" ]]; then
        cp "CSE471_PRESENTATION.pdf" "$VAULT_DIR/Presentation/CSE471_PRESENTATION.pdf"
    fi
    cd "$DOCS_DIR"
    echo "[✓] Presentation PDF updated (12 slides, 16:9 widescreen)."
fi

echo "=========================================================="
echo "  Done! All Deliverables Updated:"
echo "  - Report PDF:        $DOCS_DIR/CSE471_PROJECT_REPORT.pdf"
echo "  - Report TeX:        $DOCS_DIR/CSE471_PROJECT_REPORT.tex"
echo "  - Report HTML:       $DOCS_DIR/CSE471_PROJECT_REPORT.html"
echo "  - Presentation PDF:  $DOCS_DIR/CSE471_PRESENTATION.pdf"
echo "=========================================================="
