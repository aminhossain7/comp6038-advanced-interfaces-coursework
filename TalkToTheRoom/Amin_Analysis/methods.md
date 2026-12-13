# Section (b) – Methods: Experimental Setup and Data Analysis

## 1. Development Environment

The TalkToTheRoom project was developed using Unity to investigate how interactive systems can provide information about indoor environments to visually impaired users.

For my individual contribution, I configured the existing Unity project on a Windows computer and used Visual Studio Code for Python development, experimental data analysis and version control.

Python 3.12 was used alongside Pandas, Matplotlib and OpenPyXL. Pandas was used to process experimental data, Matplotlib was used to generate performance graphs, and OpenPyXL supported the processing of Excel files.

Git and GitHub were used to maintain a record of my individual contributions.

## 2. Experimental Design

The evaluation was divided into two parts: secondary analysis of the existing group experiment and supplementary Geometry-based testing.

The original group experiment was conducted on 25 November 2026 using the revised Room2 environment in the macOS Unity Editor. It compared the Geometry method with the DeepSeek model across 16 questions.

The questions covered different categories, including colour, counting, proximity, object existence, doorway accessibility and relative positioning.

I used the existing group experimental dataset to conduct further statistical analysis and generate comparative performance graphs.

## 3. Supplementary Geometry Testing

To investigate additional limitations of the Geometry method, I conducted ten supplementary tests using the existing revised Room2 environment.

The questions focused on object identification, colour recognition, object shape, existence, doorway accessibility and spatial relationships.

For each test, the question, expected answer, actual system response, response time and test outcome were recorded in an Excel spreadsheet named `Amin_Experimental_Results.xlsx`.

A test was classified as passed when the system provided the expected answer. Otherwise, it was classified as failed.

These supplementary tests were analysed separately because they used different questions from the original group experiment.

## 4. Data Processing and Feature Extraction

The original group experimental results were stored in JSON format. I developed a Python script named `group_analysis.py` to extract and organise the relevant experimental information.

The extracted features included:

- Question identification number.
- Question category.
- Expected and actual answers.
- Evaluation method.
- Answer classification.
- Recorded response time.
- Available uncertainty indicators.

The extracted information was converted into a structured Pandas DataFrame to support statistical analysis.

The supplementary experimental results were processed separately using `personal_analysis.py`.

## 5. Performance Evaluation Metrics

The performance of each method was evaluated using accuracy, failure rate and response-time statistics.

Accuracy was calculated by dividing the number of fully correct answers by the total number of questions and multiplying the result by 100.

For the group experiment, failure rate was calculated using the number of incorrect answers. Partially correct answers were recorded separately.

Response-time analysis included the mean, median, minimum, maximum and sample standard deviation where measurements were available.

Missing Geometry response times in the original group dataset were excluded rather than replaced with estimated values.

## 6. Performance Visualisation

Two Python scripts, `personal_graphs.py` and `group_graphs.py`, were developed to visualise the experimental results.

Seven graphs were generated, covering personal testing accuracy, answer distribution, response times, group accuracy comparison and category-specific performance.

The graphs were exported as PNG files at 300 DPI to maintain visual quality when incorporated into the coursework report.

CSV summary files were also generated to support transparency and reproducibility.

## 7. Methodological Constraints

Several constraints were identified during the evaluation. The Geometry method relied on object identification and supported question types, which limited its ability to interpret certain spatial relationships.

The original group dataset contained only one run per method and did not include Geometry response-time measurements. Consequently, a controlled response-time comparison between Geometry and DeepSeek was not possible.

The supplementary experiment also used a different set of questions, meaning that its accuracy results could not be directly compared with the original experiment as an equivalent benchmark.

These constraints were considered when interpreting the experimental findings.

## 8. Version Control and Reproducibility

The experimental spreadsheets, Python scripts, statistical summaries and performance graphs were organised within the `Amin_Analysis` directory.

Individual Git commits were created at different stages of development to document the progress of experimental testing, statistical analysis, visualisation and evaluation.

This approach provides a record of my individual contribution while keeping the analysis separate from the existing group implementation.