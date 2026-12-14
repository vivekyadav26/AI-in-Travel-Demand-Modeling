# Can a large language model predict mode choice well enough to use in a travel model?

**Last reviewed:** 2026-12-07
**Status:** Draft

## Short answer

Not yet, and the papers so far can't tell us whether it ever will. LLMs beat logit and machine learning models when there are only a handful of labeled trips. With a few hundred trips, MNL and the tabular models catch up, and with a thousand they pull ahead. LLMs get overall mode shares closer than individual choices, and they still predict rare modes such as bike and micromobility poorly. Personas help with shares in some tests and push travel the wrong way in others. What I find most telling is that no paper reports an elasticity, a value of time or a tested response to a change in time or cost. Those are the outputs a forecasting model exists to produce.

## What an agency needs from a mode choice model

Most questions agencies bring to a regional model pass through mode choice. What happens to ridership if transit service gets better? How much does driving drop if parking costs go up? Who would use a mode that doesn't exist yet? Each one asks how choices *change* when time, cost or the set of options changes.

That is why the logit family has lasted fifty years. Random utility theory (McFadden, 1974), applied to travel by Ben-Akiva & Lerman (1985), writes a utility for each mode from time, cost and traveler attributes, with weights estimated from a survey. The weights give elasticities and a value of time. They give predictable responses when a scenario changes time or cost, and constants that can be calibrated to observed shares. The reviews note the costs: substitution patterns restricted by IIA, utilities linear in their parameters, and inputs limited to structured survey variables. Mixed logit and hybrid choice models relaxed some of this without changing the inputs (Train, 2009; Ben-Akiva et al., 2002, cited in Alsaleh & Farooq). Meanwhile survey response rates keep falling, which makes the samples behind these weights less representative (Alsaleh & Farooq).

Machine learning has been tried against logit since the late 1990s (Shmueli et al., 1996; Hensher & Ton, 2000). Random forests, gradient boosting and neural networks often predict better because they learn nonlinear effects, but their internal logic can't be read, which limits them in policy work (Xu & Jiao; Mo et al.). Xu & Jiao point to a limit both approaches share: they only see structured numbers, with no sense of the context of a trip, so neither transfers well to new places or to policies outside the training data. The LLM papers below use several of these models as baselines: random forest, multilayer perceptron, LogitBoost, gradient boosting and TabPFN.

None of the LLM papers answers any of the three agency questions directly. Keep that in mind while reading the results.

## What changes with a language model

![Three cards comparing a logit model, a machine learning classifier and a large language model: what each reads, learns from, gives back and gives up](../assets/synthesis/mode-choice-three-approaches.svg)

*Three ways to predict the same trip. The trip, probabilities and stated reason are illustrative.*

An LLM reads the trip as text. Anything that can be written down can go in, including qualitative context, and the set of available modes can differ from one record to the next without re-specifying the model (Alsaleh & Farooq). Nishida et al. used this to run the same model on datasets with two to four alternatives.

It also arrives knowing something about travel. Pretraining on a very large body of general text is why it can predict with no labeled trips (zero-shot) or a few (few-shot), which neither a logit model nor a classifier can do. Alsaleh & Farooq see this as a route to data-efficient "digital respondents" as survey response rates fall.

Estimation gets replaced by examples. Many approaches put a few past trips and their observed modes into the prompt instead of estimating coefficients, so choosing those examples becomes part of the modeling (Xu & Jiao; Alsaleh & Farooq).

And it explains each prediction in words. That sounds like a way out of the old trade-off between explaining and predicting, but Mo et al. found the explanations can contain reasoning errors and preferences that were never in the input.

What it gives up, compared with logit: there is no utility function and no coefficients, so elasticities, value of time and welfare measures are not available (Nishida et al.). Every prediction costs time and money, and sending personal travel records to an outside service raises privacy questions (Alsaleh & Farooq). Results can change when the provider updates the model. Repeated runs may disagree, and Vosoughkhosravi et al. found low run-to-run consistency in the smaller models they tested.

## How the work has moved

![Timeline: a choice modeling strand from 1974 and a language model strand from 1997 meet in December 2023, when LLMs start predicting mode choice](../assets/synthesis/mode-choice-evolution.svg)

*Two strands meet in December 2023. The choice modeling sources are in Background reading; the LLM papers are listed below.*

The LLM papers fall into three periods.

1. *Can an LLM predict mode at all?* (2023–2024). The first version of Mo et al. gave GPT-3.5 a task description, the traveler's attributes and some domain knowledge, with no training data. Alsaleh & Farooq report that it reached accuracy similar to discrete choice and machine learning models, with occasional logical errors in its explanations. Yang et al. took a more cautious route: a language model only encoded the trip text, and a conventional model made the prediction.
2. *Better context* (2025). Nishida et al. tested examples, traveler attributes and differing choice sets. Liu et al. aligned predictions with the population through personas. Xu & Jiao retrieved similar past trips for each prediction. Alsaleh & Farooq ran open models locally and showed that a fine-tuned 12-billion-parameter model could match or beat the commercial ones, which deals with cost and privacy at once.
3. *Fairer tests* (2026). The published Mo et al. gave every method the same labeled-data budget and learned the prompt from data rather than writing it by hand. Zhang & Xu tested reasoning models with domain prompts. Vosoughkhosravi et al. moved from single choices to whole generated travel diaries.

Over the same three years the models went from GPT-3.5 to reasoning models (o3, o4-mini) and to small open models fine-tuned on one GPU. The research question moved too. Nobody now asks whether an LLM can predict mode. The open questions are how many labeled trips it needs and what context to give it.

## What the evidence says

All figures are from the papers.

### Accuracy depends on how much labeled data there is

Mo et al. ran the cleanest test. Every method got the same 10, 100 or 1,000 labeled trips on three tasks (Swissmetro, London and NHTS). With 10, the best LLM setup won all three. With 100, MNL won on London and NHTS. With 1,000, the conventional and tabular models came out ahead. The LLM's lead was statistically significant against every comparator in only one case: Swissmetro with 10 trips.

The other papers fit this pattern, though each has a catch:

- Xu & Jiao: GPT-4o with retrieved examples reached 0.808 accuracy on four Seattle modes, against 0.736 to 0.747 for MNL, random forest and an MLP. Bike and micromobility stayed poorly predicted, with an F1 around 0.30 even with the best strategy.
- Zhang & Xu: zero-shot o4-mini beat LogitBoost at 200, 500 and 1,000 trips but not at 100. Best accuracies stayed below 0.6, and four of their six "modes" are car body types.
- Nishida et al.: GPT-4 was similar to or better than MNL on most of four datasets. Their MNL used only travel time and cost.
- Alsaleh & Farooq: a fine-tuned 12-billion-parameter open model reached a weighted F1 of 0.6845 on Swissmetro. Earlier studies reported 0.676 for a neural network and 0.639 for MNL on the same data, but Alsaleh & Farooq took those figures from the earlier papers and did not re-run them.

### Shares are easier than individual choices

Without help, LLMs can be far off on shares. Zero-shot GPT-4o overestimated the share choosing the Swissmetro alternative by 31.3% and underestimated car by 34.3% (Liu et al.). Liu et al.'s learned persona embeddings cut the share error (Jensen-Shannon divergence) to 0.021, against 0.483 for MNL, yet individual-level macro F1 was still 0.556. Alsaleh & Farooq's fine-tuned model also matched observed shares closely (divergence 0.000245).

In generated travel diaries, three of four LLMs came close to the observed 95.5% car share without being told who owns a vehicle (Vosoughkhosravi et al.). That may reflect a general belief that Americans drive more than any inference about the person. Simple text personas also pushed the wrong way in places: the models gave parents more trips, while parents in the real diaries traveled less.

### What improves results

The model chosen matters most. In Alsaleh & Farooq it accounted for 70.6% (Swissmetro) and 75.8% (London) of the variance in weighted F1 that the tested factors explained. Prompt style and temperature together accounted for under 2%. GPT-4 beat GPT-3.5 in Nishida et al.

Examples help when they are chosen well. Retrieving similar past trips raised accuracy in Xu & Jiao, and similar examples beat random ones in Alsaleh & Farooq, where example selection accounted for 79.8% of the explained variance on the Mississauga survey. The gains were uneven, though. Retrieval lowered o3's accuracy unless combined with re-ranking (Xu & Jiao). One example lowered o4-mini's accuracy at 1,000 trips (Zhang & Xu). More examples hurt on the two-alternative Netherlands data (Nishida et al.).

Traveler attributes help: adding age, gender and trip purpose improved both GPT models in Nishida et al. Extra domain instructions can backfire. Mode definitions plus a reasoning procedure helped GPT-4o but lowered the reasoning models' accuracy in 5 of 8 cases (Zhang & Xu).

Fine-tuning a small open model is practical. Alsaleh & Farooq fine-tuned Gemma 3 12B on a single 12 GB GPU, and on Swissmetro it beat every untuned model they ran.

### Transfer is the clearest advantage

Without retraining, Xu & Jiao's LLMs scored above 0.80 on Tacoma trips and up to 0.896 on urban NHTS trips, while the conventional models fell below 0.41 and 0.37. In Nishida et al., GPT-4 was stable across datasets while MNL accuracy swung with the dataset it was estimated on.

## Before trusting the numbers

Swissmetro appears in four of the eight papers and the London Passenger Mode Choice data in three. Both are public and may be in the models' training data. Mo et al.'s check, where GPT-4o-mini switched to a clearly dominant alternative 87.9% of the time, partly addresses memorization. The other papers don't test it.

The papers can't be lined up against each other. Each uses different modes, different metrics (accuracy, weighted or macro F1, share divergence) and different sample sizes, and some take their baselines from other papers.

Closed models change underneath the results, and the choice of model explains most of the variance. Open models run locally avoid that, but they need fine-tuning to compete.

The closest any paper comes to policy sensitivity is that dominance check, and a forecasting model needs graded responses, not a switch. A useful next study would put an LLM against a fully specified logit model with level-of-service variables on the same data, change time or cost by realistic amounts, and compare the shifts in share with the logit's elasticities.

## Where I'd use it now

*My take.*

In a survey with few trips for a new mode or a small market segment, an LLM with retrieved examples can give a first-cut prediction, or a benchmark to check a logit model against.

When a model has to be applied to a region without its own survey, the transfer results in Xu & Jiao and Nishida et al. are the strongest case in this literature.

LLM shares can serve as a sanity check on a model's base-year shares. I wouldn't use them as calibration targets.

I wouldn't put one in place of the mode choice step of an ABM. Nishida et al. report about 0.75 seconds per prediction, so a million tours would take around 200 hours of sequential calls. Value of time and welfare measures can't be derived from it (Nishida et al.). And the written reasons, the part that looks most like an advantage, can contain errors and preferences that were never in the input (Mo et al.).

## Papers drawn on

- [Benchmarking Retrieval-Augmented Generation Strategies for Large Language Model-Based Travel Mode Choice Prediction (Xu & Jiao, 2027)](../papers/04-travel-choice-modeling.md#benchmarking-retrieval-augmented-generation-strategies-for-large-language-model-based-travel-mode-choice-prediction-xu--jiao-2027)
- [Large language models for travel behavior prediction (Mo et al., 2026)](../papers/04-travel-choice-modeling.md#large-language-models-for-travel-behavior-prediction-mo-et-al-2026)
- [Aligning LLM with Humans for Travel Choices: A Persona-Based Embedding Learning Approach (Liu et al., 2026)](../papers/04-travel-choice-modeling.md#aligning-llm-with-humans-for-travel-choices-a-persona-based-embedding-learning-approach-liu-et-al-2026)
- [TransMode-LLM: Feature-Informed Natural Language Modeling with Domain-Enhanced Prompting for Travel Behavior Modeling (Zhang & Xu, 2026)](../papers/04-travel-choice-modeling.md#transmode-llm-feature-informed-natural-language-modeling-with-domain-enhanced-prompting-for-travel-behavior-modeling-zhang--xu-2026)
- [Large Language Models Predict Transportation Mode Choice Behavior for a Variety of Alternative Sets (Nishida et al., 2025)](../papers/04-travel-choice-modeling.md#large-language-models-predict-transportation-mode-choice-behavior-for-a-variety-of-alternative-sets-nishida-et-al-2025)
- [Towards Locally Deployable Fine-Tuned Causal Large Language Models for Mode Choice Behaviour (Alsaleh & Farooq, 2025)](../papers/04-travel-choice-modeling.md#towards-locally-deployable-fine-tuned-causal-large-language-models-for-mode-choice-behaviour-alsaleh--farooq-2025)
- [Applying masked language model for transport mode choice behavior prediction (Yang et al., 2024)](../papers/04-travel-choice-modeling.md#applying-masked-language-model-for-transport-mode-choice-behavior-prediction-yang-et-al-2024)
- [From Personas to Travel Diaries (Vosoughkhosravi et al., 2026)](../papers/03-activity-trip-tour-simulation.md#from-personas-to-travel-diaries-evaluating-llm-agents-for-travel-behavior-and-mode-choice-simulation-vosoughkhosravi-et-al-2026)

## Background reading (not in the index)

These works are cited by the papers above, and this note relies on the papers' summaries of them. Ben-Akiva et al. (2002) is cited in Alsaleh & Farooq.

- Ben-Akiva, M., & Lerman, S. R. (1985). *Discrete choice analysis: Theory and application to travel demand*. MIT Press.
- Hensher, D. A., & Ton, T. T. (2000). A comparison of the predictive potential of artificial neural networks and nested logit models for commuter mode choice. *Transportation Research Part E: Logistics and Transportation Review*, *36*(3), 155–172.
- McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. In P. Zarembka (Ed.), *Frontiers in econometrics* (pp. 105–142). Academic Press.
- Shmueli, D., Salomon, I., & Shefer, D. (1996). Neural network analysis of travel behavior: Evaluating tools for prediction. *Transportation Research Part C: Emerging Technologies*, *4*(3), 151–166.
- Train, K. E. (2009). *Discrete choice methods with simulation* (2nd ed.). Cambridge University Press.
