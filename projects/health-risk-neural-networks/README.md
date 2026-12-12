# Neural networks for health risk classification

**Who might a clinic miss when planning follow-up calls?**

A *tier* is a health risk level. This course dataset uses **Tier 0** (lowest), **Tier 1** (low to moderate), **Tier 2** (moderate to high) and **Tier 3** (highest).

Suppose a clinic wants to call everyone in Tiers 2 and 3. Using the model alone would **miss 24 of the 66 test cases** in those groups and include 16 from the lower tiers.

The **84 records** the model labelled Tier 1 included **23 of the 24 missed cases**. A manager could use the average time per review to estimate how many staff hours it would take to check those records.

## Model results

I tested four neural network architectures. The selected model predicted the exact tier for **206 of 300 test cases (68.7%)**. It correctly identified 85.9% of Tier 0 cases but only 40.5% of Tier 2 cases.

[Read the one-page brief](health-risk-brief.pdf) · [Explore the notebook](health_risk_tiers.ipynb) · [Review the Python code](reproduce.py)

![Recall on the test set. The model identified 134 of 156 Tier 0 cases, 42 of 78 Tier 1 cases, 17 of 42 Tier 2 cases and 13 of 24 Tier 3 cases.](assets/recall.png)

## Where the model struggled

The most useful finding came from the direction of the errors. The model assigned **19 of 42 actual Tier 2 cases to Tier 1**. That was more than the 17 it correctly identified. Five went to Tier 3 and one to Tier 0.

An always-Tier-0 classifier would have scored 52.0% accuracy on the same split. The network improved on that by **16.7 percentage points**, but still missed 11 of the 24 examples in the highest tier. With so few examples, one additional correct prediction changes that tier’s recall by 4.2 percentage points.

![Test confusion matrix with actual tiers in rows and predictions in columns. The largest error group within Tier 2 was Tier 1.](assets/confusion.png)

## Choosing the network

I used a stratified split with 900 training, 300 validation and 300 test examples. I fitted the scaler on the training set and compared four multilayer perceptrons with the same 18 inputs, ReLU activation, Adam optimizer and 200-iteration limit. **Macro F1** gives equal weight to the F1 score of every tier, even when one class dominates the sample.

| Hidden units | Training accuracy | Validation accuracy | Validation macro F1 |
| --- | ---: | ---: | ---: |
| 16 | 76.2% | 67.3% | 0.604 |
| 32 | 79.6% | 68.0% | 0.609 |
| 32 then 16 | 88.9% | 66.0% | 0.592 |
| **64** | **86.1%** | **69.7%** | **0.662** |

The 64-unit model led on validation macro F1. I evaluated that model on the held-out test set, where macro F1 was **0.597**. The closeness of validation and test accuracy obscured a larger drop in macro F1.

In a separate experiment, early stopping reduced the 16-unit model’s training-to-validation accuracy gap from 8.9 to 2.2 percentage points. Validation macro F1 fell from 0.604 to 0.536. The early-stopping fit set aside 20% of the training examples internally, leaving fewer observations for weight updates.

## Limits and next experiment

All four standard fits reached the iteration limit with convergence warnings. This comparison used one split and one seed. I would next compare class weighting and a simple linear baseline across repeated development splits, tracking how often the model confuses Tiers 1 and 2. Any revised model would need a fresh holdout.

This was an academic classification exercise. I did not assess probability calibration or validate the model for clinical use.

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

I prepared the data, trained and compared the models, and analysed the errors. This portfolio edition adapts my coursework for public review. It adds a majority-class comparison, explicit model selection in code and a reproducibility check. The original report rounded test accuracy to 0.69 and macro F1 to 0.60. The figures here use the underlying counts. The course dataset and individual records are excluded.
