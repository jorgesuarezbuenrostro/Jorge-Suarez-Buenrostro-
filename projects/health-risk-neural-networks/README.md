# Neural networks for health risk classification

**Who might a clinic miss when planning follow-up calls?**

At a checkup, a nurse might take your blood pressure and ask how much you sleep. These are two examples of **predictors**, the information a model uses to make a prediction. I used 18 inputs, including age, cholesterol levels and physical activity, to estimate each person’s **tier**, or health risk level.

The course dataset has four levels, from **Tier 0** (lowest risk) through **Tier 1** (low to moderate) and **Tier 2** (moderate to high) to **Tier 3** (highest).

> **Research question**
>
> How often does a neural network correctly identify each health risk level when more than half of the cases are in the lowest-risk group?

Imagine a clinic plans to call people in Tiers 2 and 3. Two fictional patients illustrate how a single step between tiers could change what happens next.

- **Maya could miss a call she needs.** Her record says Tier 2, but the model puts her in Tier 1. Her name stays off the list, so a health concern could go unnoticed for longer.
- **Ben could get a call he doesn’t need.** His record says Tier 1, but the model puts him in Tier 2. A nurse might spend time following up with him while someone else waits.

## What the call list would look like

I applied that rule to the [300 test cases](results/test_confusion.csv). Of the 66 cases in the two higher tiers, **42 would be on the list and 24 would be missing**. The list would also include 16 cases from the lower tiers, for a total of 58 calls.

The model placed **23 of the 24 missed cases** in Tier 1. Checking all 84 records it labelled Tier 1 would give staff a chance to spot those cases. A manager could multiply 84 by the average time per review to estimate the extra work.

This is a planning example using course data. The study did not measure actual calls, delays in care or patient outcomes.

## Model results

I tested four neural network architectures. The selected model predicted the exact tier for **206 of 300 test cases (68.7%)**. It correctly identified 85.9% of Tier 0 cases but only 40.5% of Tier 2 cases.

[Read the one-page brief](health-risk-brief.pdf) · [Explore the notebook](health_risk_tiers.ipynb) · [Review the Python code](reproduce.py)

![Recall on the test set. The model identified 134 of 156 Tier 0 cases, 42 of 78 Tier 1 cases, 17 of 42 Tier 2 cases and 13 of 24 Tier 3 cases.](assets/recall.png)

## Where the model struggled

The most useful finding came from the direction of the errors. The model assigned **19 of 42 actual Tier 2 cases to Tier 1**. That was more than the 17 it correctly identified. Five went to Tier 3 and one to Tier 0.

An always-Tier-0 classifier would have scored 52.0% accuracy on the same split. The network improved on that by **16.7 percentage points**, but assigned the wrong tier to 11 of the 24 Tier 3 cases. Seven of those 11 went to Tier 2 and would still be on the call list. The other four went to Tier 1 and would be left out. With so few examples, one additional correct prediction changes Tier 3 recall by 4.2 percentage points.

![Test confusion matrix with actual tiers in rows and predictions in columns. The largest error group within Tier 2 was Tier 1.](assets/confusion.png)

## Choosing the network

I used a stratified split with 900 training, 300 validation and 300 test examples. I fitted the scaler on the training set and compared four multilayer perceptrons with the same 18 inputs, ReLU activation, Adam optimizer and 200-iteration limit. **Macro F1** gives equal weight to the F1 score of every tier, even when one class dominates the sample.

| Hidden units | Training accuracy | Validation accuracy | Validation macro F1 |
| --- | ---: | ---: | ---: |
| 16 | 76.2% | 67.3% | 0.604 |
| 32 | 79.6% | 68.0% | 0.609 |
| 32 then 16 | 88.9% | 66.0% | 0.592 |
| **64** | **86.1%** | **69.7%** | **0.662** |

The 64-unit model led on validation macro F1. I evaluated that model on the held-out test set, where macro F1 was **0.597**. Accuracy fell by just one percentage point from validation to test, while macro F1 fell from 0.662 to 0.597.

In a separate experiment, early stopping reduced the 16-unit model’s training-to-validation accuracy gap from 8.9 to 2.2 percentage points. Validation macro F1 fell from 0.604 to 0.536. The early-stopping fit set aside 20% of the training examples internally, leaving fewer observations for weight updates.

## What I learned

The model was best at recognising the largest group, people in the lowest risk tier. Its overall score hid a more practical question. **Would a mistake change who gets a call?** A person moved from Tier 3 to Tier 2 stays on the list. A person moved from Tier 2 to Tier 1 drops off it. Both count as one error, but only the second could delay that call.

I would use a model like this to flag records for review. **The care team should make the final decision about follow-up**, including for people the model leaves off the list.

## Limits and next experiment

All four standard fits reached the iteration limit with convergence warnings. This comparison used one split and one seed. I would next compare class weighting and a simple linear baseline across repeated development splits, tracking how often the model confuses Tiers 1 and 2. Any revised model would need a fresh holdout.

The overall scores were similar on validation and test data, but the model was less reliable for the smaller groups. I did not check whether its confidence matched how often it was right (probability calibration). This academic model has not been validated for clinical use.

## Reproduce the results

From this folder, run the following with Python 3 to calculate accuracy, macro F1 and recall directly from the [test counts](results/test_confusion.csv). This step uses only the standard library.

```bash
python reproduce.py
```

To explore the charts, install the [tested packages](requirements.txt) in a Python 3.12 environment and open [the notebook](health_risk_tiers.ipynb) in Jupyter. Its default path uses aggregate results only.

```bash
python -m pip install -r requirements.txt
```

If you have authorised access to the original course CSV, keep it outside the repository. Use the original row and column order. The optional command below refits the models, checks the [validation results](results/validation.csv), selects by validation macro F1 and verifies all 16 test counts.

```bash
python reproduce.py --data /path/to/Health_Risk_Tiers.csv
```

## Project background

**Jorge Suárez** · Individual Machine Learning project · Master of Data Analytics · University of Niagara Falls Canada · March 2026

I prepared the data, trained and compared the models, and analysed the errors. This portfolio edition adapts my coursework for public review. It adds the follow-up example, a majority-class comparison, explicit model selection in code and a reproducibility check. The original report rounded test accuracy to 0.69 and macro F1 to 0.60. The figures here use the underlying counts. The course dataset and individual records are excluded.
