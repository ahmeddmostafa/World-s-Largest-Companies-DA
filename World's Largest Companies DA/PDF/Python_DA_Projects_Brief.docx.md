Python Data Analysis Projects | Student Brief 

# **PYTHON DATA ANALYSIS PROJECTS** 

**Student Project Brief** 

**Project Type** Individual 

**Duration** 

10 days 

**Development Environment** VS Code with the Jupyter extension **Submission** GitHub repository link 

**Choose ONE project and complete all required tasks.** 

**PROJECT 1 World’s Largest Companies Analysis** 

**PROJECT 2 Job Market Skills Analyzer** 

## **Requirements for Both Projects** 

#### **Required Tools and Working Rules** 

- Use NumPy, Pandas, Regular Expressions, Matplotlib, Seaborn, and Plotly. 

- Keep the raw data separate from the cleaned data. Do not manually edit the raw data file. 

- Organize repeated cleaning or transformation tasks into reusable functions where appropriate. 

- Make sure the final notebook runs from top to bottom in a clear order. 

- Choose an appropriate chart type for each task and write one short sentence explaining the choice. 

- Give every chart a clear title, readable labels, and one written observation. 

- Avoid repeating the same chart in different libraries without an analytical reason. 

#### **Minimum Data Size** 

- Project 1: scrape all rows from the required Wikipedia table. 

- Project 2 dataset route: use at least 500 relevant job records. 

- Project 2 scraping route: collect at least 100 job records. 

#### **Required Repository Contents** 

- Raw data and cleaned data. 

- Data collection file or clear source documentation. 

- Analysis notebook and saved chart outputs, including interactive Plotly output where required. 

- README with the project overview, source, requirements, findings, limitations, and run instructions. 

- All files required to run the project. 

Individual Project   |   Page 1 of 4 

Python Data Analysis Projects | Student Brief 

## **Project 1 — World’s Largest Companies Analysis** 

**Goal:** Collect, clean, analyze, and visualize company data to produce business insights about revenue, profit, employees, countries, and industries. 

### **— Approved Data Source: Wikipedia** **<u>List of largest companies by revenue</u>** 

https://en.wikipedia.org/wiki/List_of_largest_companies_by_revenue 

#### **A. Collect and Save the Raw Data** 

- ☐ Retrieve the page HTML using requests. ☐ Use a timeout, check the response status, and include ☐ Parse the required table using BeautifulSoup. basic error handling. ☐ Extract all rows from the required table. ☐ Do not use pandas.read_html for the main extraction and do not copy table data manually. ☐ Save the collected data before any cleaning or transformation. 

### **B. Required Columns** 

- **Rank Company Country Industry** 

- **Revenue Profit Employees —** 

- **C. Clean the Data** ☐ Clean column names and text spacing. ☐ Remove citation markers such as [1] and [2] using ☐ Remove currency symbols, commas, units, and Regular Expressions. unnecessary text from numeric columns. ☐ Convert Rank, Revenue, Profit, and Employees to ☐ Handle missing values and remove duplicate rows when suitable numeric data types. appropriate. ☐ Review unusual or impossible values and document how ☐ Save a separate cleaned dataset. they were handled. 

#### **C. Clean the Data** 

#### **D. Create New Features** 

- ☐ Create Profit Margin. 

- ☐ Create Revenue per Employee. 

- ☐ Create at least one additional category using NumPy, such as a revenue, profit, or company-size category. 

#### **E. Complete the Analysis** 

☐ Identify and visualize the companies with the highest ☐ Identify and visualize the companies with the highest revenue. profit. 

- ☐ Summarize company counts by country. ☐ Summarize company counts by industry. 

- ☐ Compare average revenue and average profit across ☐ Analyze the relationship between revenue and profit. industries. ☐ Compare company performance using Profit Margin and ☐ Analyze the relationship between employee count and Revenue per Employee. revenue. ☐ Complete one additional business analysis selected by ☐ Identify important outliers or unusual companies. the student. 

- ☐ Identify important outliers or unusual companies. 

##### **Visualization Requirements** 

**Final Findings** 

**Optional Bonus — Streamlit** 

- ☐ Country and industry frequency charts. ☐ Write 5–8 findings supported by the ☐ Use the cleaned project data. ☐ A top-company ranking chart. analysis. ☐ Include at least two relevant filters. ☐ One numeric distribution. ☐ Include numbers or comparisons when ☐ Include KPI cards or key metrics. ☐ One category-versus-numeric possible. ☐ Include at least two useful visualizations. comparison. ☐ State at least one source limitation. ☐ At least two numeric relationship charts. ☐ Suggest one improvement or extension. 

- ☐ At least two interactive Plotly charts. 

Individual Project   |   Page 2 of 4 

Python Data Analysis Projects | Student Brief 

## **Project 2 — Job Market Skills Analyzer** 

**Goal:** Analyze job-posting data to identify common roles, locations, work arrangements, experience requirements, salaries, and in-demand technical skills. 

### **A. Select ONE Data Route** 

##### **Route 1 — Approved Dataset** 

**Route 2 — Approved Web Scraping** 

☐ Use at least 500 relevant job records. ☐ Collect at least 100 job records from an approved public source. If ☐ Document the source and the filtering or sampling method, if used. the source contains fewer records, obtain instructor approval. ☐ Do not use another dataset without approval. ☐ Save the collected data before cleaning. **Source:** <u>Kaggle — Data Analyst Job Postings</u> ☐ Document the source URL and collection date. **Recommended source:** <u>Real Python Fake Jobs</u> 

#### **Responsible Scraping Rules — Route 2 Only** 

☐ Use a public website that does not require login, payment, ☐ Use an approved source and review its Terms of Use and CAPTCHA solving, or automation bypass. robots.txt before collecting data. ☐ Use a clear User-Agent, timeout, status check, and basic ☐ Limit and space requests responsibly. Do not send rapid error handling. repeated requests. ☐ Collect only the fields required for the project and do not ☐ Do not scrape LinkedIn, Indeed, Glassdoor, Wuzzuf, or collect personal contact information. similar restricted websites. 

#### **B. Build the Cleaned Dataset** 

☐ Keep the fields supported by the selected source: Job Title, ☐ Do not invent unavailable values. Document important Company, Location/Country, Job Description, Employment Type, missing fields and data limitations. Work Mode, Experience, Salary, Posted Date, and Source URL. ☐ Remove duplicate job records using a reasonable ☐ Clean column names, text spacing, and inconsistent combination of fields. capitalization. ☐ Standardize employment type and work mode values. ☐ Standardize job titles into a smaller set of main roles where ☐ Convert dates, salary, and experience fields to suitable possible. formats when possible. 

- ☐ Clean location values and separate country or city when possible. ☐ Save a separate cleaned dataset. 

#### **C. Complete at Least TWO Meaningful Regex Tasks** 

☐ Extract minimum and maximum years of experience from ☐ Extract minimum and maximum salary, currency, and salary text. period. ☐ Detect remote, hybrid, or on-site terms. Detect remote, hybrid, or on-site terms. ☐ Find required technical skills inside job descriptions. 

☐ Detect remote, hybrid, or on-site terms. Detect remote, hybrid, or on-site terms. ☐ Remove HTML fragments, reference symbols, or repeated unwanted characters. 

#### **D. Create New Features** 

☐ Create a standardized Main Role column. ☐ Create skill indicator columns for important skills such as Python, SQL, Excel, Power BI, Tableau, Pandas, NumPy, Machine Learning, Git, or Cloud. ☐ Create at least one category using NumPy, such as an experience, salary, or skill-demand category. 

- ☐ Create a Seniority Level column when the source supports it. ☐ Create a Skill Count column. 

Individual Project   |   Page 3 of 4 

Python Data Analysis Projects | Student Brief 

## **Project 2 — Analysis, Visualizations, and Final Outputs** 

#### **E. Complete the Analysis** 

☐ Summarize and visualize the most common job titles or ☐ Identify the companies or locations with the most job main roles. postings. ☐ Extract, count, and visualize the most requested technical ☐ Compare required skills across job roles. skills. ☐ Analyze the most common experience levels. ☐ Analyze the distribution of remote, hybrid, and on-site ☐ Compare skills with salary levels when sufficient salary jobs. data is available. ☐ Analyze salary distribution when reliable salary data is ☐ Complete one additional job-market analysis selected by available. the student. 

☐ Analyze which skills frequently appear together. 

#### **F. Visualization Requirements** 

☐ Create categorical frequency charts for roles, skills, ☐ Create one numeric distribution for salary, experience, or locations, or companies. Skill Count. ☐ Create one category-versus-numeric comparison. ☐ Create one meaningful two-variable relationship chart. ☐ Compare skill demand across roles or experience levels. ☐ Visualize skill co-occurrence when the available data ☐ Create at least two interactive Plotly visualizations. supports it. ☐ Do not use pie charts for high-cardinality categories or ☐ Use Matplotlib, Seaborn, and Plotly in the final work. repeat a chart without analytical value. ☐ Write one short sentence explaining why each chart type was selected. 

#### **G. Rules for Missing or Limited Data** 

• Do not invent salary, experience, work-mode, or • Replace only an analysis that cannot be completed with job-description values. another relevant analysis. 

- Document every replacement and the reason for it in the • Do not create comparisons when a field contains only one README. meaningful category. 

##### **H. Final Findings** 

- ☐ Write 5–8 findings about demand, skills, locations, work modes, experience, or salary. 

☐ Support conclusions with data rather than personal expectations. 

- ☐ State the main limitations of the selected source. 

##### **Optional Bonus — Streamlit Dashboard** 

   - ☐ Use the cleaned project data. 

   - ☐ Include at least two relevant filters. 

   - ☐ Include KPI cards or key metrics. 

   - ☐ Include at least two useful visualizations. 

- ☐ Explain how the results could help a student or job seeker plan a learning path. 

**End of Student Project Brief** 

Individual Project   |   Page 4 of 4 

