Python Data Analysis Projects | Hints Guide 

# **PYTHON DATA ANALYSIS PROJECTS** 

## **Hints Guide** 

### **Purpose of This Guide** 

This guide helps you organize the project, divide responsibilities between files, follow a clear development process, and avoid common mistakes. It provides direction and small examples without providing a complete project solution. 

## **How to Use the Guide** 

- Choose one project from the Student Brief before following the project-specific sections. 

- Create the recommended folder structure before writing analysis code. 

- Follow the steps in order. Do not begin with charts before collecting, inspecting, and cleaning the data. 

- Use the examples as patterns for organization, not as complete answers. 

- Keep your own decisions visible in Markdown cells and in the README. 

## **Project Development Flow** 

|**1. Plan**|**2. Set Up**|**3. Acquire**|**4. Inspect**|**5. Clean**|
|---|---|---|---|---|
|**6. Transform**|**7. Analyze**|**8. Visualize**|**9. Document**|**10. Validate**|



### **Important Boundary** 

The guide explains structure, sequence, naming, and good working practices. You are still responsible for writing the code, selecting suitable cleaning decisions, choosing charts, and explaining the findings. 

Project Organization and Implementation Hints   |   Page 1 

Python Data Analysis Projects | Hints Guide 

## **1. Think Like a Project Developer** 

A data analysis project is more than a notebook containing charts. It is a small software project with inputs, processing steps, outputs, documentation, and a reproducible run order. 

**Understand the requirements** - Identify the selected project, data route, required fields, required analyses, required **1** libraries, and final repository contents. 

- **Plan the files** - Decide which file collects data, which file contains reusable functions, where raw and cleaned data will 

- **2** be stored, and where chart outputs will be saved. 

**Protect the raw input** - Save the first collected or downloaded dataset without manual editing. All cleaning should be **3** reproducible in code. 

**Separate responsibilities** - Do not place scraping, cleaning, analysis, dashboard code, and documentation in one **4** unstructured file. 

- **5 Validate before explaining** - Check the numerical result before creating a chart or writing a conclusion. 

**Make the project reproducible** - Another person should be able to understand the repository, install the **6** requirements, and run the project in the documented order. 

### **Useful Working Principle** 

### **One File, One Main Responsibility** 

A file may support several related tasks, but its purpose should be easy to describe in one sentence. For example, collect_data.py collects and saves raw data; it should not also create final charts. 

### **Decisions Worth Documenting** 

#### **Data Decisions** 

- Why a source or route was selected. 

- Why records were filtered or sampled. 

#### **Analysis Decisions** 

   - Why a feature was created. 

   - Why a chart type was selected. 

- How missing or duplicate values were handled. • Why an outlier was kept or excluded. 

- Which unavailable fields were excluded. 

- What limitation affects the conclusion. 

Project Organization and Implementation Hints   |   Page 2 

Python Data Analysis Projects | Hints Guide 

## **2. Naming and Repository Organization** 

### **Folder and File Naming Rules** 

- Use clear English names that describe the content or responsibility. 

- Use snake_case for Python files, notebooks, CSV files, and folders. 

- Avoid spaces, unclear abbreviations, and repeated words such as final_final. 

- Do not create many numbered copies of the notebook. Use Git to record changes. 

- Use consistent names in code, documentation, and saved outputs. 

#### **Clear Names** 

#### **Names to Avoid** 

- company_analysis.ipynb • new file.ipynb • collect_data.py • project final last.ipynb • largest_companies_cleaned.csv • data2.csv • top_companies_by_revenue.png • chart123.png • job_skill_demand.html • final_final_v3.ipynb 

### **Recommended Root Files** 

|**File**|**Purpose**|
|---|---|
|README.md|Explains the project, source, structure, findings, limitations, and run instructions.|
|requirements.txt|Lists the Python packages required to run the project.|
|.gitignore|Prevents temporary files, environments, caches, and local settings from being uploaded.|
|main analysis notebook|Contains the organized analysis, visualizations, findings, and limitations.|
|app.py|Optional Streamlit dashboard entry point when the bonus is completed.|



### **Recommended Local Environment** 

##### **Create a virtual environment** 

```
python -m venv .venv
```

Activate the environment using the command for your operating system, then install only the packages needed by the selected project. The .venv folder should not be uploaded to GitHub. 

Project Organization and Implementation Hints   |   Page 3 

Python Data Analysis Projects | Hints Guide 

## **3. Common Supporting Files** 

### **requirements.txt** 

List the libraries actually used by the project. A small, accurate file is more useful than a long list of unrelated packages. 

**Example package names - include only what your route uses** `numpy pandas matplotlib seaborn plotly requests beautifulsoup4 streamlit` 

### **Environment Note** 

Using pip freeze inside a large global environment may add many unrelated packages. If pip freeze is used, run it inside a clean project virtual environment and review the result. 

### **.gitignore** 

**Useful entries** `.venv/ __pycache__/ .ipynb_checkpoints/ *.pyc .DS_Store .env` 

Do not upload passwords, tokens, API keys, environment folders, Python cache files, or temporary notebook files. 

### **data/source_notes.md** 

This small documentation file records where the data came from and what happened before analysis. It is especially useful when the original source is online or the dataset was filtered. 

- Source name and source URL. 

- Date collected or downloaded. 

- Selected route: dataset or web scraping. 

- Original filename and any reproducible filtering or sampling rule. 

- Important source limitations noticed before cleaning. 

### **Path Handling** 

Keep all paths relative to the project root so the repository works on another computer. Avoid paths that contain your personal username or a fixed local drive letter. 

**Small path pattern** `from pathlib import Path RAW_DATA = Path("data/raw/example_raw.csv") CLEAN_DATA = Path("data/cleaned/example_cleaned.csv")` 

Project Organization and Implementation Hints   |   Page 4 

Python Data Analysis Projects | Hints Guide 

## **4. Project 1 - Recommended Folder Structure** 

### **Project 1: World's Largest Companies Analysis** 

The structure below separates web collection, reusable cleaning helpers, raw and cleaned data, analysis work, and saved visual outputs. 

**Repository structure** `world_largest_companies_analysis/ | |-- data/ |   |-- raw/ |   |   `-- largest_companies_raw.csv |   |-- cleaned/ |   |   `-- largest_companies_cleaned.csv |   `-- source_notes.md | |-- src/ |   |-- collect_data.py |   `-- data_utils.py | |-- charts/ |   |-- static/ |   `-- interactive/ | |-- company_analysis.ipynb |-- README.md |-- requirements.txt |-- .gitignore `-- app.py                  # Optional Streamlit bonus` 

### **Why the Main Notebook Is in the Root** 

For this level, keeping the main notebook in the project root makes relative paths and imports easier. The data, reusable code, and outputs are still separated into clear folders. 

### **Raw and Cleaned Data Rule** 

#### **data/raw** 

#### **data/cleaned** 

- Contains the first saved table. • Contains the processed dataset. 

- Preserves source text and formatting. • Uses cleaned numeric data types. 

- Must not be edited manually. • Includes engineered features. 

- Allows cleaning to be repeated. • Is used by analysis and Streamlit. 

Project Organization and Implementation Hints   |   Page 5 

Python Data Analysis Projects | Hints Guide 

## **5. Project 1 - File Responsibilities** 

|**File or Folder**|**Main Responsibility**|**Should Not Contain**|
|---|---|---|
|src/collect_data.py|Request the page, parse the required table, build the raw dataset,<br>and save the raw CSV.|Final analysis, business findings, or<br>dashboard code.|
|src/data_utils.py|Reusable text-cleaning, numeric-conversion, validation, and saving<br>helper functions.|A complete notebook workflow or<br>hard-coded final answers.|
|company_analysis.ipynb|Load data, inspect it, apply cleaning, engineer features, analyze,<br>visualize, and explain findings.|Copied raw table data or unrelated<br>experiments.|
|charts/static|Saved Matplotlib and Seaborn images with descriptive filenames.|Interactive HTML files or temporary<br>screenshots.|
|charts/interactive|Saved Plotly HTML outputs.|Raw data or notebook files.|
|data/source_notes.md|Source URL, access date, table identity, and source limitations.|Code or analysis results.|
|app.py|Optional dashboard using the cleaned dataset.|Web scraping or a second cleaning<br>pipeline.|



### **Suggested Function Boundaries** 

**Function names describe responsibilities - bodies are intentionally omitted** `def fetch_page(...): ... def extract_table(...): ... def save_raw_data(...): ... def clean_numeric_column(...): ...` 

Functions are useful when a task is repeated, can be tested separately, or has a clear responsibility. Do not create a separate function for every single line of code. 

### **Running a Script Directly** 

**General script structure** `def main(): # Call the collection steps in the intended order. ... if __name__ == "__main__": main()` 

Project Organization and Implementation Hints   |   Page 6 

Python Data Analysis Projects | Hints Guide 

## **6. Project 1 - Data Collection and Inspection** 

### **Step 1 - Inspect the Source Manually** 

- Open the approved page and locate the exact table required by the project. 

- Read the table headers and inspect a few rows before writing extraction code. 

- Notice citation markers, units, commas, currency symbols, missing values, and unusual text. 

- Confirm whether monetary values use millions, billions, or another unit. 

### **Step 2 - Collect the Raw Table** 

- Use requests with a timeout and basic exception handling. 

- Check the response before parsing the HTML. 

- Use BeautifulSoup to locate the correct table and extract headers and rows. 

- Check that each extracted row has the expected number of values. 

- Save the result immediately in data/raw/largest_companies_raw.csv. 

**Small request pattern - not a complete scraper** `response = requests.get(url, timeout=30) response.raise_for_status()` 

### **Step 3 - Inspect the Raw Dataset** 

- **Structure Checks Quality Checks** • shape and column names • missing values • head and sample rows • duplicate rows • data types with info() • text patterns and spacing • unexpected extra columns • unusual numeric-looking values 

### **Write Inspection Notes Before Cleaning** 

Use a short Markdown cell to list the problems you observed. This creates a clear connection between the inspection and the cleaning steps that follow. 

Project Organization and Implementation Hints   |   Page 7 

Python Data Analysis Projects | Hints Guide 

## **7. Project 1 - Cleaning and Feature Engineering** 

### **Recommended Cleaning Order** 

|**Order**|**Task**|**Hint**|
|---|---|---|
|1|Standardize column names|Use consistent lowercase snake_case names.|
|2|Clean text spacing|Strip leading and trailing spaces and review repeated whitespace.|
|3|Remove citation markers|Use Regex to remove reference markers while preserving the real text.|
|4|Clean numeric text|Remove allowed symbols, separators, and units only after confirming their meaning.|
|5|Convert data types|Convert rank, revenue, profit, and employees to suitable numeric types.|
|6|Review conversion failures|Inspect values that became missing after numeric conversion.|
|7|Handle missing values|Choose a justified action instead of applying one rule to every column.|
|8|Review duplicates and unusual<br>values|Remove only genuine duplicates and explain important outliers.|
|9|Save the cleaned dataset|Write a new file in data/cleaned without overwriting the raw file.|



### **Feature Engineering** 

Create one feature at a time, inspect sample values, and confirm that the source columns use compatible units before comparison. 

**Business formulas - apply them only after validating the source columns** `profit_margin = profit / revenue * 100 revenue_per_employee = revenue / employees` 

- Check for zero or missing denominators before division. 

- Give engineered columns clear names and document their meaning. 

- Use NumPy to create one meaningful category with thresholds that you can justify. 

- Do not select category thresholds only to make the chart look balanced. 

Project Organization and Implementation Hints   |   Page 8 

Python Data Analysis Projects | Hints Guide 

## **8. Project 1 - Analysis, Visuals, and Findings** 

### **A Reliable Analysis Pattern** 

**1 Define the purpose** - State what comparison or relationship you are examining. 

|**2**<br>**Prepare the result table**- Select the required columns, aggregate or sort the data, and inspect the numerical result.|
|---|



**3 Choose the chart** - Select a chart that matches the variable types and the analytical purpose. 

|**4**|**Create and label the visual**- Use a clear title, readable labels, suitable ordering, and appropriate units.|
|---|---|
|**5**|**Write an observation**- Describe the strongest result shown by the table or chart using numbers where possible.|



**6 Save the output** - Use a descriptive filename in the correct static or interactive folder. 

### **Examples of Analysis Planning** 

|**Analysis Goal**|**Data Needed**|**Possible Output**|
|---|---|---|
|Rank companies by revenue|company, revenue|Sorted table and horizontal ranking chart.|
|Compare countries or industries|category column and count or<br>numeric measure|Frequency chart or grouped comparison.|
|Study revenue and profit|revenue, profit|Scatter plot, correlation when appropriate, and outlier<br>notes.|
|Compare operational efficiency|profit margin and revenue per<br>employee|Ranked table or interactive comparison plot.|
|Review unusual companies|relevant numeric and category<br>columns|Filtered table and a written explanation of why values are<br>unusual.|



### **Correlation Is Not Causation** 

A relationship between two numeric variables does not prove that one causes the other. Explain the observed pattern and possible limitations without making unsupported claims. 

Project Organization and Implementation Hints   |   Page 9 

Python Data Analysis Projects | Hints Guide 

## **9. Project 2 - Recommended Folder Structure** 

### **Project 2: Job Market Skills Analyzer** 

The project may use an approved dataset or an approved scraping route. The structure supports both routes without forcing unused files. 

**Repository structure** `job_market_skills_analyzer/ | |-- data/ |   |-- raw/ |   |   `-- job_postings_raw.csv |   |-- cleaned/ |   |   `-- job_postings_cleaned.csv |   `-- source_notes.md | |-- src/ |   |-- collect_data.py       # Scraping route only |   |-- data_utils.py |   `-- text_processing.py | |-- config/ |   |-- skills_list.txt |   `-- role_mapping.csv | |-- charts/ |   |-- static/ |   `-- interactive/ | |-- job_market_analysis.ipynb |-- README.md |-- requirements.txt |-- .gitignore `-- app.py                    # Optional Streamlit bonus` 

### **Route-Specific Note** 

#### **Approved Dataset Route** 

- Keep the original downloaded file in data/raw. 

- Document any filter or sample rule. 

- collect_data.py is not required. 

- Do not create unused empty files. 

#### **Approved Scraping Route** 

- Use src/collect_data.py. 

- Save collected records before cleaning. 

- Document the source and collection date. 

- Respect the source conditions in the brief. 

Project Organization and Implementation Hints   |   Page 10 

Python Data Analysis Projects | Hints Guide 

## **10. Project 2 - File Responsibilities** 

|**File or Folder**|**Main Responsibility**|**Important Note**|
|---|---|---|
|src/collect_data.py|Collect and save raw job postings for the scraping route.|Do not use it for a ready dataset route.|
|src/data_utils.py|Reusable loading, column-cleaning, missing-value, duplicate, and<br>save helpers.|Keep functions general and clearly<br>named.|
|src/text_processing.py|Functions for text cleanup, Regex extraction, skill detection, and<br>standardization.|Test patterns on small examples before<br>full use.|
|config/skills_list.txt|One controlled skill term per line.|Build the list from project scope and<br>observed data.|
|config/role_mapping.csv|Maps title keywords or title variants to a main role.|Review unmatched titles instead of<br>forcing every title.|
|job_market_analysis.ipynb|Inspection, cleaning workflow, feature engineering, analysis,<br>visualizations, findings, and limitations.|Do not duplicate full helper functions in<br>many cells.|
|app.py|Optional dashboard built from the cleaned dataset.|Do not recollect or reclean all data inside<br>the app.|



### **Example Configuration Formats** 

**config/skills_list.txt - small illustrative example** `Python SQL Excel Power BI Tableau` 

|**config/role_mapping.csv - illustrative format, not a complete mapping**<br>|
|---|
|`original_keyword,main_role`|
|`data analyst,Data Analyst`|
|`data engineer,Data Engineer`|
|`business intelligence,BI Analyst`|



Configuration files make frequently edited rules visible and prevent long lists from being copied across several notebook cells. 

Project Organization and Implementation Hints   |   Page 11 

Python Data Analysis Projects | Hints Guide 

## **11. Project 2 - Select and Inspect the Data Route** 

### **Step 1 - Confirm the Route and Source** 

- Use only the approved dataset or an approved public scraping source. 

- Check that the available record count meets the project requirement. 

- Record the source name, URL, access date, route, and original filename in source_notes.md. 

- If filtering or sampling is needed, make it reproducible and document the exact rule. 

### **Step 2 - Inspect Available Fields** 

|**Field**|**Questions to Ask Before Analysis**|
|---|---|
|Job title|Is it complete? Are there many spelling or naming variations?|
|Company|Is the value reliable and useful for comparison?|
|Location|Does it contain city, country, remote labels, or mixed text?|
|Job description|Is it available and detailed enough for Regex and skill detection?|
|Employment type|Are values standardized or mixed?|
|Work mode|Is remote, hybrid, or on-site explicitly stated?|
|Experience|Is it numeric, a range, or embedded in text?|
|Salary|Are currency, range, and salary period available?|
|Posted date|Can it be converted to a valid date?|
|Source URL|Is it available and valid for the selected route?|



### **Do Not Invent Missing Information** 

If salary, work mode, experience, or descriptions are unavailable or unreliable, document the limitation and adapt only the affected analysis as allowed by the Student Brief. 

Project Organization and Implementation Hints   |   Page 12 

Python Data Analysis Projects | Hints Guide 

## **12. Project 2 - Cleaning and Standardization** 

### **Recommended Cleaning Sequence** 

**1 Clean column names** - Use consistent names and remove unnecessary spacing. **2 Normalize text** - Strip spaces and standardize capitalization without destroying meaningful acronyms. **Remove duplicate postings** - Use a reasonable combination such as title, company, location, and description or **3** URL. **4 Standardize main roles** - Review title patterns, build a mapping, and keep an Other category for unmatched cases. **5 Standardize work mode and employment type** - Map known variants to a small controlled set of labels. **6 Clean location values** - Separate city or country only when the source format supports a reliable rule. **7 Convert dates** - Use a valid datetime type and inspect failed conversions. **8 Process salary and experience** - Extract available components without guessing missing values. **9 Save the cleaned dataset** - Write job_postings_cleaned.csv and use it for analysis and the dashboard. 

### **Standardization Advice** 

- Inspect value counts before creating a mapping. 

- Keep the original job title column and create a separate main_role column. 

- Do not force every rare title into an unrelated role. 

- Review the size of Other and Unknown categories after mapping. 

Project Organization and Implementation Hints   |   Page 13 

Python Data Analysis Projects | Hints Guide 

## **13. Project 2 - Regex and Text Processing** 

### **A Safe Regex Workflow** 

**1 Collect text examples** - Choose realistic positive, negative, and unusual samples from the dataset. 

**2 Define the target** - Decide exactly what the pattern should capture and what it should ignore. **3 Write a small pattern** - Begin with one format instead of trying to cover every case immediately. **4 Test and review** - Check correct matches, missed matches, and false matches. **5 Expand carefully** - Add alternatives only when a real data format requires them. 

**6 Apply to the dataset** - Inspect the extracted columns and preserve unmatched values as missing or unknown. 

### **Useful Test Examples** 

**Test data only - the Regex solution is intentionally not included** `experience_samples = [ "2 years", "3+ years", "2-5 years", "Experience not specified" ] salary_samples = [ "USD 60,000-80,000 per year", "25 per hour", "Salary not listed" ]` 

### **Skill Detection Advice** 

- Use case-insensitive matching where appropriate. 

- Use word boundaries or carefully designed rules to reduce partial matches. 

- Pay special attention to short skills such as R or C and terms with symbols. 

- Review random matched and unmatched descriptions before trusting the counts. 

- Keep one indicator column per selected skill and create skill_count from those indicators. 

### **A Pattern That Runs Is Not Automatically Correct** 

Regex quality is measured by the accuracy of matches, not only by the absence of an error. Always review false matches and missed formats. 

Project Organization and Implementation Hints   |   Page 14 

Python Data Analysis Projects | Hints Guide 

## **14. Project 2 - Features, Analysis, and Skill Comparisons** 

### **Feature Engineering Order** 

|**Feature**|**Suggested Approach**|**Review Question**|
|---|---|---|
|main_role|Map title keywords or title variants to a controlled role list.|Does Other contain too many<br>important titles?|
|seniority_level|Use explicit title or description evidence when available.|Were unknown cases kept instead of<br>guessed?|
|skill indicators|Create 0/1 or Boolean columns for selected skills.|Do sample descriptions match the<br>indicators correctly?|
|skill_count|Sum the selected skill indicator columns for each record.|Does the total equal the indicator<br>sum?|
|NumPy category|Create a justified experience, salary, or skill-demand category.|Are the thresholds meaningful and<br>documented?|



### **Analysis Planning Examples** 

|**Goal**|**Preparation**|**Possible Visual**|
|---|---|---|
|Most common roles|Count standardized main_role values.|Sorted bar chart.|
|Most requested skills|Sum validated skill indicator columns.|Horizontal bar chart.|
|Skills by role|Group skill indicators by main_role.|Grouped bar chart or heatmap.|
|Work mode distribution|Use standardized work_mode values.|Bar chart with counts or percentages.|
|Experience or salary distribution|Use reliable numeric fields only.|Histogram and/or box plot.|
|Skills appearing together|Build a co-occurrence table from skill indicators.|Heatmap using a readable subset.|
|Interactive exploration|Select dimensions useful for filtering or hovering.|Plotly bar or scatter chart.|



### **Validate Skill Comparisons** 

A high skill count may be caused by a larger role sample. Compare counts and percentages carefully, and state which measure you used. 

Project Organization and Implementation Hints   |   Page 15 

Python Data Analysis Projects | Hints Guide 

## **15. Recommended Notebook Structure** 

Use clear Markdown headings so the notebook reads like a report and the code runs in a logical sequence. 

|**Section**|**What to Include**|
|---|---|
|1. Project Objective|A brief description of the selected problem and the main goal.|
|2. Imports and Settings|Required libraries, display settings, and path variables.|
|3. Data Source or Collection|Load the raw data or call the documented collection process.|
|4. Initial Inspection|Shape, columns, types, missing values, duplicates, and inspection notes.|
|5. Data Cleaning|Organized transformations with explanations for important decisions.|
|6. Cleaned Data Validation|Types, missing values, duplicate review, ranges, and sample values after cleaning.|
|7. Feature Engineering|New columns, formulas, categories, and validation of sample results.|
|8. Analysis and Visualizations|One clear subsection for each required analysis task.|
|9. Final Findings|Five to eight supported findings using numbers or comparisons.|
|10. Limitations|Source limitations, missing fields, assumptions, and possible improvements.|



### **Notebook Coding Habits** 

|**Helpful Habits**|**Habits to Avoid**|
|---|---|
|• Use small, focused cells.|• One cell containing the whole project.|
|• Add Markdown before major steps.|• Repeated imports throughout the notebook.|
|• Reuse functions where appropriate.|• Hidden dependence on old cell output.|
|• Run from top to bottom.|• Printing hundreds of rows.|
|• Show only useful output.|• Keeping failed experiments in the final flow.|



Project Organization and Implementation Hints   |   Page 16 

Python Data Analysis Projects | Hints Guide 

## **16. Chart Selection and Written Observations** 

|**Analytical Purpose**|**Common Chart Choice**|**Reminder**|
|---|---|---|
|Compare category counts|Bar chart or horizontal bar chart|Sort when ranking is important.|
|Show top items|Horizontal bar chart|Useful when labels are long.|
|Show a numeric distribution|Histogram and/or box plot|Check skew and outliers.|
|Compare numeric values across<br>categories|Box plot or bar chart of a justified summary|State whether the value is mean, median, or<br>another measure.|
|Show a relationship between two<br>numeric variables|Scatter plot|Use color or size only when it adds meaning.|
|Show change over time|Line chart|Use only when a meaningful date sequence<br>exists.|
|Compare skill co-occurrence|Heatmap|Limit the number of skills to preserve readability.|
|Allow exploration|Plotly bar, scatter, or other suitable<br>interactive chart|Use hover information and meaningful labels.|



### **Before Creating a Chart** 

- Inspect the result table and confirm that sorting, grouping, and units are correct. 

- Decide whether counts, percentages, averages, or medians answer the purpose best. 

- Reduce high-cardinality categories instead of creating an unreadable chart. 

- Do not repeat the same chart in several libraries without analytical value. 

### **Observation Pattern** 

**Writing support - replace the blanks with evidence from your analysis** `The chart shows that __________. The largest value or difference is __________. This result is based on __________. A limitation or unusual case is __________.` 

An observation describes what the current chart or table shows. A final finding is a more important conclusion supported by one or more analysis results. 

Project Organization and Implementation Hints   |   Page 17 

Python Data Analysis Projects | Hints Guide 

## **17. README, GitHub, and Reproducibility** 

### **Recommended README Headings** 

##### **README.md outline** 

```
# Project Title
```

```
## Project Overview
## Data Source
## Repository Structure
## Tools and Libraries
## Data Collection or Loading
## Data Cleaning and Feature Engineering
## Analysis and Visualizations
## Key Findings
## Limitations
## How to Run the Project
```

### **What the Run Instructions Should Explain** 

- How to clone or download the repository. 

- How to create and activate the environment. 

- How to install requirements. 

- Which script or notebook should be run first. 

- Where the cleaned data and charts will be created or found. 

- How to run Streamlit when the bonus is included. 

### **Git Habits That Improve the Project** 

#### **Useful Commit Messages** 

- Set up project structure 

- Add raw data collection 

- Clean numeric columns 

- Add skill extraction 

- Complete final findings 

#### **Repository Cleanup** 

- Remove duplicate notebooks. 

- Remove temporary CSV files. 

- Remove unused chart images. 

- Exclude .venv and cache folders. 

- Check that README filenames match. 

### **Reproducibility Test** 

Restart the notebook kernel and run all cells from the beginning. Fix missing variables, incorrect paths, hidden dependencies, and files that are created only by a previously executed cell. 

Project Organization and Implementation Hints   |   Page 18 

Python Data Analysis Projects | Hints Guide 

## **18. Optional Streamlit Bonus** 

The dashboard should use the cleaned project dataset. It should present the most useful results interactively, not repeat the entire notebook. 

### **Recommended app.py Structure** 

##### **Structure only - not a complete Streamlit application** 

`1. Import libraries and define paths` 

`2. Load the cleaned dataset` 

`3. Add a page title and short project description` 

`4. Create at least two useful filters` 

`5. Display key metrics` 

`6. Display at least two useful visualizations` 

`7. Add short notes or insights` 

`8. Handle missing files or empty filter results` 

### **Project 1 Dashboard Ideas** 

- Country and industry filters. 

- KPIs such as number of companies, total revenue, or average profit margin. 

- A ranking chart and an efficiency or relationship chart. 

### **Project 2 Dashboard Ideas** 

- Main role, location, work mode, or skill filters when available. 

- KPIs such as number of postings, most requested skill, or median salary when reliable. 

- A skill-demand chart and a role, location, or salary comparison. 

### **Run Command** 

```
streamlit run app.py
```

### **Keep the Dashboard Simple** 

Use the same cleaned dataset and the same validated logic as the notebook. Do not place web scraping, a second cleaning pipeline, or many unrelated charts inside app.py. 

Project Organization and Implementation Hints   |   Page 19 

Python Data Analysis Projects | Hints Guide 

## **19. Common Mistakes to Avoid** 

|**Mistake**|**Why It Causes a Problem**|**Better Practice**|
|---|---|---|
|Editing the raw CSV manually|The cleaning process cannot be repeated or explained.|Preserve the raw file and perform transformations<br>in code.|
|Using unclear filenames|The repository becomes difficult to understand.|Use descriptive snake_case names.|
|Mixing every task in one file|Collection, cleaning, and analysis become hard to test<br>and maintain.|Separate main responsibilities across files.|
|Creating charts before checking<br>results|A polished chart may visualize an incorrect calculation.|Inspect the result table first.|
|Applying one missing-value rule<br>everywhere|Different columns have different meanings and risks.|Choose a justified action for each important field.|
|Writing Regex without test<br>examples|False matches and missed formats remain hidden.|Test positive, negative, and unusual examples.|
|Inventing salary, work mode, or<br>experience|The analysis becomes misleading.|Keep unavailable values missing or unknown and<br>document the limitation.|
|Uploading temporary or private<br>files|The repository becomes large or unsafe.|Use .gitignore and review the repository before<br>submission.|
|Depending on cell execution<br>history|The notebook fails when another person runs it.|Restart the kernel and run all cells in order.|
|Writing unsupported conclusions|The finding may reflect expectation rather than data.|Use numbers, comparisons, and limitations from<br>the analysis.|



### **Final Repository Review** 

|**Content Review**|**Run Review**|
|---|---|
|• Raw and cleaned data are separate.|• Paths are relative.|
|• Required scripts and notebook are included.|• Requirements are accurate.|
|• Charts use clear filenames.|• Notebook runs top to bottom.|
|• README matches the repository.|• Saved outputs are created correctly.|
|• Limitations are documented.|• Streamlit runs if included.|



### **Organized work makes the analysis easier to build, explain, review, and improve.** 

Project Organization and Implementation Hints   |   Page 20 

