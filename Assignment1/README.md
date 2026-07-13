# Openfabric Software Test Engineer Assignment

## Candidate Information

* Name: Ashwini Dabhade
* Experience: 5+ Years
* Role Applied: Software Test Engineer

## Project Overview

This repository contains my submission for the Openfabric Software Test Engineer assignment.

The submission includes:

* Test scenarios and test cases
* Bug reports
* Automation framework and scripts
* Failure analysis approach
* Stakeholder communication example

## Tech Stack

* Python 3.13
* Playwright
* Pytest

## Project Structure

```text
automation/
├── tests/
├── screenshots/
└── requirements.txt

testcases/
└── Test_Cases.xlsx

bugs/
└── Bug_Report.xlsx

docs/
├── Failure_Analysis.md
└── Stakeholder_Communication.md
```

## How to Execute Automation Tests

Install dependencies:

```bash
pip install -r requirements.txt
playwright install
```

Run tests:

```bash
pytest -v
```

Generate HTML Report:

```bash
pytest --html=report.html --self-contained-html
```

## Challenges Faced

During automation implementation, the public Openfabric URL (`https://openfabric.dev`) was not consistently accessible from my environment and resulted in connection timeout errors during Playwright execution.

The automation framework, test structure, assertions, and reporting were implemented successfully and can be executed once a stable test environment or accessible endpoint is available.

## Deliverables

* Test Cases
* Bug Reports
* Automation Script
* Failure Analysis
* Documentation
