flowchart TD
    A[Macro Conditions Agent<br/>(Macro Economist)] --> B[Sector Intelligence Agent<br/>(Sector Specialist)]
    B --> C[Company Analysis Agent<br/>(Equity Research Analyst)<br/>- Annual Report Reading<br/>- Financial Statement Analysis]
    C --> D[Corporate Governance Agent<br/>(ESG Specialist)]
    D --> E[Creditworthiness Agent<br/>(Credit Analyst)]
    E --> F[Risk & Compliance Agent<br/>(Middle Office)]
    F --> G[User Receives Final Verified Report]

    style A fill:#f4f4ff,stroke:#4a4aff,stroke-width:2px
    style B fill:#f4f4ff,stroke:#4a4aff,stroke-width:2px
    style C fill:#e8f7e8,stroke:#3cb043,stroke-width:2px
    style D fill:#fff8e8,stroke:#e6a700,stroke-width:2px
    style E fill:#ffe8e8,stroke:#cc0000,stroke-width:2px
    style F fill:#f4f4f4,stroke:#000000,stroke-width:2px
    style G fill:#fff,stroke:#000,stroke-width:1px