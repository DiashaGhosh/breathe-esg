# SOURCES.md

## SAP Data Understanding
Research shows SAP data is typically exported via:
- IDoc formats
- OData APIs
- Flat CSV exports

Common challenges:
- inconsistent unit formats
- localized column headers
- plant-level coding systems requiring mapping

For this prototype, SAP ingestion was abstracted.

---

## Utility Data Research
Real-world electricity data usually comes from:
- utility portal CSV downloads
- PDF billing statements
- smart meter APIs

Includes:
- kWh consumption
- billing period
- tariff structures

This project used simplified structured representations.

---

## Corporate Travel Systems Research
Platforms studied:
- Concur
- Navan

Typical fields:
- origin and destination airports
- travel class
- distance (sometimes missing)

In this project, distance-based mock data was used for simplicity.

---

## Emission Modeling Assumption
A fixed emission factor was used:
- 0.09 kg CO2e per km (flight travel)

This is a simplified approximation for demonstration purposes.

---

## What Would Break in Real Deployment
- missing distance data in travel APIs
- inconsistent SAP unit mappings
- PDF extraction errors in utility bills
- duplicate ingestion without deduplication layer