# Critical Evaluation

## 1. Overall System Performance

As part of my individual contribution to the coursework, I analysed the existing group experimental results and conducted additional Geometry-based testing in the revised Room2 environment. The purpose was to identify the strengths, weaknesses and limitations of the different approaches used in TalkToTheRoom.

The group experimental results showed that DeepSeek achieved an overall accuracy of 87.5%, compared with 50% for the Geometry method. DeepSeek correctly answered 14 out of 16 questions, whereas Geometry correctly answered eight. This represents an improvement of 37.5 percentage points.

Although DeepSeek performed better overall, neither method achieved complete accuracy.

## 2. Question Category Performance

The category-based analysis showed that both methods achieved 100% accuracy in colour, doorway, existence and unanswerable questions within the original group experiment.

However, Geometry struggled with more complex spatial reasoning tasks. It achieved 0% accuracy in counting, proximity and relative positioning. In comparison, DeepSeek achieved 100% in counting and relative positioning and 75% in proximity.

Both methods achieved 66.67% accuracy in questions involving objects located behind the user.

These findings suggest that DeepSeek was more effective at interpreting complex spatial relationships in the tested environment. Geometry appeared more limited by object identification and predefined reasoning rules.

## 3. Response-Time Performance

The DeepSeek method achieved an average recorded request time of 1320.54 milliseconds, with a standard deviation of 107.06 milliseconds. Its recorded response times ranged from 1058.11 to 1475.70 milliseconds.

During my supplementary Geometry experiment, the average response time was 13.16 milliseconds. Although this was considerably shorter, the two measurements came from different experiments and environments.

Geometry response times were not recorded in the original group dataset. Therefore, a direct and controlled comparison of response-time performance cannot be established from the available evidence.

## 4. Supplementary Experimental Findings

I conducted ten additional Geometry-based tests to investigate the system's behaviour when answering different questions about objects and spatial relationships.

Only two questions were answered correctly, resulting in an accuracy of 20% and a failure rate of 80%.

Several questions failed because the system could not identify objects or support the requested question type. These results highlight limitations in object recognition, semantic interpretation and the flexibility of predefined geometric rules.

However, my supplementary experiment used a different set of questions from the original group experiment. Therefore, the lower accuracy should not be interpreted as a direct reduction in system performance.

## 5. Accessibility and Reliability

TalkToTheRoom aims to support visually impaired users by providing information about their surrounding environment. Accurate spatial descriptions are particularly important because incorrect information about furniture, doorways or nearby objects could affect a user's ability to navigate safely.

Although DeepSeek demonstrated stronger reasoning performance, its incorrect and partially correct answers indicate that it should not be treated as a completely reliable navigation system.

The system should clearly communicate uncertainty rather than provide potentially misleading answers when it cannot identify an object or determine its position.

## 6. Experimental Limitations

The original group experiment included only 16 questions and one run per method. My supplementary experiment included ten questions. These relatively small samples limit the generalisability of the findings.

The experiments also focused on a single revised room layout. Performance may differ in unfamiliar environments, more complex rooms or environments containing moving objects.

Furthermore, the absence of Geometry response-time measurements in the original group dataset prevented a controlled latency comparison.

The results should therefore be considered preliminary rather than evidence of reliable performance across all environments.

## 7. Future Improvements

Future development should focus on improving object identification, expanding the range of supported questions and strengthening spatial reasoning capabilities.

A hybrid approach combining geometric information with AI-based reasoning could potentially improve both reliability and flexibility. However, this would require further implementation and evaluation.

Additional experiments should include multiple room layouts, repeated trials, consistent response-time measurements and a larger range of questions. Further accessibility testing involving visually impaired users would also help evaluate the practical usefulness of the system.

## 8. Conclusion

Overall, the experimental analysis demonstrated that DeepSeek achieved higher accuracy than Geometry in the original group experiment, particularly in complex spatial reasoning tasks.

My supplementary testing identified additional limitations in the Geometry method, while the statistical analysis and performance graphs provided a clearer understanding of the system's behaviour.

Although the findings demonstrate the potential of AI-assisted spatial interfaces, further improvements and testing are required before the system can be considered suitable for dependable real-world navigation assistance.