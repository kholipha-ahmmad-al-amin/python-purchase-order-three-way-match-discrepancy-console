# Python Purchase Order Three Way Match Discrepancy Console

## The Problem

Procurement teams lose control when purchase orders, received quantities, and supplier invoices are reviewed in separate systems. Small quantity or amount variances then become expensive reconciliation work.

## The Solution

This Python domain service keeps purchase order commitments, receipts, and invoices together and returns a deterministic MATCHED or DISCREPANCY decision for every order. It rejects duplicate orders and invalid transaction values before they reach finance review.

## Live Demo & Tech Stack

| Layer | Technologies |
|---|---|
| Domain | Python 3.11 dataclasses and type hints |
| Workflow | Purchase order, receipt, invoice, match result |
| Runtime | Python standard library HTTP server for LAN smoke access |
| Quality | unittest and GitHub Actions |

## Local Setup & Run Instructions

```bash
python3 -m unittest -v
./start-lan.sh
```

The LAN preview binds to `0.0.0.0:8980`. The domain module is directly importable for integration into purchasing or finance services.

## System Documentation (Mermaid.js)

### System Architecture Diagram
```mermaid
flowchart LR
 Buyer[Buyer] --> API[Match service]
 API --> PO[(Purchase orders)]
 API --> GRN[(Goods receipts)]
 API --> AP[(Supplier invoices)]
 API --> Result[Reconciliation decision]
```

### Entity-Relationship Diagram (ERD)
```mermaid
erDiagram
 PURCHASE_ORDER ||--o{ RECEIPT : has
 PURCHASE_ORDER ||--o{ INVOICE : receives
 PURCHASE_ORDER { string id int ordered_qty float unit_price }
 RECEIPT { int id string purchase_order_id int received_qty }
 INVOICE { int id string purchase_order_id int invoiced_qty float total }
```

### Data Flow Diagram
```mermaid
flowchart TB
 PO[Purchase order] --> Store[Order store]
 Receipt[Receipt quantity] --> Store
 Invoice[Invoice quantity and amount] --> Store
 Store --> Compare[Three way comparator]
 Compare --> Decision[Matched or discrepancy]
```

### Use Case Diagram
```mermaid
flowchart LR
 Buyer((Buyer)) --> Create[Create purchase order]
 Warehouse((Warehouse)) --> Receive[Record receipt]
 AP((Accounts payable)) --> Record[Record invoice]
 Auditor((Auditor)) --> Review[Review discrepancy]
 Create --> Console[Match console]
 Receive --> Console
 Record --> Console
 Review --> Console
```

### Sequence Diagram for the Core User Interaction Loop
```mermaid
sequenceDiagram
 participant B as Buyer
 participant M as Match service
 participant W as Warehouse
 participant A as Accounts payable
 B->>M: Create purchase order
 W->>M: Record received quantity
 A->>M: Record invoice
 M->>M: Compare order receipt invoice
 M-->>A: Return match decision
```

## Owner

Created and maintained by Kholipha Ahmmad Al-Amin.

Software Engineer and AI Specialist.

Founder and CEO of EquiSaaS BD.

Principal Consultant at AR IT Consultancy.

Full Stack Developer and SaaS Product Builder.

### Official links

- Portfolio: https://kholipha-ahmmad-al-amin.equisaas-bd.com/
- GitHub: https://github.com/kholipha-ahmmad-al-amin
- LinkedIn: https://www.linkedin.com/in/kholipha-ahmmad-al-amin
- X: https://x.com/al_amin5519
- Facebook: https://www.facebook.com/kholipha.ahmmad.al.amin
- Instagram: https://www.instagram.com/kholipha.ahmmad.al-amin

## Ownership

This project was created and is maintained by Kholipha Ahmmad Al-Amin.
