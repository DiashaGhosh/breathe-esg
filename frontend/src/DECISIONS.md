# DECISIONS.md

## 1. Why Travel Data is Mocked
Real corporate travel APIs like Concur/Navan require enterprise OAuth access, credentials, and paid accounts. Since this is a prototype, I simulated realistic travel records using airport-to-airport distance data.

This allows demonstration of ingestion, normalization, and review workflow without external dependencies.

---

## 2. Why Django + React Stack
- Django: Fast backend development with strong ORM support
- Django REST Framework: Simple API creation
- React: Interactive analyst dashboard UI

This combination allows rapid full-stack prototyping.

---

## 3. Why SQLite Database
SQLite was used because:
- zero configuration required
- fast for prototyping
- sufficient for demo-level data

In production, this would be replaced with PostgreSQL.

---

## 4. Scope Reduction Decisions
To focus on core system logic, I did NOT implement:
- SAP IDoc/OData parsing
- PDF extraction for utility bills
- authentication system (login/roles)
- background processing queues

These were excluded due to time constraints and prototype scope.

---

## 5. Emission Calculation Approach
Flight emissions are calculated using a simplified constant factor:
- 0.09 kg CO2e per km

This is a placeholder for real emission factor datasets.

---

## 6. Data Quality Handling Strategy
Instead of building ML-based anomaly detection, I implemented:
- manual "PENDING / APPROVED / FLAGGED" workflow
- analyst-driven review system

This ensures transparency and control.

---

## 7. Assumptions
- Each API ingestion creates a new DataSource batch
- Distance data is available for travel records
- Analysts manually validate records before audit lock

---

## 8. Key Tradeoff
Simplicity was prioritized over production-level complexity to ensure a working end-to-end system within limited time.