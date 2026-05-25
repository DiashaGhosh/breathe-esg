# MODEL.md — Data Model Design

## Overview
This system ingests ESG (Environmental, Social, Governance) data from multiple enterprise sources (SAP, Utility systems, and Corporate Travel platforms), normalizes it, and prepares it for analyst review before audit approval.

---

## Core Design Goals
- Handle multiple heterogeneous data sources
- Normalize all inputs into a unified emissions schema
- Maintain traceability from raw input → final record
- Provide analyst review and approval workflow
- Support multi-tenant architecture (multiple companies)

---

## Data Models

### 1. Organization
Represents a client company.

Fields:
- id
- name

Purpose:
Used for multi-tenant isolation (each company’s data is separated).

---

### 2. DataSource
Represents a batch of incoming data from a system.

Fields:
- organization (FK)
- source_type (SAP / UTILITY / TRAVEL)
- uploaded_at

Purpose:
Tracks where and when data came from.

---

### 3. EmissionRecord
Main normalized emissions table.

Fields:
- organization
- source
- activity_type
- category (Scope 1 / 2 / 3)
- quantity
- unit
- emissions_kg_co2e
- status (PENDING / APPROVED / FLAGGED / LOCKED)
- suspicious_reason
- created_at

Purpose:
This is the final dataset used for reporting and audit.

---

## Audit System

### AuditLog
Tracks changes made by analysts.

Fields:
- emission_record
- action
- old_status
- new_status
- timestamp

Purpose:
Ensures full traceability for compliance.

---

## Normalization Strategy
All raw data is converted into:
- activity_type
- quantity + unit
- emissions_kg_co2e

This allows comparison across different sources.

---

## Scope Mapping
- Travel → Scope 3
- Electricity (future) → Scope 2
- Fuel (future SAP) → Scope 1

---

## Design Assumptions
- Each ingestion creates a new DataSource entry
- Analysts manually approve records
- Emission factors are simplified for prototype

---

## Limitations
- No real SAP integration
- No PDF parsing for utilities
- No ML-based anomaly detection
- No authentication layer