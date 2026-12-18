# Section (c) – Experimental Results

## 1. Overview

For this part of the coursework, I analysed the existing group experimental results and carried out additional tests using the Geometry method. The main purpose was to understand how well the system answered different questions about objects and their surroundings.

I used Python, Pandas and Matplotlib to process the collected data and create seven graphs. These helped me understand the results more clearly and identify areas where the system performed well or struggled.

## 2. Group Experimental Results

The group experiment compared Geometry and DeepSeek using 16 questions in the revised Room2 environment. The results are shown in the table below.

| Performance metric | Geometry | DeepSeek |
|---|---:|---:|
| Total questions | 16 | 16 |
| Correct answers | 8 | 14 |
| Partially correct answers | 1 | 1 |
| Incorrect answers | 7 | 1 |
| Accuracy | 50.00% | 87.50% |
| Failure rate | 43.75% | 6.25% |

From the results, it is clear that DeepSeek performed better than Geometry in this experiment. DeepSeek correctly answered 14 out of 16 questions, while Geometry correctly answered only eight. There was a difference of 37.5 percentage points in their overall accuracy.

![Group accuracy comparison](graphs/group_accuracy_comparison.png)

*Figure 1: Overall accuracy comparison between Geometry and DeepSeek.*

![Group answer distribution](graphs/group_answer_distribution.png)

*Figure 2: Distribution of correct, partially correct and incorrect answers.*

## 3. Performance Across Different Question Categories

I also analysed the results based on question categories to understand which types of questions were more difficult for each method.

| Question category | Geometry | DeepSeek |
|---|---:|---:|
| Behind | 66.67% | 66.67% |
| Colour | 100% | 100% |
| Counting | 0% | 100% |
| Doorway | 100% | 100% |
| Existence | 100% | 100% |
| Proximity | 0% | 75% |
| Relative position | 0% | 100% |
| Unanswerable | 100% | 100% |

Both methods performed well when answering questions about colours, doorways and the existence of objects in the group experiment. However, the results were quite different when the questions involved counting, proximity and relative positioning.

Geometry failed to answer the questions correctly in these three categories, whereas DeepSeek performed much better. This suggests that Geometry has limitations when dealing with more complex spatial questions.

![Category accuracy](graphs/group_category_accuracy.png)

*Figure 3: Accuracy of both methods across different question categories.*

## 4. DeepSeek Response-Time Analysis

Apart from accuracy, I also wanted to understand how long the system took to respond. I analysed the recorded DeepSeek response times from the existing group experimental data.

| Statistical measurement | Response time |
|---|---:|
| Mean | 1320.54 ms |
| Median | 1334.80 ms |
| Minimum | 1058.11 ms |
| Maximum | 1475.70 ms |
| Standard deviation | 107.06 ms |

On average, DeepSeek took around 1.32 seconds to respond. The difference between the fastest and slowest responses was relatively small, showing that its response times were reasonably consistent during the experiment.

![DeepSeek response times](graphs/group_deepseek_response_times.png)

*Figure 4: Recorded DeepSeek response times.*

Unfortunately, Geometry response times were not recorded in the original group dataset, so it was not possible to make a fair comparison between the response times of both methods.

## 5. My Individual Experimental Results

As part of my individual contribution, I carried out ten additional tests using the Geometry method in the existing Room2 environment. I asked different questions about object colours, shapes, existence and spatial relationships.

I recorded the expected answers, actual responses, response times and whether each test passed or failed.

| Performance metric | Result |
|---|---:|
| Total tests | 10 |
| Passed | 2 |
| Failed | 8 |
| Accuracy | 20% |
| Failure rate | 80% |
| Mean response time | 13.16 ms |
| Median response time | 10.20 ms |
| Minimum response time | 6.90 ms |
| Maximum response time | 36.50 ms |
| Standard deviation | 8.69 ms |

Out of the ten tests, only two were successful. The system correctly identified the colour of the rug and answered the question about whether the doorway was clear. However, it struggled to identify several other objects and understand questions involving spatial relationships.

![Personal accuracy](graphs/personal_accuracy.png)

*Figure 5: Accuracy of my individual Geometry tests.*

![Personal answer distribution](graphs/personal_accuracy_distribution.png)

*Figure 6: Number of passed and failed tests.*

![Personal response times](graphs/personal_response_times.png)

*Figure 7: Response times recorded during my individual testing.*

One interesting finding was that Geometry responded very quickly, even when its answers were incorrect. This helped me understand that a faster response does not necessarily mean a better or more reliable system.

## 6. Summary of Results

Overall, the group results showed that DeepSeek was more successful at answering spatial questions than Geometry. My additional testing also helped identify further limitations in the Geometry method, particularly in object identification and question interpretation.

However, my individual experiments used different questions from the original group experiment. Therefore, the results should be considered separately rather than used as a direct performance comparison.

For a system designed to assist visually impaired users, both accuracy and response time are important. Providing incorrect information about the surrounding environment could cause confusion or create safety concerns.

Through this part of the coursework, I was able to identify several strengths and weaknesses of the system using experimental testing, statistical analysis and visualisation. These findings provide a useful starting point for improving the system in the future.