# Data Dictionary

Complete this table after receiving the approved dataset.

| Column | Data type | Meaning | Example (synthetic only) | Missing % | Used for |
|---|---|---|---|---:|---|
| ticket_id | | Unique ticket identifier | SYN-001 | | Record tracking |
| subject | | Short issue summary | Wi-Fi access issue | | Text input |
| body | | Detailed ticket description | Synthetic description | | Text input |
| queue | | Assigned support queue | Network Support | | Department target (if confirmed) |
| priority | | Ticket urgency label | High | | Priority target (if confirmed) |
| agent_answer | | Historical support response | Synthetic response | | Retrieval/RAG corpus (if permitted) |
| created_at | | Ticket creation time | | | Time feature |
| resolved_at | | Ticket resolution time | | | Resolution-time target construction |

Record the actual schema; do not assume every field exists.
