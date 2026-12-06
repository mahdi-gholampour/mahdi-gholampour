# Mohammad Mahdi Gholampour

**Computer Engineer · Industrial Digital Transformation**

My portfolio connects production, finance, and document evidence to operational decisions. At Shahrekord University’s AI Research Institute, I implement and test steel inspection and document methods.

[Production settlement](https://github.com/mahdi-gholampour/Production-Order-Reconciliation) · [Steel FP&A](https://github.com/mahdi-gholampour/Steel-FPA-Workbench) · [Document approval](https://github.com/mahdi-gholampour/Enterprise-Document-Review)

[Full portfolio](portfolio/README.md) · [Engineering reviewer guide](docs/reviewer-guide.md) · [LinkedIn](https://www.linkedin.com/in/mohammad-mahdi-gholampour-89443242a/)

![Conceptual workflow on brushed steel: industrial records converge for software review, then branch into ready and exception paths.](assets/decision-path.webp)

## Industrial decision support

I defined the portfolio direction and delivery constraints for these three independent products. They were developed with AI assistance and use synthetic data and roles. The linked walkthroughs and exports come from documented demo runs.

### [Production Order Reconciliation](https://github.com/mahdi-gholampour/Production-Order-Reconciliation)

Compare ERP plans with eligible MES events before settlement. In a synthetic steel run, Order A enters the versioned export and Order B stays blocked with two open variances.

[Settlement walkthrough](https://github.com/mahdi-gholampour/Production-Order-Reconciliation#from-import-to-settlement) · [Versioned JSON](https://github.com/mahdi-gholampour/Production-Order-Reconciliation/blob/56cadd12e586b552c016e83e0413dd7ec66f51f2/docs/showcase/accepted_actual.v1.json)

**Why Order B stays blocked.** In this synthetic run, good output is 30 kg below plan (20 kg limit) and consumption is 35 kg over plan (31.5 kg limit). [Blocked order on mobile](https://github.com/mahdi-gholampour/Production-Order-Reconciliation/blob/56cadd12e586b552c016e83e0413dd7ec66f51f2/docs/showcase/order-b-blocked-mobile.webp).

[![Synthetic order exception queue showing two variances beyond policy limits.](https://raw.githubusercontent.com/mahdi-gholampour/Production-Order-Reconciliation/56cadd12e586b552c016e83e0413dd7ec66f51f2/docs/showcase/queue-hero.webp)](https://github.com/mahdi-gholampour/Production-Order-Reconciliation/blob/56cadd12e586b552c016e83e0413dd7ec66f51f2/docs/showcase/queue-hero.webp)

### [Steel FP&A Workbench](https://github.com/mahdi-gholampour/Steel-FPA-Workbench)

Explain monthly profit movement and compare payment terms against a daily cash floor. In the synthetic USD scenario, pay on delivery clears the floor and 30-day credit falls below it.

[Sales decision](https://github.com/mahdi-gholampour/Steel-FPA-Workbench#which-terms-clear-the-cash-floor) · [Calculation export](https://github.com/mahdi-gholampour/Steel-FPA-Workbench/blob/2d33843c3695caf9761c2af5c137b9d3cdeb81b3/docs/showcase/calculations-30-days.json)

### [Enterprise Document Review](https://github.com/mahdi-gholampour/Enterprise-Document-Review)

Check a steel purchase certificate against page evidence. A human corrects the mass unit on a fictional order, and a separate quality reviewer approves the versioned JSON handoff.

[Review walkthrough](https://github.com/mahdi-gholampour/Enterprise-Document-Review#from-page-evidence-to-approved-json) · [Approved JSON](https://github.com/mahdi-gholampour/Enterprise-Document-Review/blob/3980f866486bd3e796f3a4b60486945f31bf4fb9/docs/showcase/approved_document.v1.json)

<details>
<summary>Two more recorded product screens</summary>

**Steel FP&A Workbench**

[![Synthetic sales policy screen showing the daily cash minimum under each sales policy.](https://raw.githubusercontent.com/mahdi-gholampour/Steel-FPA-Workbench/2d33843c3695caf9761c2af5c137b9d3cdeb81b3/docs/showcase/policy-30-days.webp)](https://github.com/mahdi-gholampour/Steel-FPA-Workbench/blob/2d33843c3695caf9761c2af5c137b9d3cdeb81b3/docs/showcase/policy-30-days.webp)

**Enterprise Document Review**

[![Synthetic purchase certificate with the mass table highlighted beside the quality-approved fields.](https://raw.githubusercontent.com/mahdi-gholampour/Enterprise-Document-Review/3980f866486bd3e796f3a4b60486945f31bf4fb9/docs/showcase/approved-json-ready.webp)](https://github.com/mahdi-gholampour/Enterprise-Document-Review/blob/3980f866486bd3e796f3a4b60486945f31bf4fb9/docs/showcase/approved-json-ready.webp)

</details>

## Industrial research and experience

**AI Project Implementer · AI Research Institute, Shahrekord University.** I carry out R&D and implementation on contracted industrial projects. I audit data and annotations, implement and evaluate methods for steel surface and tinplate print inspection, and design and evaluate PDF structure analysis and routing. The case studies document the research. The public labs and replay have their own evidence.

- [Steel surface research](portfolio/steel-surface-defect-detection.md) · [Public lab and Persian replay](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab#persian-dashboard-and-replay)
- [Tinplate print research](portfolio/tinplate-print-inspection.md) · [Offline inspection](https://github.com/mahdi-gholampour/Tinplate-Print-Inspection-Offline)
- [Document intelligence research](portfolio/document-intelligence-rag.md) · [PDF Router structural release](https://github.com/mahdi-gholampour/Enterprise-Document-Review/releases/tag/router-structural-v7.4.0)

I contributed to data collection, method implementation, and comparative experiments for *An Engine Agnostic Pipeline for Persian Table OCR in Zero-Text-Layer Documents: Benchmarking Vision-Language Models*, accepted at **AISOFT 2026**.

I designed and managed the **Plus Darou** website and handled online order operations. In my **Bank Melli Iran** internship I supported users and workstations. I earned a B.Sc. in Computer Engineering at Shahrekord University (GPA 17.48/20, top 10% of my entering cohort) and served as a teaching assistant.

## Technical capabilities

- **Industrial data and decision support.** Excel and Power BI for analysis and reporting. Foundational familiarity with SQL and ERP/MES. Public examples include [ERP–MES reconciliation and versioned contracts](https://github.com/mahdi-gholampour/Production-Order-Reconciliation) and [telemetry quality checks](public-projects/production-telemetry-lab/README.md).
- **Software and information systems.** PHP and HTML/CSS for web development, with foundational familiarity with REST APIs and Git/GitHub. The AI-assisted samples use Flask in [Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub) and [transactional checkout](https://github.com/mahdi-gholampour/Pharmacy-Order-Desk-Demo) in PHP and SQLite.
- **Applied AI and research evaluation.** Python, OpenCV, computer vision and OCR. My research work includes annotation audits and evaluating inspection and document methods, with public references for [controlled inspection results](https://github.com/mahdi-gholampour/Steel-Surface-Inspection-Lab) and [structural PDF research](https://github.com/mahdi-gholampour/Enterprise-Document-Review/releases/tag/router-structural-v7.4.0).
- **IT operations and governance.** Windows and macOS support and basic Linux. At Bank Melli Iran I supported workstations, peripherals and domain login. The AI-assisted Hub demonstrates [incident handling and recovery](https://github.com/mahdi-gholampour/Quality-Operations-Hub#follow-an-incident-to-closure).

## More work and engineering evidence

- **Operations:** [Quality Operations Hub](https://github.com/mahdi-gholampour/Quality-Operations-Hub) · [Production Telemetry Lab](public-projects/production-telemetry-lab/README.md)
- **Business systems:** [Pharmacy Order Desk](https://github.com/mahdi-gholampour/Pharmacy-Order-Desk-Demo) · [Retail Observation Analytics](https://github.com/mahdi-gholampour/Retail-Observation-Analytics)
- **Research, software and experiments:** [Browse all 12 public project repositories](portfolio/README.md)
- **Technical review:** [Architecture, test evidence, fixtures and limits](docs/reviewer-guide.md) · [Evidence and access](portfolio/evidence-and-access.md)

## معرفی کوتاه

فارغ‌التحصیل مهندسی کامپیوتر و متمرکز بر تحول دیجیتال صنعتی هستم. تجربه‌ام در پژوهشکده شامل بازرسی صنعتی و پردازش اسناد است. نمونه‌کارهایم مسیر داده تا تصمیم را در گردش‌های عملیاتی نشان می‌دهند.
