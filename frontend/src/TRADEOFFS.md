# TRADEOFFS.md

## 1. No Real SAP Integration
Instead of implementing SAP IDoc/OData parsing, I used a simplified mocked ingestion approach.

Tradeoff:
- Less realistic enterprise integration
- But allows focus on normalization + review workflow

---

## 2. No PDF Parsing for Utility Bills
Utility data ingestion from PDFs/portals was not implemented.

Tradeoff:
- No unstructured data handling
- But avoids OCR complexity and keeps prototype stable

---

## 3. No Authentication System
The application has no login or role-based access control.

Tradeoff:
- Not production secure
- But simplifies demo flow and focuses on core functionality

---

## 4. No Background Processing
All ingestion is synchronous via API calls.

Tradeoff:
- Not scalable for large datasets
- But easier to build and demonstrate in prototype

---

## 5. No Advanced Emission Factor Engine
Used a fixed emission factor for flight travel instead of dynamic datasets.

Tradeoff:
- Less accurate ESG modeling
- But ensures consistent and explainable results

---

## 6. No Data Deduplication Layer
Repeated uploads may create duplicate records.

Tradeoff:
- Reduced data integrity handling
- But acceptable for controlled demo environment