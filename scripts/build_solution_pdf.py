#!/usr/bin/env python3
"""Build the human-readable Erdős 1131 proof as a polished PDF."""

from __future__ import annotations

import argparse
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


INK = colors.HexColor("#172033")
MUTED = colors.HexColor("#5B6473")
ACCENT = colors.HexColor("#174A7E")
PALE = colors.HexColor("#EDF4FA")
RULE = colors.HexColor("#B8C9D9")


def register_fonts() -> None:
    mac_fonts = Path("/System/Library/Fonts/Supplemental")
    linux_fonts = Path("/usr/share/fonts/truetype/dejavu")
    if (mac_fonts / "Times New Roman.ttf").exists():
        font_dir = mac_fonts
        serif = "Times New Roman.ttf"
        serif_bold = "Times New Roman Bold.ttf"
        sans = "Arial.ttf"
        sans_bold = "Arial Bold.ttf"
        mono = "Courier New.ttf"
    else:
        font_dir = linux_fonts
        serif = "DejaVuSerif.ttf"
        serif_bold = "DejaVuSerif-Bold.ttf"
        sans = "DejaVuSans.ttf"
        sans_bold = "DejaVuSans-Bold.ttf"
        mono = "DejaVuSansMono.ttf"
    pdfmetrics.registerFont(
        TTFont("ProofSerif", str(font_dir / serif))
    )
    pdfmetrics.registerFont(
        TTFont("ProofSerifBold", str(font_dir / serif_bold))
    )
    pdfmetrics.registerFont(TTFont("ProofSans", str(font_dir / sans)))
    pdfmetrics.registerFont(
        TTFont("ProofSansBold", str(font_dir / sans_bold))
    )
    pdfmetrics.registerFont(
        TTFont("ProofMono", str(font_dir / mono))
    )


def build_styles() -> dict[str, ParagraphStyle]:
    sample = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "ProofTitle",
            parent=sample["Title"],
            fontName="ProofSerifBold",
            fontSize=22,
            leading=27,
            textColor=INK,
            alignment=TA_LEFT,
            spaceAfter=10,
        ),
        "subtitle": ParagraphStyle(
            "ProofSubtitle",
            parent=sample["Normal"],
            fontName="ProofSans",
            fontSize=9.4,
            leading=13,
            textColor=MUTED,
            spaceAfter=20,
        ),
        "h1": ParagraphStyle(
            "ProofH1",
            parent=sample["Heading1"],
            fontName="ProofSerifBold",
            fontSize=14,
            leading=18,
            textColor=ACCENT,
            spaceBefore=14,
            spaceAfter=7,
            keepWithNext=True,
        ),
        "h2": ParagraphStyle(
            "ProofH2",
            parent=sample["Heading2"],
            fontName="ProofSerifBold",
            fontSize=11,
            leading=14,
            textColor=INK,
            spaceBefore=9,
            spaceAfter=5,
            keepWithNext=True,
        ),
        "body": ParagraphStyle(
            "ProofBody",
            parent=sample["BodyText"],
            fontName="ProofSerif",
            fontSize=9.25,
            leading=13.25,
            textColor=INK,
            alignment=TA_JUSTIFY,
            spaceAfter=7,
            allowWidows=0,
            allowOrphans=0,
        ),
        "equation": ParagraphStyle(
            "ProofEquation",
            parent=sample["Normal"],
            fontName="ProofSans",
            fontSize=9.15,
            leading=13,
            textColor=INK,
            alignment=TA_CENTER,
            leftIndent=12,
            rightIndent=12,
            spaceBefore=4,
            spaceAfter=8,
        ),
        "callout": ParagraphStyle(
            "ProofCallout",
            parent=sample["BodyText"],
            fontName="ProofSerif",
            fontSize=10,
            leading=14.5,
            textColor=INK,
            alignment=TA_LEFT,
        ),
        "small": ParagraphStyle(
            "ProofSmall",
            parent=sample["BodyText"],
            fontName="ProofSans",
            fontSize=7.6,
            leading=10.5,
            textColor=MUTED,
        ),
        "table_head": ParagraphStyle(
            "ProofTableHead",
            parent=sample["BodyText"],
            fontName="ProofSansBold",
            fontSize=7.8,
            leading=10,
            textColor=colors.white,
        ),
        "table_body": ParagraphStyle(
            "ProofTableBody",
            parent=sample["BodyText"],
            fontName="ProofSans",
            fontSize=7.3,
            leading=9.7,
            textColor=INK,
        ),
        "code": ParagraphStyle(
            "ProofCode",
            parent=sample["Code"],
            fontName="ProofMono",
            fontSize=7.6,
            leading=10.3,
            textColor=INK,
            leftIndent=10,
            rightIndent=10,
            borderColor=RULE,
            borderWidth=0.5,
            borderPadding=7,
            backColor=colors.HexColor("#F7F9FB"),
            spaceBefore=4,
            spaceAfter=8,
        ),
    }


def make_page(canvas, doc) -> None:
    canvas.saveState()
    width, height = letter
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.45)
    canvas.line(doc.leftMargin, height - 0.46 * inch, width - doc.rightMargin, height - 0.46 * inch)
    canvas.setFont("ProofSans", 7.2)
    canvas.setFillColor(MUTED)
    canvas.drawString(doc.leftMargin, height - 0.35 * inch, "Erdos Problem 1131 - complete disproof")
    canvas.drawRightString(
        width - doc.rightMargin,
        height - 0.35 * inch,
        "Lean 4.28.0 / mathlib v4.28.0",
    )
    canvas.line(doc.leftMargin, 0.43 * inch, width - doc.rightMargin, 0.43 * inch)
    canvas.drawString(doc.leftMargin, 0.27 * inch, "Machine-checked companion source included")
    canvas.drawRightString(width - doc.rightMargin, 0.27 * inch, f"Page {doc.page}")
    canvas.restoreState()


def render(output: Path) -> None:
    register_fonts()
    s = build_styles()
    output.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(output),
        pagesize=letter,
        rightMargin=0.67 * inch,
        leftMargin=0.67 * inch,
        topMargin=0.61 * inch,
        bottomMargin=0.57 * inch,
        title="Erdős Problem 1131 is false",
        author="Lean 4 formal proof artifact",
        subject="Complete disproof and formalization of Erdős Problem 1131",
    )

    story = []

    def P(text: str):
        story.append(Paragraph(text, s["body"]))

    def E(text: str):
        story.append(Paragraph(text, s["equation"]))

    def H(text: str):
        story.append(Paragraph(text, s["h1"]))

    story.append(Spacer(1, 0.08 * inch))
    story.append(Paragraph("Erdős Problem 1131 is false", s["title"]))
    story.append(
        Paragraph(
            "A complete disproof of the proposed first-order asymptotic, "
            "with a no-placeholder Lean 4 formalization",
            s["subtitle"],
        )
    )
    theorem = Paragraph(
        "<b>Theorem.</b> Let <i>M</i><sub>n</sub> be the infimum of the "
        "integrated sum of squared Lagrange basis polynomials over all "
        "distinct nodes in [-1,1]. Then the sequence "
        "<i>n</i>(2 - <i>M</i><sub>n</sub>) does <b>not</b> converge to 1. "
        "In fact, for every <i>N</i> >= 24780,<br/><br/>"
        "<b>(N+1)(2 - M<sub>N+1</sub>) >= 106/105 &gt; 1.</b>",
        s["callout"],
    )
    box = Table([[theorem]], colWidths=[doc.width])
    box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PALE),
                ("BOX", (0, 0), (-1, -1), 0.8, ACCENT),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
            ]
        )
    )
    story.extend([box, Spacer(1, 0.12 * inch)])

    H("1. Problem and strategy")
    P(
        "For distinct real nodes <i>x</i><sub>1</sub>,...,<i>x</i><sub>n</sub> "
        "in [-1,1], let <i>l</i><sub>k</sub> be the Lagrange cardinal "
        "polynomial and set"
    )
    E(
        "I<sub>n</sub>(x<sub>1</sub>,...,x<sub>n</sub>) "
        "= integral<sub>-1</sub><super>1</super> "
        "sum<sub>k=1</sub><super>n</super> |l<sub>k</sub>(x)|<super>2</super> dx,"
        "<br/>M<sub>n</sub> = inf I<sub>n</sub>."
    )
    P(
        "The infimum is retained throughout; no minimizer is assumed. To "
        "disprove the conjectured limit it suffices to give infinitely many "
        "admissible configurations whose scaled defects stay strictly above "
        "1. The construction below supplies a uniform gap of 1/105."
    )

    H("2. An explicit family of admissible nodes")
    P(
        "Write <i>b</i> = 1/6 and let <i>T</i><sub>m</sub> be the Chebyshev "
        "polynomial of the first kind. For <i>n</i> >= 2 define"
    )
    E("Q<sub>n</sub>(x) = T<sub>n</sub>(x) - b T<sub>n-2</sub>(x).")
    P("At the extrema of <i>T</i><sub>n</sub>, direct trigonometry gives")
    E(
        "Q<sub>n</sub>(cos(k pi/n)) = (-1)<super>k</super> "
        "[1 - b cos(2k pi/n)]."
    )
    P(
        "The bracket is positive because 0 &lt; b &lt; 1. Consecutive values "
        "therefore have opposite signs, so there is a root in each of the "
        "<i>n</i> disjoint intervals"
    )
    E("(cos((k+1)pi/n), cos(k pi/n)), &nbsp; 0 &lt;= k &lt; n.")
    P(
        "Since <i>Q</i><sub>n</sub> has degree <i>n</i>, these are all of its "
        "roots and all are simple. Denote them by "
        "<i>x</i><sub>0</sub>,...,<i>x</i><sub>n-1</sub>. They are distinct "
        "and lie in (-1,1), hence form an admissible comparison configuration."
    )

    H("3. Exact Chebyshev moments of the roots")
    P(
        "For <i>m</i> >= 0 put "
        "<i>S</i><sub>m</sub> = sum<sub>i=0</sub><super>n-1</super> "
        "<i>T</i><sub>m</sub>(<i>x</i><sub>i</sub>). The needed identities are"
    )
    E(
        "S<sub>m</sub> = 0 for odd m &lt;= 2n-2; &nbsp; S<sub>0</sub> = n;<br/>"
        "S<sub>2r</sub> = b<super>r</super> (1 &lt;= r &lt;= n-2);<br/>"
        "S<sub>2n-2</sub> = b<super>n-1</super> + (n-1)b. &nbsp;&nbsp; (1)"
    )
    P(
        "Because the leading coefficient of <i>Q</i><sub>n</sub> is "
        "2<super>n-1</super>, substituting "
        "<i>y</i> = (<i>t</i> + <i>t</i><super>-1</super>)/2 and using "
        "<i>T</i><sub>m</sub>(<i>y</i>) = "
        "(<i>t</i><super>m</super> + <i>t</i><super>-m</super>)/2 yields the "
        "polynomial identity"
    )
    E(
        "product<sub>i=0</sub><super>n-1</super> "
        "(t<super>2</super> - 2x<sub>i</sub>t + 1)<br/>"
        "= t<super>2n</super> - b t<super>2n-2</super> "
        "- b t<super>2</super> + 1. &nbsp;&nbsp; (2)"
    )
    P(
        "The sum of the <i>m</i>-th powers of the two complex roots of each "
        "quadratic factor is 2<i>T</i><sub>m</sub>(<i>x</i><sub>i</sub>). "
        "Thus the <i>m</i>-th power sum <i>p</i><sub>m</sub> of (2) equals "
        "2<i>S</i><sub>m</sub>. For <i>n</i> >= 3, Newton's identities for "
        "the sparse polynomial give"
    )
    E(
        "p<sub>1</sub> = 0, &nbsp; p<sub>2</sub> = 2b, &nbsp; "
        "p<sub>m</sub> = b p<sub>m-2</sub> (3 &lt;= m &lt;= 2n-3),<br/>"
        "p<sub>2n-2</sub> = b p<sub>2n-4</sub> + (2n-2)b."
    )
    P(
        "This proves (1). For <i>n</i> = 2 the two middle coefficients in "
        "(2) coincide; directly, "
        "<i>Q</i><sub>2</sub>(x) = 2x<super>2</super> - 1 - b, so each root "
        "has <i>T</i><sub>2</sub>(x) = b and (1) again follows."
    )

    H("4. The interpolation trace identity")
    P(
        "Put <i>N</i> = <i>n</i> - 1 and define the square evaluation matrix "
        "<i>A</i><sub>ij</sub> = <i>T</i><sub>j</sub>(<i>x</i><sub>i</sub>) "
        "for 0 &lt;= i,j &lt;= N. Let"
    )
    E(
        "H<sub>jk</sub> = integral<sub>-1</sub><super>1</super> "
        "T<sub>j</sub>(t)T<sub>k</sub>(t) dt, &nbsp; "
        "R = A<super>T</super>A."
    )
    P(
        "The determinant of <i>A</i> is a nonzero diagonal multiple of the "
        "Vandermonde determinant. Its inverse columns are therefore exactly "
        "the Chebyshev coefficient vectors of the Lagrange cardinal "
        "polynomials. Expanding their squares and summing gives"
    )
    E("I<sub>n</sub>(x<sub>0</sub>,...,x<sub>N</sub>) = tr(H R<super>-1</super>). &nbsp;&nbsp; (3)")
    P(
        "Using 2<i>T</i><sub>j</sub><i>T</i><sub>k</sub> = "
        "<i>T</i><sub>j+k</sub> + <i>T</i><sub>|j-k|</sub> and (1), one gets"
    )
    E("R = (N/2)D + K, &nbsp; D = diag(2,1,...,1,7/6), &nbsp;&nbsp; (4)")
    E(
        "K<sub>jk</sub> = [b<super>(j+k)/2</super> "
        "+ b<super>|j-k|/2</super>]/2 if j and k have the same parity,<br/>"
        "K<sub>jk</sub> = 0 otherwise. &nbsp;&nbsp; (5)"
    )
    P(
        "The unweighted Chebyshev integral is 2/(1-m<super>2</super>) for "
        "even <i>m</i> and 0 for odd <i>m</i>. With "
        "<i>d</i><sub>r</sub> = 1/(1-4r<super>2</super>), this gives"
    )
    E(
        "H<sub>jk</sub> = d<sub>(j+k)/2</sub> + "
        "d<sub>|j-k|/2</sub> for equal parity, and 0 otherwise. &nbsp;&nbsp; (6)"
    )
    P("In particular, every entry of <i>H</i> has absolute value at most 2.")

    H("5. A uniform inverse estimate")
    P(
        "Let <i>D</i><super>-1</super> = diag(1/2,1,...,1,6/7), "
        "<i>Y</i> = (2/N)<i>D</i><super>-1</super><i>K</i>, and "
        "<i>Z</i> = (1+<i>Y</i>)<super>-1</super>. Use the maximum absolute "
        "row-sum norm. This inverse exists: <i>A</i>, hence "
        "<i>R</i> = <i>A</i><super>T</super><i>A</i>, is invertible, and "
        "(4) factors <i>R</i> as "
        "(<i>N</i>/2)<i>D</i>(1+<i>Y</i>) with the first two factors "
        "invertible. For each row, the distance exponents in (5) contribute "
        "at most 1 + 2 sum<sub>r>=1</sub>b<super>r</super> = 7/5, and the sum "
        "exponents contribute at most sum<sub>r>=0</sub>b<super>r</super> = 6/5."
    )
    E(
        "||K||<sub>row</sub> &lt;= 13/10, &nbsp; "
        "||Y||<sub>row</sub> &lt;= 13/(5N). &nbsp;&nbsp; (7)"
    )
    P(
        "For <i>N</i> >= 6, the second bound is below 1. The identity "
        "<i>Z</i> = 1 - <i>Y</i><i>Z</i> and a maximum-row argument give "
        "||<i>Z</i>||<sub>row</sub> &lt;= 2. Expanding the inverse once more,"
    )
    E(
        "R<super>-1</super> = (2/N)D<super>-1</super> "
        "- (4/N<super>2</super>)D<super>-1</super>KD<super>-1</super> + E, &nbsp;&nbsp; (8)<br/>"
        "||E||<sub>row</sub> &lt;= 676/(25N<super>3</super>). &nbsp;&nbsp; (9)"
    )
    P(
        "Since <i>H</i> has <i>N</i>+1 rows and |<i>H</i><sub>ij</sub>| &lt;= 2, "
        "equation (9) implies"
    )
    E("|tr(HE)| &lt;= 64/N<super>2</super> for N >= 6. &nbsp;&nbsp; (10)")

    H("6. The first-order traces")
    P(
        "Set script A<sub>N</sub> = tr(<i>H D</i><super>-1</super>) and "
        "script B<sub>N</sub> = "
        "tr(<i>H D</i><super>-1</super><i>K D</i><super>-1</super>). "
        "The telescoping identity "
        "sum<sub>r=1</sub><super>m</super><i>d</i><sub>r</sub> = "
        "-m/(2m+1), together with the endpoint weights, gives"
    )
    E("script A<sub>N</sub> &lt;= N + 5/14 + 1/N. &nbsp;&nbsp; (11)")
    P(
        "For the second trace put <i>u</i><sub>r</sub> = "
        "-<i>d</i><sub>r</sub> = 1/(4r<super>2</super>-1). The nonnegative "
        "diagonal terms, restricted to the interior, contribute at least"
    )
    E("sum<sub>i=1</sub><super>N-1</super> "
      "(1+d<sub>i</sub>)(1+b<super>i</super>)/2 >= N/2 - 3/4. &nbsp;&nbsp; (12)")
    P(
        "For an off-diagonal equal-parity pair write "
        "<i>r</i> = |<i>i</i>-<i>j</i>|/2 >= 1 and "
        "<i>s</i> = (<i>i</i>+<i>j</i>)/2. Its possible negative magnitude is "
        "at most (<i>u</i><sub>s</sub>+<i>u</i><sub>r</sub>)"
        "(<i>b</i><super>s</super>+<i>b</i><super>r</super>)/2. "
        "The bounds"
    )
    E(
        "sum<sub>r>=1</sub> u<sub>r</sub>b<super>r</super> &lt;= 13/225, &nbsp; "
        "sum<sub>j off diag</sub>b<super>|i-j|/2</super> &lt;= 2/5"
    )
    P(
        "show that every row with <i>i</i> >= 6 loses at most "
        "1/15 + (1/3) sum<sub>j off diag</sub>"
        "<i>b</i><super>(i+j)/2</super>. The first six rows lose at most "
        "6(13/15) = 26/5, using |<i>H</i><sub>ij</sub>| &lt;= 2/3 and (7). "
        "Finally the total Hankel geometric mass is at most "
        "(2 sum<sub>r>=0</sub><i>b</i><super>r</super>)<super>2</super> = "
        "144/25. Hence the off-diagonal contribution is at least"
    )
    E("-(N+1)/15 - 26/5 - 48/25.")
    P("Combining this with (12) yields the deliberately loose but sufficient bound")
    E("script B<sub>N</sub> >= 13N/30 - 13. &nbsp;&nbsp; (13)")

    H("7. The contradiction")
    P("Substituting (10), (11), and (13) into the exact expansion (8) gives")
    E(
        "I<sub>N+1</sub>(x<sub>0</sub>,...,x<sub>N</sub>)<br/>"
        "&lt;= (2/N)(N+5/14+1/N) "
        "- (4/N<super>2</super>)(13N/30-13) + 64/N<super>2</super><br/>"
        "= 2 - 107/(105N) + 118/N<super>2</super>. &nbsp;&nbsp; (14)"
    )
    P(
        "Because <i>M</i><sub>N+1</sub> is an infimum over all admissible "
        "configurations, it is no larger than this explicit value. If "
        "<i>N</i> >= 24780, then <i>N</i>+1 &lt;= 2<i>N</i> and "
        "236/<i>N</i> &lt;= 1/105. Therefore (14) implies"
    )
    E(
        "(N+1)(2 - M<sub>N+1</sub>)<br/>"
        ">= (N+1)(2 - I<sub>N+1</sub>) >= 106/105 &gt; 1."
    )
    P(
        "The scaled defect is eventually bounded below by a number strictly "
        "greater than 1. It therefore cannot converge to 1. This is a "
        "complete disproof of Erdős Problem 1131 as stated."
    )

    H("8. Lean 4 formalization")
    P(
        "The accompanying Lean development starts from the exact infimum and "
        "Lagrange-basis definitions in the prompt. It proves admissible "
        "configurations exist, denominators are nonzero, the integrands are "
        "continuous and interval-integrable, the value set is nonempty and "
        "bounded below, the functional is permutation-invariant, and "
        "<i>M</i><sub>1</sub> = 2. The final declarations are:"
    )
    story.append(
        Paragraph(
            "Erdos1131.eventually_scaledDefect_ge :<br/>"
            "&nbsp;&nbsp;forall eventually N atTop, 106 / 105 &lt;= scaledDefect N<br/><br/>"
            "Erdos1131.not_erdos_1131 :<br/>"
            "&nbsp;&nbsp;not Tendsto scaledDefect atTop (nhds 1)",
            s["code"],
        )
    )

    rows = [
        [
            Paragraph("Mathematical step", s["table_head"]),
            Paragraph("Lean source", s["table_head"]),
        ],
        [
            Paragraph("Definitions, normalization, and infimum foundation", s["table_body"]),
            Paragraph("Erdos1131/Definitions.lean", s["table_body"]),
        ],
        [
            Paragraph("Root isolation, admissibility, and exact Newton sums", s["table_body"]),
            Paragraph(
                "Erdos1131/ChebyshevFamily.lean<br/>"
                "Erdos1131/ChebyshevRootSums.lean",
                s["table_body"],
            ),
        ],
        [
            Paragraph("Chebyshev integrals, interpolation trace, and discrete Gram identity", s["table_body"]),
            Paragraph(
                "Erdos1131/ChebyshevMoment.lean<br/>"
                "Erdos1131/InterpolationTrace.lean<br/>"
                "Erdos1131/ChebyshevGram.lean",
                s["table_body"],
            ),
        ],
        [
            Paragraph("Row bounds, first-order trace, and exact resolvent", s["table_body"]),
            Paragraph(
                "Erdos1131/ChebyshevBound.lean<br/>"
                "Erdos1131/ChebyshevFirstOrder.lean<br/>"
                "Erdos1131/ChebyshevResolvent.lean",
                s["table_body"],
            ),
        ],
        [
            Paragraph("Finite comparison, eventual gap, and final nonconvergence", s["table_body"]),
            Paragraph(
                "Erdos1131/FiniteComparison.lean<br/>"
                "Erdos1131/AsymptoticConclusion.lean<br/>"
                "Erdos1131/Main.lean",
                s["table_body"],
            ),
        ],
    ]
    proof_map = Table(rows, colWidths=[2.55 * inch, 4.05 * inch], repeatRows=1)
    proof_map.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
                ("GRID", (0, 0), (-1, -1), 0.35, RULE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F7F9FB")]),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    story.append(proof_map)
    story.append(Spacer(1, 0.13 * inch))
    story.append(Paragraph(
        "<b>Reproducibility.</b> Lean 4.28.0 "
        "(commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b) and mathlib v4.28.0 "
        "(commit 8f9d9cff6bd728b17a24e163c9402775d9e6a365). The verified command is "
        "<font name='ProofMono'>lake --wfail build</font>. The source contains "
        "no <font name='ProofMono'>sorry</font>, "
        "<font name='ProofMono'>admit</font>, added axiom, or unsafe escape hatch.",
        s["small"],
    ))

    doc.build(story, onFirstPage=make_page, onLaterPages=make_page)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("output/pdf/erdos_1131_solution.pdf"),
    )
    args = parser.parse_args()
    render(args.output.resolve())


if __name__ == "__main__":
    main()
