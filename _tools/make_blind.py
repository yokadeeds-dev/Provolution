"""
make_blind.py — Strip author details for double-blind review
Creates: MANUSCRIPT_DRAFT_v0.1_BLIND.md + TITLE_PAGE.md
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = ROOT / 'manuscript' / 'MANUSCRIPT_DRAFT_v0.1.md'
out_dir = ROOT / 'manuscript' / '_blind_out'   # nicht eingecheckt (.gitignore)
out_dir.mkdir(exist_ok=True)
blind_out = out_dir / 'MANUSCRIPT_DRAFT_v0.1_BLIND.md'
title_out = out_dir / 'TITLE_PAGE.md'

with open(src, encoding='utf-8') as f:
    content = f.read().replace('\r\n', '\n')

# Extract author block (between first --- and ## Abstract)
author_block_match = re.search(
    r'(\*\*Draft v0\.1.*?\*\*\n\n---\n\n)(.*?)(\n---\n\n## Abstract)',
    content, re.DOTALL
)

author_block = author_block_match.group(2).strip() if author_block_match else ""

# Create blind version — replace author block
blind = re.sub(
    r'(\*\*Draft v0\.1.*?\*\*\n\n---\n\n).*?(\n---\n\n## Abstract)',
    r'\1**[Author details removed for blind peer review]**\2',
    content, flags=re.DOTALL
)

# Also anonymize any self-references in body (GitHub URL, framework name is ok, author name is not)
blind = blind.replace('Tobias Dietz', '[Author]')
blind = blind.replace('yokadeeds-dev@provolution.org', '[contact removed]')
blind = blind.replace('ORCID: 0009-0006-2349-9002', '')
blind = blind.replace('Independent Researcher, Hamm (Westfalen), Germany', '[Affiliation removed]')
blind = blind.replace(
    'https://github.com/yokadeeds-dev/Provolution',
    '[Repository URL withheld for blind peer review — available upon request or post-acceptance]'
)

with open(blind_out, 'w', encoding='utf-8') as f:
    f.write(blind)
print(f'Blind manuscript: {blind_out}')

# Create title page
title_page = f"""# TITLE PAGE — Author Details

**Title:**
Probatio Systemica & Provolution: A Systematic, Quantified Framework for Climate Transformation

**Draft:** v0.1 — 2026-04-18

---

**Author:**
Tobias Dietz
ORCID: 0009-0006-2349-9002
Contact: yokadeeds-dev@provolution.org

**Affiliation:**
Independent Researcher, Hamm (Westfalen), Germany

---

**Competing Interests:** None declared.
**Funding:** Self-funded / independent research.
**Data Availability:** All data, formulas, and application templates available at https://github.com/yokadeeds-dev/Provolution (CC0 1.0).

---

**Corresponding Author:**
Tobias Dietz
yokadeeds-dev@provolution.org
"""

with open(title_out, 'w', encoding='utf-8') as f:
    f.write(title_page)
print(f'Title page: {title_out}')
