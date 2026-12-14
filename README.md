# AI-in-Travel-Demand-Modeling

![Indexed papers by stage of the travel demand modeling workflow, one square per paper, colored by method and marked by publication status](assets/banner-index.svg)

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)
[![Papers](https://img.shields.io/badge/papers-70-blue.svg)](papers/README.md)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](contributing.md)

This repository is a practitioner-oriented guide on how AI can be used in travel demand modeling. 

There are two main purposes of this repository:

1. **Track the papers.** The [paper index](papers/README.md) groups verified papers by stage of the modeling workflow (listed below), with the AI method recorded as a tag on each entry. Each entry gives a short summary about the paper and what a modeler could reuse. 

2. **Connect the ideas.** The [synthesis notes](synthesis/) draw on several papers to answer a practical question. They show where a combined approach could fit in a real modeling workflow. 

## Paper Index

The [paper index](papers/README.md) is organized by stage of the travel demand modeling workflow:

1. [Travel Data Processing and OD Estimation](papers/01-data-processing-od-estimation.md)
2. [Population Synthesis](papers/02-population-synthesis.md)
3. [Activity, Trip, and Tour Simulation](papers/03-activity-trip-tour-simulation.md)
4. [Travel Choice Modeling](papers/04-travel-choice-modeling.md)
5. [Route Choice and Network Assignment](papers/05-route-choice-assignment.md)
6. [Model Development, Calibration, and Validation](papers/06-model-development-calibration.md)
7. [Model Integration, Forecasting, and Scenario Analysis](papers/07-integration-forecasting-scenarios.md)
8. [Reviews, Benchmarks, and Datasets](papers/08-reviews-benchmarks-datasets.md)

## Contributing
New papers, corrections, and synthesis notes are welcome. See [CONTRIBUTING.md](contributing.md) for

- templates for paper entries and synthesis notes;
- how to verify a source;
- how to handle preprint and published versions of the same paper;
- how to link a new paper to existing synthesis notes.

## Scope

**In scope**
- Papers that apply ML, deep learning or LLMs at any stage of a travel demand model (trip-bases, tour-based, activity-based, commercial vehicle models, etc.).
- Journal articles, conference papers, preprints, technical reports and theses.
- Work on any part of the demand modeling process: data, model components, calibration, forecasting and scenario analysis.
- Reviews, benchmarks and datasets that matter to this work.

**Out of scope**
- Studies with no AI or ML component (for example, a classic logit model on its own).
- Short-term operational forecasting (for example, next-hour ridership) unless it feeds planning or demand models.
- Pure traffic operations and control (signal timing, incident detection) with no demand component.
- Vehicle-level automation (perception, driving policy).
- Blog posts, slide decks and vendor marketing material with no method or evidence.


## Inspiration

The format is inspired by [Awesome-LLM](https://github.com/Hannibal046/Awesome-LLM): a browsable index with a simple contribution process.