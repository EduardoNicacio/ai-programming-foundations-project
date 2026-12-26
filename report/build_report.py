"""Build report/module_summary.docx from the APA 7 Word template.

The script opens the untouched template, fills the title page, replaces the
template placeholders with the report sections, keeps the template's page
breaks, and copies the paragraph and run properties of the template's own
title, heading, body, and hanging-indent reference paragraphs. Fonts, sizes,
spacing, margins, and headers are never set here.
"""

from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Inches
from docx.text.paragraph import Paragraph

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = REPO_ROOT / "report" / "template" / "apa-7-template-word-doc.docx"
OUTPUT_PATH = REPO_ROOT / "report" / "module_summary.docx"

TITLE = "A Reproducible Data Workflow for New York City Short-Term Rental Listings"
AUTHOR = "Eduardo Claudio Nicacio"
INSTITUTION = "Udacity Institute of Artificial Intelligence and Technology"
COURSE = "Master of Science in Artificial Intelligence"
INSTRUCTOR = "n/a"
DUE_DATE = "December 31, 2026"

# Paragraph positions in the untouched template (0-based).
TITLE_INDEX = 0
AUTHOR_INDEX = 2
INSTITUTION_INDEX = 3
COURSE_INDEX = 4
INSTRUCTOR_INDEX = 5
DUE_DATE_INDEX = 6
REPEATED_TITLE_INDEX = 8
BODY_SAMPLE_INDEX = 9
HEADING_SAMPLE_INDEX = 10
REFERENCE_HEADING_INDEX = 26
REFERENCE_SAMPLE_INDEX = 27
CLOSING_LINE_INDEX = 28
FIRST_BODY_PLACEHOLDER = 9
LAST_BODY_PLACEHOLDER = 24

REFERENCES = [
    [
        ("Danchev, V. (2022). Reproducible data science with Python: An open learning resource. ", None, None),
        ("Journal of Open Source Education, 5", None, True),
        ("(56), Article 156. https://doi.org/10.21105/jose.00156", None, None),
    ],
    [
        ("Dgomonov. (2019). ", None, None),
        ("New York City Airbnb open data", None, True),
        (" [Data set]. Kaggle. https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data", None, None),
    ],
    [
        (
            "Rule, A., Birmingham, A., Zuniga, C., Altintas, I., Huang, S.-C., Knight, R., Moshiri, N., "
            "Nguyen, M. H., Rosenthal, S. B., Pérez, F., & Rose, P. W. (2019). Ten simple rules for writing "
            "and sharing computational analyses in Jupyter notebooks. ",
            None,
            None,
        ),
        ("PLOS Computational Biology, 15", None, True),
        ("(7), Article e1007007. https://doi.org/10.1371/journal.pcbi.1007007", None, None),
    ],
    [
        ("Waskom, M. L. (2021). seaborn: Statistical data visualization. ", None, None),
        ("Journal of Open Source Software, 6", None, True),
        ("(60), Article 3021. https://doi.org/10.21105/joss.03021", None, None),
    ],
]

# Body blocks in report order: ("heading", text), ("body", text) or
# ("figure", (number, italic title, image path relative to the repo root)).
BODY_BLOCKS = [
    ("heading", "Overview"),
    (
        "body",
        "This report documents a reproducible data workflow that I built for New York City short-term rental "
        "listings. The project uses the New York City Airbnb Open Data dataset (Dgomonov, 2019), available at "
        "https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data. The workflow loads the raw "
        "file, cleans it with documented functions, explores how nightly price varies across boroughs and room "
        "types, and saves three figures that support the findings summarized here. The project trains no "
        "machine learning models; its purpose is to establish a reusable foundation for later work.",
    ),
    ("heading", "Dataset Description"),
    (
        "body",
        "The dataset (Dgomonov, 2019) is a 2019 snapshot of Airbnb listings in New York City. The raw file "
        "contains 48,895 rows and 16 columns, and after cleaning 46,427 rows remain with 15 columns. Each row "
        "describes one listing, including its location (borough, neighbourhood, latitude, and longitude), the "
        "type of space (room_type), the listed nightly price in dollars (price), minimum stay rules "
        "(minimum_nights), review activity (number_of_reviews, last_review, and reviews_per_month), and "
        "calendar availability (availability_365). My analysis focused on nightly price as the outcome and on "
        "the five boroughs and three room types as the main grouping variables. Review fields and "
        "availability_365 were used mainly to check data quality and to describe how actively the listings "
        "are used.",
    ),
    ("heading", "Workflow Description"),
    (
        "body",
        "The workflow lives in one Jupyter notebook, data_workflow.ipynb, which reads every threshold from a "
        "single config.yaml file. Danchev (2022) describes reproducible data science workflows that integrate "
        "data, code, documentation, and visualizations in one notebook, and I followed that model so a reader "
        "can follow each step from loading to interpretation.",
    ),
    (
        "body",
        "At the ingestion stage the notebook loads AB_NYC_2019.csv with pandas and prints the first rows, the "
        "shape (48,895 rows by 16 columns), the column types, and the missing values in each column. This "
        "first inspection showed missing values in four columns (name, host_name, last_review, and "
        "reviews_per_month) and showed that last_review was stored as text even though it holds dates.",
    ),
    (
        "body",
        "Cleaning is organized as five small functions that each take a DataFrame, return a copy, log the row "
        "count before and after, and are followed by a note explaining why the step is needed. In order, the "
        "notebook removes listings priced outside the inclusive 10 to 350 dollar window, removes the single "
        "listing outside the New York City bounding box, converts last_review to a datetime column, fills "
        "reviews_per_month with 0 only where number_of_reviews is 0, and drops host_name. The cleaned data "
        "are written to clean_listings.csv and checked by a separate test file.",
    ),
    (
        "body",
        "The exploratory stage uses four functions: one summarizes numeric columns, one groups nightly price "
        "by borough and room type, one measures the share of raw listings that the price filter removes in "
        "each borough, and one reports the correlation of each numeric variable with price. The removal-rate "
        "function deliberately uses the raw data so that the bias discussion rests on how much of each "
        "borough the price window removes.",
    ),
    (
        "body",
        "The notebook then produces three figures and saves them to the figures folder: a histogram of the "
        "cleaned nightly price with the median marked (Figure 1), a boxplot of price by borough (Figure 2), "
        "and a bar chart of median price by borough and room type (Figure 3).",
    ),
    (
        "body",
        "The last stage is the written summary, which I wrote only after reading the executed outputs. Running "
        "python main.py executes the whole notebook from a fresh kernel and then runs the data checks; this "
        "design responds to Danchev's (2022) point that a notebook alone does not guarantee reproducibility, "
        "and Rule et al. (2019) also advise regularly restarting the kernel and re-running the notebook "
        "from top to bottom.",
    ),
    ("heading", "Key Decisions and Assumptions"),
    (
        "body",
        "The price window was the most consequential cleaning decision. Nightly prices in the raw file range "
        "from 0 to 10,000 dollars: 11 listings cost less than 10 dollars and 2,456 cost more than 350 dollars. "
        "The 11 very low prices look like data-entry errors or placeholder prices, and the very high prices "
        "are luxury or whole-property outliers that would pull every average upward. I kept the inclusive "
        "window of 10 to 350 dollars, carried over from my earlier pipeline exercise, which leaves 46,428 "
        "listings and lowers the median price from 106 to 100 dollars.",
    ),
    (
        "body",
        "The geographic filter addressed a single bad coordinate. One listing sat outside the New York City "
        "bounding box (longitude -74.25 to -73.50, latitude 40.5 to 41.2), where it would have broken the "
        "boundary test and any map-based view, so the notebook removes that row and keeps 46,427 listings. "
        "Because a single row cannot change any group pattern, I report this removal instead of hiding it.",
    ),
    (
        "body",
        "Converting last_review from text to datetime fixed a type problem rather than a value problem. "
        "Without the conversion, no date comparison or date arithmetic is possible, so parsing the column "
        "makes the review history usable while leaving the empty raw dates empty.",
    ),
    (
        "body",
        "The missing review values follow a pattern: last_review and reviews_per_month are missing exactly "
        "where number_of_reviews is 0, and after cleaning 9,181 listings have no reviews and no review date. "
        "For those listings a missing monthly review rate is structurally zero, so filling it with 0 is a "
        "factual correction rather than a guess. I left last_review empty for the same listings because "
        "inventing a review date would create false information.",
    ),
    (
        "body",
        "Finally, the notebook drops host_name because first names are personal identifiers that a price "
        "analysis does not need, which reduces re-identification risk at no analytical cost. I kept the "
        "listing title column name in the data for schema checks but excluded it from every displayed output "
        "after cleaning.",
    ),
    (
        "body",
        "In the exploratory analysis I focused on price, because it is the variable my earlier pipeline "
        "project aimed to predict and the main outcome of interest in this report. Comparing price across "
        "boroughs, room types, and their combinations answers the practical question of where, and for what "
        "kind of space, listings cost more, while the correlation check tests whether the numeric fields "
        "alone carry a linear signal about price.",
    ),
    (
        "body",
        "Each plot was designed for one question. Figure 1 shows the shape of the cleaned price distribution "
        "and where its median falls, so a reader can see the skew that the mean hides. Figure 2 compares the "
        "full price distribution of the five boroughs, not only their averages, so differences in spread and "
        "in the upper tail are visible. Figure 3 separates the borough comparison by room type, because an "
        "entire apartment and a shared room are not comparable prices and the borough ranking could otherwise "
        "be driven by the mix of room types. I used seaborn for all three plots because it builds statistical "
        "graphics such as boxplots and grouped bar charts on top of Matplotlib (Waskom, 2021).",
    ),
    ("heading", "Results and Interpretation"),
    (
        "body",
        "The cleaned dataset contains 46,427 listings. The median nightly price is 100 dollars, the mean is "
        "122.54 dollars, and the middle half of the listings lies between 65 and 160 dollars.",
    ),
    ("figure", ("Figure 1", "Distribution of Nightly Price After Cleaning", "figures/figure_1.png")),
    (
        "body",
        "Figure 1 shows a right-skewed distribution of nightly price after cleaning. Most listings cluster "
        "between roughly 50 and 160 dollars, with the median line at 100 dollars sitting to the left of the "
        "mean of 122.54 dollars. The right tail continues to the 350 dollar cap, and a few round prices, such "
        "as 150, 200, 250, and 300 dollars, appear as visible spikes. The plot was designed to show the "
        "overall shape of price and to make the skew and the effect of the price window visible at a glance.",
    ),
    ("figure", ("Figure 2", "Nightly Price by Borough", "figures/figure_2.png")),
    (
        "body",
        "Figure 2 shows that the boroughs differ in both level and spread. Manhattan has the highest median "
        "price (138 dollars) and the widest box, followed by Brooklyn (median 90 dollars), while Queens (74 "
        "dollars), Staten Island (75 dollars), and the Bronx (65 dollars) are lower. The boxes for Staten "
        "Island and the Bronx are much narrower, and their listing counts are small (364 and 1,072 listings), "
        "so small differences among the three lower-priced boroughs should not be over-interpreted. "
        "Manhattan's upper whisker reaches the 350 dollar cap, which means the top of its distribution is "
        "shaped by the price window I chose.",
    ),
    ("figure", ("Figure 3", "Median Nightly Price by Borough and Room Type", "figures/figure_3.png")),
    (
        "body",
        "Figure 3 separates the borough comparison by room type and shows that room type orders prices more "
        "consistently than geography does. In every borough an entire home or apartment has the highest "
        "median price, a private room comes second, and a shared room is cheapest: 150, 70, and 45 dollars "
        "overall. Within each room type, Manhattan has the highest median (179 dollars for an entire home or "
        "apartment, 89 for a private room, and 68 for a shared room). The ordering of the other boroughs is "
        "broadly stable for entire homes or apartments and for private rooms, while shared-room medians rest "
        "on smaller counts and vary more. The plot was designed to show whether the borough ranking in Figure "
        "2 could be an artifact of different room-type mixes, and the answer is that both factors matter but "
        "room type separates prices more sharply.",
    ),
    (
        "body",
        "Taken together, the outputs support three main insights: price is right-skewed and capped by the "
        "cleaning window; room type and borough jointly separate prices, with Manhattan entire homes or "
        "apartments at the top of the cleaned market; and the numeric fields other than longitude carry "
        "almost no linear signal about price, since the strongest correlation is -0.304 for longitude and "
        "the next is 0.166 for calculated_host_listings_count. These insights rest on explicit assumptions: "
        "the 10 to 350 dollar window, a structural zero for reviews_per_month when number_of_reviews is 0, a "
        "datetime conversion that leaves missing review dates empty, and the removal of one listing outside "
        "the bounding box. The main limitations are that the file is a single 2019 snapshot, that price is "
        "the listed rather than the booked price, that availability_365 equal to 0 is ambiguous (36.6% of the "
        "cleaned listings, or 17,005 of 46,427, show 0 available days), and that some values such as a "
        "reviews_per_month maximum of 58.50 and a minimum_nights maximum of 1,250 look unusual but were kept "
        "because they are not clearly invalid.",
    ),
    ("heading", "Responsible Practice (Bias and Data Quality)"),
    (
        "body",
        "The cleaning step most likely to bias results is the price cap. It removes 8.34% of Manhattan "
        "listings, compared with 2.76% in Brooklyn, 2.14% on Staten Island, 1.74% in the Bronx, and 1.41% in "
        "Queens, so the cleaned data under-represent the luxury end of the market and do so far more in "
        "Manhattan than elsewhere. A reader who compared borough medians without knowing this could "
        "underestimate how expensive Manhattan's upper segment is. I addressed the risk by reporting the "
        "removal rates next to the cleaned results and by keeping the cap in one configuration file so it "
        "can be changed and re-run; as a next step I would analyze the listings above 350 dollars separately "
        "instead of discarding them from the study.",
    ),
    (
        "body",
        "A second risk comes from what the data measure. The file is a single 2019 snapshot, so it cannot "
        "show how prices changed after 2019, and price is the listed nightly rate, not what guests actually "
        "paid; booked prices may differ through discounts, fees, or minimum-stay rules. I therefore describe "
        "every result as a pattern in listed prices in 2019 and avoid claims about revenue or demand.",
    ),
    (
        "body",
        "availability_365 equal to 0 is ambiguous, because it can mean a calendar the host never filled or a "
        "listing that is not actually offered, and 36.6% of the cleaned listings (17,005 of 46,427) show 0 "
        "available days. I left these values unchanged rather than guessing, and I would next compare them "
        "with review activity to see whether these listings behave like active or dormant ones.",
    ),
    (
        "body",
        "On personal data, I dropped host_name, which contains first names, and kept listing titles (name) "
        "out of every displayed output after cleaning, while the numeric host identifier host_id remains for "
        "join purposes. If this workflow went further, I would also check whether the combination of "
        "coordinates and identifiers could single out individual hosts, and I would document the removal "
        "rates and missing-value decisions in a data dictionary that travels with the data.",
    ),
    ("heading", "Reproducibility"),
    (
        "body",
        "A reader can rerun this project from a fresh clone in three steps: create and activate a virtual "
        "environment, install the pinned dependencies with pip install -r requirements.txt, and run python "
        "main.py, which executes data_workflow.ipynb in a fresh kernel and then runs pytest on "
        "tests/test_data.py. The requirements file was generated with pip freeze so it lists the package "
        "versions used, which Danchev (2022) identifies as a way to reproduce the environment, and Rule et "
        "al. (2019) recommend recording dependencies alongside notebook code.",
    ),
    (
        "body",
        "Every threshold lives in config.yaml, including the price window, the bounding box, the row-count "
        "bounds, the KL divergence threshold, and the figure paths, so the notebook and the tests read the "
        "same values. Because a notebook alone does not guarantee reproducibility (Danchev, 2022), the checks "
        "in tests/test_data.py verify the cleaned file's columns, borough names, boundaries, price range, row "
        "count, consistency between review fields, and the similarity of the borough distribution to the raw "
        "file using a KL divergence threshold of 0.2. The notebook code is modular because Rule et al. (2019) "
        "recommend wrapping reused code in functions.",
    ),
    (
        "body",
        "Version control followed the same staged approach. All work happened on the develop branch as a "
        "series of commits, one per logical step such as scaffolding, dataset, loading, cleaning, exploratory "
        "analysis, figures, tests, README and requirements, and report; develop was then merged into main "
        "with a no-ff merge and the release was tagged 1.0.0. Rule et al. (2019) describe version control as "
        "a critical adjunct to notebook use because interactive editing makes it easy to lose important "
        "steps.",
    ),
    (
        "body",
        "The design adapts a machine learning pipeline project that I completed earlier for Udacity's "
        "Machine Learning DevOps Engineer Nanodegree "
        "(https://github.com/EduardoNicacio/Udacity_ML-DevOps-Engineer_P2_ML_Pipeline_Rentals_NYC). From "
        "that project I kept the New York City short-term rental data, the 10 to 350 dollar price window, the "
        "bounding box, the conversion of last_review to datetime, the row-count logging, and the data checks, "
        "while leaving out its model training and pipeline tools because this project trains no models. AI "
        "tools assisted with planning the project structure and drafting this report; I reviewed every "
        "output and remain responsible for the final content.",
    ),
    ("heading", "Future Integration Reflections"),
    (
        "body",
        "If this workflow were used to train a machine learning model, I would split the listings into "
        "training and test sets before fitting any imputation or scaling, and fit those transformations on "
        "the training data only, because the fill of reviews_per_month and any encoding learned on the full "
        "dataset would leak test information into training. I would also treat the cleaned data as a "
        "model-ready baseline rather than a finished feature set, since the correlations with price are weak "
        "and features such as neighbourhood and room type would need encoding. Before training a neural "
        "network I would encode the categorical variables for borough, neighbourhood, and room type, scale "
        "the numeric inputs such as longitude, latitude, minimum_nights, and availability_365, and inspect "
        "and transform the strongly right-skewed price target, because unscaled inputs and a skewed target "
        "slow or distort gradient-based training. Agentic automation could help in this workflow by running "
        "the notebook and tests after each data refresh, summarizing the row counts and removal rates, and "
        "flagging shifts such as a change in the KL divergence of the borough distribution. It would be "
        "risky, however, if an agent edited the cleaning thresholds in config.yaml, dropped records, or chose "
        "which outliers to keep without review, because those decisions change the results and the bias "
        "profile and must stay explicit and attributable to a person.",
    ),
    ("heading", "Sources and Citations"),
    (
        "body",
        "Dgomonov (2019) is the source of the New York City Airbnb Open Data dataset used throughout this "
        "report.",
    ),
    (
        "body",
        "Danchev (2022) supports the decision to integrate data, code, documentation, and visualizations in "
        "one notebook, to pin package versions in requirements.txt, and the argument that a notebook alone "
        "does not guarantee reproducibility, which justifies the main.py entry point and the data checks.",
    ),
    (
        "body",
        "Rule et al. (2019) support modularizing code into functions, recording dependencies, using version "
        "control, and regularly restarting the kernel and re-running the notebook.",
    ),
    (
        "body",
        "Waskom (2021) supports the choice of seaborn for the statistical visualizations in Figures 1 to 3.",
    ),
]


def remove_paragraph(paragraph):
    """Remove a paragraph's XML element from the document body."""
    element = paragraph._p
    element.getparent().remove(element)


def fill_single_run(paragraph, text):
    """Put ``text`` into the first run of a template paragraph and empty any extra runs."""
    if not paragraph.runs:
        paragraph.add_run(text)
        return
    paragraph.runs[0].text = text
    for extra_run in paragraph.runs[1:]:
        extra_run.text = ""


def strip_runs(paragraph_element):
    """Remove every run and other content from a copied paragraph, keeping its paragraph properties."""
    for child in list(paragraph_element):
        if child.tag != qn("w:pPr"):
            paragraph_element.remove(child)


def template_run_properties(template_element):
    """Return a copy of the first run's properties in a template paragraph, or None when it has none."""
    for run_element in template_element.findall(qn("w:r")):
        run_properties = run_element.find(qn("w:rPr"))
        if run_properties is not None:
            return deepcopy(run_properties)
    return None


def add_cloned_paragraph(anchor, template_element, segments, parent):
    """Insert a copy of a template paragraph after ``anchor`` and fill it with text segments.

    Each segment is a tuple ``(text, bold, italic)`` where ``bold`` and
    ``italic`` are ``True``, ``False``, or ``None`` to keep the template value.
    Paragraph and run properties are copied from the template paragraph.
    Returns the inserted paragraph element so it can serve as the next anchor.
    """
    new_element = deepcopy(template_element)
    strip_runs(new_element)
    run_properties = template_run_properties(template_element)
    paragraph = Paragraph(new_element, parent)
    for text, bold, italic in segments:
        run = paragraph.add_run(text)
        if run_properties is not None:
            run._r.insert(0, deepcopy(run_properties))
        if bold is not None:
            run.bold = bold
        if italic is not None:
            run.italic = italic
    anchor.addnext(new_element)
    return new_element


def add_figure_caption(anchor, number, title, heading_template, parent):
    """Insert a centered caption with a bold figure number and an italic title after ``anchor``."""
    new_element = deepcopy(heading_template)
    strip_runs(new_element)
    paragraph = Paragraph(new_element, parent)
    number_run = paragraph.add_run(number)
    number_run.bold = True
    number_run.add_break()
    title_run = paragraph.add_run(title)
    title_run.italic = True
    paragraph.paragraph_format.keep_with_next = True
    anchor.addnext(new_element)
    return new_element


def add_centered_picture(document, anchor, image_path, centered_template):
    """Insert a centered picture paragraph after ``anchor`` using the template's centered layout."""
    picture_paragraph = document.add_paragraph()
    picture_paragraph.add_run().add_picture(str(image_path), width=Inches(6.0))
    template_paragraph_properties = centered_template.find(qn("w:pPr"))
    if template_paragraph_properties is not None:
        picture_paragraph._p.insert(0, deepcopy(template_paragraph_properties))
    picture_paragraph.paragraph_format.keep_together = True
    anchor.addnext(picture_paragraph._p)
    return picture_paragraph._p


def build_report():
    """Fill the APA template and save the completed report to report/module_summary.docx."""
    document = Document(str(TEMPLATE_PATH))
    paragraphs = list(document.paragraphs)

    # Title page and repeated body title.
    fill_single_run(paragraphs[TITLE_INDEX], TITLE)
    fill_single_run(paragraphs[AUTHOR_INDEX], AUTHOR)
    fill_single_run(paragraphs[INSTITUTION_INDEX], INSTITUTION)
    fill_single_run(paragraphs[COURSE_INDEX], COURSE)
    fill_single_run(paragraphs[INSTRUCTOR_INDEX], INSTRUCTOR)
    fill_single_run(paragraphs[DUE_DATE_INDEX], DUE_DATE)
    fill_single_run(paragraphs[REPEATED_TITLE_INDEX], TITLE)

    # Copy the template paragraph properties before deleting any placeholder.
    body_template = deepcopy(paragraphs[BODY_SAMPLE_INDEX]._p)
    heading_template = deepcopy(paragraphs[HEADING_SAMPLE_INDEX]._p)
    centered_template = deepcopy(paragraphs[REPEATED_TITLE_INDEX]._p)
    reference_template = deepcopy(paragraphs[REFERENCE_SAMPLE_INDEX]._p)

    # Remove the body placeholders and empty spacer paragraphs; the page break
    # paragraph before References stays in place.
    for index in range(FIRST_BODY_PLACEHOLDER, LAST_BODY_PLACEHOLDER + 1):
        remove_paragraph(paragraphs[index])

    # Insert the report body after the repeated title on the first body page.
    anchor = paragraphs[REPEATED_TITLE_INDEX]._p
    for block_type, payload in BODY_BLOCKS:
        if block_type == "heading":
            anchor = add_cloned_paragraph(anchor, heading_template, [(payload, None, None)], document)
        elif block_type == "body":
            anchor = add_cloned_paragraph(anchor, body_template, [(payload, None, None)], document)
        elif block_type == "figure":
            number, figure_title, image_path = payload
            anchor = add_figure_caption(anchor, number, figure_title, heading_template, document)
            anchor = add_centered_picture(document, anchor, REPO_ROOT / image_path, centered_template)
        else:
            raise ValueError(f"Unknown block type: {block_type}")

    # Insert the References entries after the template's "References" heading.
    reference_anchor = paragraphs[REFERENCE_HEADING_INDEX]._p
    for segments in REFERENCES:
        reference_anchor = add_cloned_paragraph(reference_anchor, reference_template, segments, document)

    # Remove the reference placeholder and the closing template line.
    remove_paragraph(paragraphs[REFERENCE_SAMPLE_INDEX])
    remove_paragraph(paragraphs[CLOSING_LINE_INDEX])

    document.core_properties.title = TITLE
    document.core_properties.author = AUTHOR
    document.save(str(OUTPUT_PATH))
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    build_report()
