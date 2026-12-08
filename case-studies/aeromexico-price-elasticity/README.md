# Aeroméxico: Price Elasticity & Revenue Risk

**EViews · Econometric modelling · Demand analysis · Price elasticity · Commercial planning**

How do prices, economic activity and competitive capacity relate to airline demand, and what do those relationships imply for pricing and revenue assumptions?

This professional case presents my econometric analysis and communication of demand and revenue risk at Aeroméxico. I developed the analysis and presentation to connect model results with practical commercial and planning questions.

## Business problem

Airline demand depends on more than the fare alone. Economic activity, competing capacity, seasonality and structural market changes can alter traffic and pricing conditions. The work examined those relationships and used them to challenge demand, yield and revenue assumptions.

The original presentation is dated **January 2008**. The figures and scenarios are read in that historical setting.

## Analytical approach

The original work used **EViews and least-squares econometric estimation**, with logarithmic demand equations to interpret elasticities.

| Element | Role in the analysis |
| --- | --- |
| Revenue passenger kilometres, or RPKs | Measure of passenger traffic and the dependent variable |
| Real yield/pricing measure | Pricing relationship, using constant-price measures in the methodology |
| Economic activity, including IGAE | Macroeconomic demand driver |
| Competition and offered capacity | Market conditions affecting traffic and yield |
| Easter, summer and December controls | Seasonal variation |
| Structural-change and exceptional-event controls | Changes associated with low-cost-carrier entry and events such as Hurricane Wilma |

![Original methodology for modelling airline demand in EViews](assets/01-methodology.jpg)

<details>
<summary>View the original logarithmic demand specification and explanatory variables</summary>

![Original demand equation and variable framework](assets/02-demand-specification.jpg)

</details>

## Translating model results into business language

The presentation's system-equation discussion reports an economic-activity elasticity of approximately **0.7**. In business terms, a 1% change in economic activity is associated with roughly a 0.7% change in RPK demand, holding the other model factors constant.

It also describes a **negative, inelastic price relationship**. That gives commercial teams a way to discuss how a pricing change can affect demand and revenue, alongside competition, capacity and the conditions of each market.

### Price elasticity in plain language

Price elasticity describes how strongly demand responds to a fare change. We compare its **absolute value, |ε|, with 1**, since the usual price-demand relationship is negative.

- **Inelastic demand: |ε| < 1.** Passenger volume responds less than proportionally to a fare change. When fares rise, the additional revenue per passenger outweighs the smaller loss of passenger volume, so revenue tends to increase. A fare reduction tends to reduce revenue.
- **Elastic demand: |ε| > 1.** Passenger volume responds more than proportionally. A fare increase tends to reduce revenue; a fare reduction can attract enough additional passengers to increase it.
- **Unit-elastic demand: |ε| = 1.** The price and volume effects balance at the margin.

**Simple example:** 1,000 passengers paying 100 monetary units generate 100,000 in revenue. If the fare rises 10% to 110 and volume falls 3% to 970 passengers, revenue becomes **106,700: an increase of 6.7%**. These are illustrative numbers, not historical Aeroméxico results.

These relationships apply locally, with other demand drivers held constant. The example uses **revenue = average fare × passengers**; the case's corresponding identity is **passenger revenue = yield × RPKs**.

**Finding an optimal fare:** in the standard unconstrained model, an interior revenue maximum occurs at **unit elasticity, |ε| = 1**. Applying this requires understanding how elasticity changes across prices and considering capacity, customer segments and competition.

Conceptual references: [OpenStax, Elasticity and Pricing](https://openstax.org/books/principles-economics-3e/pages/5-3-elasticity-and-pricing) · [University of Nebraska–Lincoln, Elasticity of Demand](https://mathbooks.unl.edu/AppliedCalculus/sec-3-8-elasticity-of-demand.html).

![Historical EViews system-equation output and presentation interpretation](assets/03-model-output.jpg)

The source contains both a yield coefficient and a structural-change term. The portfolio preserves that output and explains the direction and business meaning of the relationship; a definitive combined price elasticity would require the original workfile and variable construction.

## Demand trends and revenue planning

The presentation examines system, domestic and international RPK trends and their relationship with economic activity. That context helps distinguish a pricing response from broader changes in the market and network.

![Historical domestic and international demand trends](assets/04-demand-trends.jpg)

For planning, the key connection is that passenger revenue depends on both **traffic and yield**. Capacity expansion can support traffic while putting pressure on pricing. A stronger traffic assumption therefore needs to be considered together with the yield assumption and the economic scenario.

<details>
<summary>View the original capacity, demand and yield discussion</summary>

![Historical capacity, demand and yield assumptions](assets/05-planning-implications.jpg)

</details>

The archived planning discussion presents conditional scenarios for 2008. It provides evidence of forecasting and risk communication rather than a measure of subsequently realized performance.

## My contribution

I connected economic and market drivers with commercial questions, developed the analytical work and translated the findings into a presentation for business decision-makers. The case demonstrates the link between a quantitative model, its assumptions and a practical discussion about prices, demand, capacity and revenue risk.

**Skills demonstrated:** econometric modelling, elasticity interpretation, demand analysis, scenario planning, revenue management and communication of complex analysis in business language.

The archive includes presentation evidence. Raw datasets and EViews workfiles were not supplied for this portfolio edition, so no fresh model fit or out-of-sample validation is claimed. [Evidence notes](docs/evidence-notes.md) explain the sample descriptions and coefficient context in the original material.

[Download the selected original slides](reports/aeromexico-elasticity-selected-slides.pdf) · [All professional cases](../README.md)
