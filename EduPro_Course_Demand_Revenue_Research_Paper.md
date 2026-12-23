# Predictive Modeling for Course Demand and Revenue Forecasting on EduPro

## Abstract

This project examines whether EduPro’s 2025 course and transaction records can support estimates of monthly course demand and revenue. Course, teacher, and transaction data were linked and summarized by course and month. A previous-month baseline was compared with a Random Forest regressor using January–September 2025 for training and October–December 2025 for evaluation. Random Forest produced lower mean absolute error (MAE) and root mean squared error (RMSE) for both transaction count and recorded revenue in this three-month test. The result is a pilot comparison only: the dataset contains about one year of history, and transaction count has not been confirmed to equal enrollment count.

## 1. Introduction and business problem

Online learning platforms need timely information to plan course launches, pricing, and instructor onboarding. EduPro’s project brief identifies a lack of predictive estimates for course demand and revenue. This analysis uses historical activity to test a first forecasting approach and to describe the evidence, uncertainty, and data needs that should guide future work.

The targets are monthly transaction count per course, monthly recorded revenue per course, and revenue aggregated by course category. Transaction count is treated as a demand proxy. It is not called enrollment count because the workbook does not establish that every transaction record corresponds to exactly one enrollment.

## 2. Dataset

The workbook contains four sheets: Users, Teachers, Courses, and Transactions. The analysis uses Courses, Teachers, and Transactions. Courses provides course category, type, level, price, duration, and rating. Teachers provides expertise, years of experience, and rating. Transactions provides transaction ID, user ID, course ID, teacher ID, date, and amount. Transaction dates run from January 1 through December 30, 2025.

The cleaned lookup sheets contain 60 courses and 60 teachers; Transactions contains 10,000 records. User names, email addresses, and other personal profile details were not used in the course-level analysis.

## 3. Data preparation

Transactions were joined to Courses using CourseID and to Teachers using TeacherID. The joins retained the 10,000 transaction rows. Checks found no duplicate transaction IDs, missing transaction fields, negative amounts, or unmatched course and teacher IDs in the records reviewed.

A total of 6,403 transaction records have an amount of zero. These records were retained because they may correspond to free-course activity. The workbook does not explain whether zero amounts indicate a free enrollment, another transaction type, or an adjustment, so that interpretation requires confirmation.

Transactions were aggregated by course and month. Transaction count was calculated by counting transaction IDs, and recorded revenue was calculated by summing Amount. Course and teacher characteristics were available as candidate model inputs. A previous-month value was calculated using earlier-month observations only.

## 4. Exploratory data analysis

Monthly summaries show that recorded transaction volume and revenue vary across 2025. The category revenue chart shows differences in total recorded revenue across course categories; Artificial Intelligence, Business, and Project Management appear among the highest-revenue categories in the dashboard view. These are descriptive patterns in this workbook and do not show that category membership or any course attribute caused the revenue differences.

Transaction count and revenue answer different questions. Free or lower-priced courses can have substantial transaction activity without producing comparable revenue. Zero-amount records therefore affect demand summaries while contributing no recorded revenue.

## 5. Forecasting methods

Two methods were compared for course-level monthly transaction count and recorded revenue:

1. **Previous-month baseline:** the forecast for a month equals that course’s result in the preceding month.
2. **Random Forest regression:** a model using course price, duration, rating, category, type, level, and the previous month’s target value.

The time-based split trained on January–September 2025 and evaluated on October–December 2025. A time split is appropriate to the forecasting question because predictions should use earlier observations to estimate later periods. No random mixing of future months into training was used.

## 6. Evaluation and results

MAE reports average absolute prediction error. RMSE gives more weight to larger errors. The scores below are the notebook’s reported results on the October–December 2025 test data.

| Target | Method | MAE | RMSE |
|---|---|---:|---:|
| Transaction count | Previous-month baseline | 3.99 | 5.08 |
| Transaction count | Random Forest | 2.99 | 3.85 |
| Recorded revenue (workbook amount units) | Previous-month baseline | 395.11 | 991.33 |
| Recorded revenue (workbook amount units) | Random Forest | 293.25 | 699.88 |

Random Forest had lower MAE and RMSE than the baseline for both targets on this test period. This does not establish that Random Forest will remain better on later data: the holdout contains only three months, and the model comparison should be repeated as more data becomes available.

## 7. Insights and recommendations

- Use these results as an initial comparison for planning discussions, not as guaranteed estimates of future course performance.
- Confirm whether one transaction represents one enrollment before describing transaction count as enrollment demand.
- Review the 6,403 zero-amount records and document whether they represent free enrollments or another transaction type.
- Add course launch, availability, and retirement dates so zero-transaction months can be interpreted correctly.
- Collect several years of consistent monthly data and repeat time-based evaluation across multiple forecast windows.
- Review results by category and course, and monitor errors for free and paid courses separately before applying forecasts to pricing or launch decisions.

## 8. Limitations

The workbook covers approximately one year, which is insufficient to establish dependable annual seasonality. The test set includes October through December only, so error estimates are based on a short period. Course availability dates are absent; a course with zero observed transactions may not have been available for the full month. Transaction count has not been validated as enrollment count. The meaning of zero-amount transactions is not documented. The supplied project results do not include a repeated multi-window validation or uncertainty intervals, so forecasts should be treated cautiously.

## 9. Conclusion

This pilot links EduPro’s course, teacher, and transaction data to summarize course activity and compare two forecasting methods. Random Forest had lower MAE and RMSE than a previous-month baseline on the three-month holdout for both transaction count and recorded revenue. The findings support further evaluation, but not high-confidence long-range planning. Better transaction definitions, zero-amount explanations, course availability dates, and a longer history are needed before these forecasts can reliably inform launch or pricing decisions.

## Data source

EduPro Online Platform workbook supplied for this project. Analysis period: 2025. Model metric values are from the project’s Jupyter analysis and forecast comparison tables.
