### Addis Ababa Science and Technology University
College of Engineering
Department of Software Engineering
```
Title: Web-Based National Vaccination and Outbreak
```
Monitoring System for Ethiopia
Group Members:
No Name ID
1 Enkutatash Eshetu 0533/14
2 Rediet Yemane 1345/14
3 Samson Demessie 1410/14
4 Sefina Kamile 1448/14
5 Solomon Abate 1496/14
Advisor Name: Mr Gizate D. Signature_________
Acknowledgement
We would like to express our sincere appreciation to our advisor, Ms. Lelise Daniel and Mr
Gizate D, for their dedicated supervision, professional guidance, and constructive feedback
throughout the development of this research. Their thoughtful direction, academic insight, and
consistent support were instrumental in helping us refine our ideas, strengthen the
methodological approach, and maintain a high level of academic rigor. Their guidance greatly
contributed to shaping the scope, clarity, and overall quality of this research work.
We are also grateful to Addis Ababa Science and Technology University for providing a
supportive academic environment, institutional backing, and valuable learning opportunities
necessary to undertake this research. The university’s academic programs, access to learning
resources, and exposure to practical and theoretical knowledge played a significant role in
building the foundation required to successfully conduct this study.
We would like to acknowledge our peers, colleagues, and families for their encouragement,
constructive discussions, and continuous support throughout the research process. Their
feedback, cooperation, and motivation were invaluable in overcoming challenges encountered
during the study and contributed positively to the successful completion of this research.
2
Table of Contents
Acknowledgement 2
List of Tables 6
List of Figures 7
List of Abbreviations 8
Abstract 9
Chapter One: Introduction 0
1.1 Statement of the problem 1
1.2 Objectives 2
1.2.1 General Objective 2
1.2.2 Specific Objectives 2
1.3 Scope and Limitation 4
1.3.1 Scope 4
1.3.2 Limitations 4
1.4 Methodology 4
1.5 Plan of activities 8
1.6 Budget required 9
1.7 Significance of the Study 10
1.8. Outline of the Study 11
Chapter Two: Literature Review 12
2.1. Study Related Works 12
A. Vaccination Information Systems (VIS) in Low-Resource Settings 12
B. Epidemic Prediction Methodologies 13
C. The Role of Interoperability Standards (HL7 FHIR) 14
2.2. Identifying Milestones of the Related Literatures and Finding the Gaps 15
2.3. Lessons Learned from Literatures 16
Chapter Three: Problem Analysis and Modeling 17
3.0 Overview 17
3.1 Existing System and Its Problems 17
3.1.1 Description of the Existing Vaccination and Surveillance System 17
3.1.2 Key Stakeholders of the Existing System 18
3.1.3 Problems Identified in the Existing System 19
3.1.4 Impacts of the Identified Problems 19
3.2 Specifying the Requirements of the Proposed Solution 20
3.2.1 Requirement Elicitation Techniques 20
3.2.2 Summary of Stakeholder Needs 20
3.3 System Modeling 20
3.3.1 Functional Requirements 20
3.3.2 Non-Functional Requirements 22
3
3.3.3 Use Case Modeling 23
3.3.3.1. Actor Identification 23
3.3.3.2. Use Case Identification 24
3.3.3.3 Use Case Description 26
3.3.3.4. Use Case Diagram 44
3.3.4 Dynamic Models of the System 44
3.3.4.1 Sequence Diagram 44
3.3.4.2 State Machine Diagram 51
3.3.4.3 Activity Diagram 57
1. Activity Diagram for User Management and Security 57
3.3.4.4 Collaboration Diagram 63
3.5 Model Validation 64
3.5.1 Validation with Stakeholders 64
3.5.2 Consistency and Completeness Verification 65
CHAPTER FOUR: SYSTEM DESIGN 66
4.1 Overview 66
4.2 Specifying the Design Goals 67
4.2.1 Performance 67
4.2.2 Scalability 67
4.2.3 Security 67
4.2.4 Availability and Reliability 67
4.2.5 Usability 68
4.2.6 Interoperability 68
4.2.7 Maintainability and Extensibility 68
4.2.8 Data Accuracy and Quality 68
4.2.9 Support for Predictive Analytics 68
4.3. System Design 69
4.3.1 Proposed Software Architecture 69
A. Architecture Overview 69
Tier 1 — Presentation Layer 69
Tier 2 — Application Layer 70
Tier 3 — Data Layer 70
Tier 4 — Integration Layer 71
4.3.2 Subsystem Decomposition 74
4.3.3 Database Design 75
4.3.4 Deployment Diagram 76
4.3.5 User Interface Design 76
Chapter Five: System Implementation 104
5.1 Reviewing the Design Solution 104
5.2 Deciding on the Development Tools 104
5.3 Developing the Solution 106
4
5.3.1 Data Collection 107
5.3.2. Data Cleaning and Preprocessing 109
5.3.2.1 Measles Data Preprocessing 110
5.3.2.2 Polio AFP Data Preprocessing 113
5.3.3 Model Training 117
5.3.1. Measles Model Training 117
5.3.2. Polio AFP Model Training 119
Chapter Six: System Evaluation 122
6.1 Preparing Sample Test Plans 122
6.2 Evaluating the Proposed Design and Solutions 122
6.3 Discussing the Results 125
6.3.1. Measles Model Evaluation 125
6.3.2 Polio AFP Model Evaluation 128
6.3.3 Measles Module 132
6.3.4 Polio AFP Module 133
Chapter Seven: Conclusions and Recommendations 134
7.1 Conclusion of the Study 134
7.2 Recommendations of the Study 134
References 136
5
List of Tables
Table 1.1: Cost breakdown of the Project
Table 3.1: System Use Cases and their Descriptions
Table 3.2: Authenticate User Use Case Description
Table 3.3: Manage User Accounts Use Case Description
Table 3.4: Configure System Settings Use Case Description
Table 3.5: Register Patient Use Case Description
Table 3.6: View Immunization Record Use Case Description
Table 3.7: Record Vaccine Administration Use Case Description
Table 3.8: Record Surveillance Data Use Case Description
Table 3.9: View Analytics Dashboard Use Case Description
Table 3.10: View Outbreak Risk Map Use Case Description
Table 3.11: Generate and Export Reports Use Case Description
Table 3.12: Generate Vaccination Schedule Use Case Description
Table 3.13: Sync Offline Data Use Case Description
Table 3.14: Monitor Vaccination Status Use Case Description
Table 3.15: Identify Defaulters Use Case Description
Table 3.16: Send Reminder SMS Use Case Description
Table 3.17: Send Missed Appointment Alert Use Case Description
Table 3.18: Detect High Defaulter Clusters Use Case Description
Table 3.19: Predict Disease Outbreak Use Case Description
Table 3.20: Ingest Meteorological Data Use Case Description
Table 3.21: Share Data with DHIS2 Use Case Description
Table 3.22: Exchange Data via FHIR Use Case Description
Table 6.1: Model Comparison for Measles
Table 6.2: Model comparison for Polio
6
List of Figures
Figure 3.1: Use Case Diagram of the National Vaccination and Outbreak Monitoring System
Figure 3.2: Sequence Diagram – User Management and Security
Figure 3.3: Sequence Diagram – Patient and Caregiver Registration
Figure 3.4: Sequence Diagram – Immunization and Surveillance Management
Figure 3.5: Sequence Diagram – Notifications and Alerts
Figure 3.6: Sequence Diagram – Predictive Analytics and Decision Support
Figure 3.7: Sequence Diagram – Reporting and Interoperability
Figure 3.8: State Machine Diagram – User Account Lifecycle
Figure 3.9: State Machine Diagram – Patient Registration Flow
Figure 3.10: State Machine Diagram – Vaccination Appointment Lifecycle
Figure 3.11: State Machine Diagram – SMS Notification Flow
Figure 3.12: State Machine Diagram – Outbreak Alert Logic
Figure 3.13: State Machine Diagram – Data Export and Interoperability Flow
Figure 3.14: Activity Diagram – User Management and Security
Figure 3.15: Activity Diagram – Patient and Caregiver Registration
Figure 3.16: Activity Diagram – Immunization and Surveillance Management
Figure 3.17: Activity Diagram – Notifications and Alerts
Figure 3.18: Activity Diagram – Predictive Analytics and Decision Support
Figure 3.19: Activity Diagram – Reporting and Interoperability
Figure 3.20: Collaboration Diagram of the National Vaccination and Outbreak Monitoring System
Figure 4.1: Layered Service-Oriented Architecture of the National Vaccination and Outbreak Monitoring
System
7
List of Abbreviations
API – Application Programming Interface
CSV – Comma-Separated Values
DBSCAN – Density-Based Spatial Clustering of Applications with Noise
DHIS2 – District Health Information Software 2
EHR – Electronic Health Record
EMR – Electronic Medical Record
EPI – Expanded Programme on Immunization
FHIR – Fast Healthcare Interoperability Resources
GSM – Global System for Mobile Communications
HEW – Health Extension Worker
HL7 – Health Level Seven
JSON – JavaScript Object Notation
JWT – JSON Web Token
KNN – K-Nearest Neighbor
ML – Machine Learning
NVOMS – National Vaccination and Outbreak Monitoring System
PDF – Portable Document Format
RBAC – Role-Based Access Control
REST – Representational State Transfer
SMS – Short Message Service
SOA – Service-Oriented Architecture
UID – Unique Identifier
UI – User Interface
WHO – World Health Organization
XGBoost – Extreme Gradient Boosting
8
Abstract
The public health landscape of Ethiopia is currently challenged by a "polycrisis" characterized by the
convergence of climate change induced natural disasters, internal conflict, and the re-emergence of
```
infectious diseases, specifically Measles and Circulating Vaccine-Derived Poliovirus type 2 (cVDPV2).
```
```
Despite the implementation of digital systems such as the District Health Information Software 2 (DHIS2)
```
```
and the electronic Community Health Information System (eCHIS), critical systemic gaps remain. These
```
include data fragmentation across non-interoperable platforms, significant latency in outbreak detection,
and the "phantom coverage" phenomenon where administrative reports mask high numbers of zero-dose
children. This project proposes the design and development of a "Web Based National Vaccination and
Outbreak Monitoring System," a centralized, interoperable platform designed to bridge these specific
gaps. The study aims to transition surveillance from a reactive response model to a predictive monitoring
```
framework. By leveraging machine learning algorithms, specifically K-Nearest Neighbors (KNN) and
```
```
eXtreme Gradient Boosting (XGBoost), and integrating meteorological data with health records, the
```
system is designed to predict outbreak risks for Measles and Polio before they escalate into epidemics.
```
The system architecture strictly adheres to Health Level Seven (HL7) Fast Healthcare Interoperability
```
```
Resources (FHIR) standards to ensure seamless interoperability with the national DHIS2 infrastructure
```
```
and utilizes automated Short Message Service (SMS) notifications to address the latency in reporting and
```
follow-up. The research methodology involves a prototype development approach, utilizing retrospective
datasets to train predictive models and simulating real-time data flows for high-burden regions such as
Oromia and Somali. The significance of this work lies in its potential to drastically reduce morbidity and
mortality through early warning and targeted intervention. By identifying "silent districts" and specific
dropout clusters, the system enables the efficient pre-positioning of resources. Ultimately, this report
outlines the development of a decision-support tool that empowers health managers to visualize risk in
real-time, moving the Ethiopian health sector closer to its "Information Revolution" goals.
9
Chapter One: Introduction
The public health landscape of Ethiopia is at a critical inflection point. As the second most populous
nation in Africa, with a population projected to exceed 132 million in 2024, Ethiopia has made significant
```
strides in expanding primary healthcare through its Health Extension Program (HEP), which has deployed
```
```
over 42,000 Health Extension Workers (HEWs) across rural communities [1]. This program has been
```
instrumental in reducing under-five mortality and improving maternal health outcomes across the country
[1]. However, the resilience of this system is currently being tested by a "polycrisis" of converging threats:
climate change driving droughts and floods, internal conflict leading to displacement, and the persistent
```
burden of vaccine-preventable diseases (VPDs) [1], [10].
```
Despite national immunization efforts, an estimated 1.1 million children in Ethiopia remain "zero-dose,"
having never received a single vaccine dose, placing the country among the top ten global contributors to
this burden [10]. In 2022–2023, Ethiopia recorded over 10,000 confirmed measles cases, many
concentrated in districts with administratively reported coverage exceeding 90% — a direct manifestation
of the "phantom coverage" problem [3], [11]. The re-emergence of Circulating Vaccine-Derived
```
Poliovirus type 2 (cVDPV2) has further exposed surveillance blind spots in conflict-affected and
```
pastoralist zones where disease reporting is effectively absent [10].
```
The Ethiopian Ministry of Health (MoH) has responded with an ambitious "Information Revolution"
```
```
agenda, outlined in the Health Sector Transformation Plan II (HSTP-II), which seeks to transition the
```
sector from fragmented paper-based reporting to a unified, data-driven ecosystem [1], [2]. Central to this
```
transformation is the deployment of the District Health Information Software 2 (DHIS2) for aggregate
```
```
reporting and the electronic Community Health Information System (eCHIS) for community-level data
```
[2], [4].
Despite these advancements, the operational reality on the ground remains fraught with challenges.
```
Recent years have witnessed simultaneous and explosive outbreaks of Measles and Polio (cVDPV2),
```
symptomatic of deep-seated fissures in the surveillance architecture [3]. The current system struggles with
"phantom coverage," a phenomenon where administrative data reports high vaccination rates while
susceptible populations accumulate unnoticed [3]. Furthermore, there is significant latency in outbreak
detection, where the signal of an epidemic often arrives too late for effective containment [1], [3].
This project, the "Web-Based National Vaccination and Outbreak Monitoring System," is proposed as a
technological intervention to bridge these specific gaps. It is designed as an active monitoring layer that
integrates vaccination records, climate data, and surveillance signals to detect and predict outbreaks with
greater speed and precision than the current system allows [1], [3].
0
1.1 Statement of the problem
Ethiopia's immunization and surveillance systems are currently trapped in a cycle of reactive response.
While the national policy framework is robust, the mechanisms for data capture, analysis, and utilization
suffer from critical systemic failures [1]. Ethiopia continues to face low vaccination coverage, fragmented
paper-based record-keeping, and delayed outbreak detection, underscoring the urgent need for a
centralized digital system that enables real-time vaccination data management, predictive outbreak
monitoring, and effective citizen engagement to strengthen national immunization efforts [2].
The problem is defined by four interconnected dimensions that this study seeks to address:
1. The "Zero-Dose" and Data Quality Crisis Administrative reports often indicate vaccination coverage
exceeding 90% in certain districts, yet these same areas experience explosive measles outbreaks. Root
cause analyses reveal that nearly half of confirmed measles cases are "zero-dose" children who have never
received a single vaccine dose [3]. Approximately 1.1 million children in Ethiopia are estimated to be
zero-dose, making the country one of the top contributors to the global zero-dose burden [10]. This
discrepancy is driven by "phantom coverage," where the lack of a digital registry tracking unique
identities allows administrative errors and population denominator issues to mask the true risk. Without
individual-level tracking, the health system cannot verify whether the reported coverage matches the
actual immunity on the ground [3].
2. Latency in Outbreak Detection Reliance on paper-based reporting introduces dangerous delays in the
transmission of surveillance data. For epidemic-prone diseases like cholera, detection consistently lags
behind environmental triggers such as rainfall spikes and temperature anomalies [1]. In many cases, the
health system is forced into emergency response mode after an outbreak has already established
transmission, rather than engaging in anticipatory prevention based on early warning signals. This latency
translates directly into increased morbidity and mortality [1], [6].
3. Fragmented Digital Ecosystem The national Health Management Information System (HMIS),
running on DHIS2, operates largely as an aggregate reporting tool disconnected from the point-of-care.
Conversely, the eCHIS aims to digitize community data but suffers from infrastructure maturity issues and
lacks robust interoperability with the broader health architecture [4]. This fragmentation forces health
workers into "dual reporting," where they must record data in both digital systems and paper registers.
This increases the workload on already overburdened staff and paradoxically reduces data quality as
workers prioritize clinical care over redundant data entry [5].
4. The "Silent District" Phenomenon The resurgence of Polio (cVDPV2) highlights the existence of
surveillance blind spots, often referred to as "silent districts." These are typically conflict-affected or
pastoralist areas where the absence of reported cases is often misinterpreted as the absence of disease
rather than the absence of surveillance [10]. Current systems lack the predictive capability to estimate risk
in these areas based on proxy indicators like population movement or adjacent district transmission,
leaving the country vulnerable to undetected circulation of pathogens.
1
1.2 Objectives
1.2.1 General Objective
The first general objective is to design and develop a web-based National Vaccination and Outbreak
Monitoring System for Ethiopia that brings together individual-level immunization records and enables
health facilities to report and monitor vaccination data in real time [1], [2], [3].
```
The second general objective is to support early detection of Measles, Cholera, and Polio (cVDPV2)
```
outbreaks by embedding predictive analytics into the day-to-day surveillance workflow, so that health
officials can act before outbreaks grow beyond containment [1], [3], [6].
The third general objective is to reduce the zero-dose and dropout burden in underserved areas by
automating SMS-based vaccination reminders and tracking caregivers whose children have missed
scheduled appointments [5], [10].
The fourth general objective is to ensure the system works within Ethiopia's existing health information
landscape by building data exchange capabilities with DHIS2 and eCHIS, eliminating the need for health
workers to report data in multiple places [2], [4], [9].
The fifth general objective is to move Ethiopia's disease surveillance practice away from reacting to
outbreaks after the fact, toward a model where woreda and regional health managers have the data and
tools to anticipate and prevent them [1], [6].
1.2.2 Specific Objectives
The specific objectives are organized by SDLC phase and each is tied to the general objectives they are
meant to fulfill:
```
Phase 1 — Requirements Analysis: (Fulfills General Objectives 1 and 4)
```
● To map out the current vaccination and surveillance workflows used across Ethiopian health
facilities, identify where the system breaks down, and gather requirements directly from health
workers, facility managers, and public health officials who will use the system [1], [2].
● To determine what data the system needs to function — vaccination records, demographic
information, meteorological feeds, and historical outbreak data — and establish how that data
should be handled in line with national health information policies [2], [6].
```
Phase 2 — System Design: (Fulfills General Objectives 1, 4 and 5)
```
```
● To design a 4-tier Service-Oriented Architecture (SOA) that keeps the data layer, business logic,
```
analytics, and user interface separate, making the system easier to maintain and expand as more
facilities come on board [4], [9].
● To build a database schema that stores individual vaccination records, links patients to their
caregivers, captures epidemiological data, and follows HL7 FHIR standards so the system can
communicate with DHIS2 and eCHIS without data loss [9].
2
● To define what each type of user — administrator, health worker, and public health official — can
see and do within the system, ensuring sensitive data is only accessible to those who need it [5].
```
Phase 3 — Implementation: (Fulfills General Objectives 1, 2, 3 and 4)
```
● To build the core vaccination records module where health workers can register children, log
administered vaccines with batch details, and follow up on each child's immunization progress
against the Ethiopian national schedule, fulfilling General Objective 1 [2], [5].
● To develop the SMS notification module that automatically contacts caregivers when a
vaccination appointment is coming up or has been missed, directly reducing dropout rates and
fulfilling General Objective 3 [5].
● To create a dashboard that gives health officials a live view of vaccination coverage by woreda,
highlights areas with high dropout, and surfaces silent districts where surveillance data is thin,
fulfilling General Objectives 1 and 5 [1], [4].
● To train and integrate KNN and XGBoost machine learning models using dropout rates,
malnutrition data, and weather patterns to flag woredas at risk of Measles and Cholera outbreaks
before they occur, fulfilling General Objective 2 [6], [7], [8].
● To build FHIR R4-compliant API endpoints that allow the system to push and pull data from
DHIS2 and eCHIS automatically, so health workers no longer have to enter the same data twice,
fulfilling General Objective 4 [4], [9].
```
Phase 4 — Testing and Validation: (Fulfills General Objectives 1, 2, 3, 4 and 5)
```
● To run unit tests, integration tests, and hands-on UAT sessions with actual healthcare workers,
checking whether the system holds up technically and whether it makes sense to the people who
will use it daily, confirming fulfillment of General Objectives 1, 3 and 4 [5].
● To test the outbreak prediction models against historical data from Oromia and Somali, checking
accuracy, precision, recall, and sensitivity to confirm the models are reliable enough for real
public health decisions, confirming fulfillment of General Objectives 2 and 5 [6], [7], [8].
3
1.3 Scope and Limitation
1.3.1 Scope
This project focuses on the design and development of a National Vaccination and Outbreak Monitoring
System tailored for Ethiopia’s public health context. The system aims to digitalize vaccination records,
enable real-time monitoring, and provide predictive outbreak insights. The main features include:
● Registration and digital vaccination tracking for children following the Ethiopian
immunization schedule.
● Real-time data visualization dashboards for health officials to monitor vaccination
coverage and identify risk areas.
● Automated SMS reminders for parents and caregivers to improve vaccine attendance.
● Integration of predictive analytics to identify potential outbreaks based on vaccination
trends and demographic data.
● Role-based access for healthcare workers, administrators, and public health officials.
1.3.2 Limitations
● Deployment Scope: The project will not include nationwide deployment or integration
with the production environment of the existing Health Management Information System
```
(HMIS) due to resource and data access limitations. Instead, it serves as a
```
```
proof-of-concept adhering to the principles of a "Minimum Viable Product" (MVP) for
```
phased scale-up [5].
● Logistics Management: The system will not manage vaccine inventory, cold chain
logistics, or supply chain tracking, focusing instead on immunization coverage,
"zero-dose" tracking, and disease surveillance [5].
● Data Availability: Outbreak prediction will rely on simulated or publicly available
```
datasets (e.g., EDHS, aggregated meteorological data) rather than live national patient
```
data due to strict data sensitivity and access restrictions outlined in the national
information governance frameworks [2], [6].
```
● Platform Constraints: Mobile app development is excluded; the prototype will be web-
```
and SMS-based only to ensure compatibility with basic infrastructure and to align with
the resource constraints of comparable settings [5].
● Infrastructure Dependence: The system assumes the availability of basic
```
telecommunications infrastructure (GSM network) for SMS delivery. This reliance may
```
present a constraint in extremely remote pastoralist areas where network coverage is
intermittent, a challenge consistently noted in national health assessments [1], [10].
1.4 Methodology
An iterative and incremental development methodology will be used, allowing for continuous feedback
and refinement. The project will be structured into four main phases.
4
```
Phase 1: System Analysis and Requirements Engineering (Documentation Phase)
```
```
Activities:
```
● Conduct a comprehensive literature review on national vaccination programs, outbreak
surveillance systems, and data management practices from the Ethiopian Ministry of
Health, WHO, and UNICEF to establish the contextual foundation.
● Perform process flow modeling of the vaccination lifecycle—from patient registration to
```
reporting—using standard modeling notations (BPMN/DFD) to capture inefficiencies and
```
data gaps.
● Define functional and non-functional requirements, including data accuracy, system
scalability, security, and interoperability, through stakeholder consultations.
● Identify and classify potential data inputs such as vaccination records, demographic data,
regional health statistics, and historical outbreak datasets.
● Conduct iterative requirement validation sessions with domain experts to refine system
goals and ensure alignment with end-user needs.
● Prepare documentation artifacts, including the Software Requirements Specification
```
(SRS) and Use Case Models, for formal approval.
```
Tools and Technologies:
● Documentation: Google Docs / Microsoft Word
● Modeling: Lucidchart, Draw.io, Visual Paradigm
● Project Management: Jira / Trello.
```
Deliverables:
```
● Literature Review Report
● Process Flow Models and Use Case Diagrams
```
● Software Requirements Specification (SRS)
```
● Requirements Validation Summary.
```
Phase 2: System and Architecture Design (Documentation Phase)
```
```
Activities:
```
● Design a modular, service-oriented architecture separating data acquisition, processing,
analytics, and presentation layers.
● Define the data architecture and establish structured database schemas for vaccination,
demographic, and outbreak data.
```
● Develop Data Flow Diagrams (DFDs) and System Architecture Diagrams to illustrate
```
module interactions and data exchange pathways.
5
● Evaluate potential outbreak prediction models, comparing a mathematical approach
```
(SIR/SEIR) and a machine learning approach using historical data.
```
● Define model evaluation metrics such as accuracy, precision, recall, and sensitivity to
guide later testing and validation.
● Conduct internal architecture review sessions to refine model design and ensure
scalability and maintainability.
● Document the entire system design, including schema definitions, flow diagrams, and
```
model specifications, in a System Design Document (SDD).
```
Tools and Technologies:
● Design Tools: Lucidchart, Draw.io, UMLet
● Database Design: PostgreSQL pgModeler / MySQL Workbench
```
● Modeling & Analysis: Python (NumPy, pandas, matplotlib)
```
```
● Architecture Planning: Spring Boot (backend), React/Next.js (frontend)
```
● Documentation: Markdown / LaTeX
```
Deliverables:
```
```
● System Architecture Diagram and Data Flow Diagrams (DFDs)
```
● Database Schema Design Document
● Model Selection and Evaluation Criteria Report
```
● System Design Document (SDD)
```
Phase 3: System Development and Model Implementation
```
Activities:
```
● Develop the data management module responsible for ingestion, validation,
transformation, and storage of health data from facilities.
● Implement the analytics and outbreak prediction module, integrating the selected
mathematical or ML-based model for anomaly detection.
● Design and implement an interactive dashboard interface for visualizing vaccination
coverage, outbreak risks, and regional trends.
● Establish a notification subsystem for automated alerts when outbreak likelihood
exceeds defined thresholds.
● Perform module-level testing using JUnit and Postman to verify individual component
functionality.
```
● Conduct short Agile sprints with continuous integration (CI) and frequent feedback cycles
```
to refine implementation.
6
● Validate intermediate builds with simulated datasets to ensure the accuracy and reliability
of the outbreak prediction model.
Tools and Technologies:
● Backend: Python, Typescript, RESTful APIs
● Frontend: React / Next.js, Tailwind CSS
● Database: PostgreSQL / MySQL
```
● Machine Learning (if used): Python (scikit-learn, TensorFlow, pandas, NumPy)
```
● Data Processing: Apache Kafka / Apache Airflow
● Visualization: Recharts, Chart.js, D3.js
● Testing: JUnit, Jest, Postman
● Deployment: Docker / Docker Compose
```
Deliverables:
```
● Data Management Module
● Outbreak Prediction and Analytics Module
● Interactive Visualization Dashboard
● Notification and Alert Subsystem
● Module-Level Test Reports
Phase 4: Integration and Testing
```
Activities:
```
● Integrate all modules: frontend, backend, data management, analytics, and SMS
notification systems into a single cohesive environment.
● Conduct Unit Testing using Jest to validate individual components and confirm that each
performs its designated function correctly.
● Perform Integration Testing using Postman to verify that all APIs and services interact
seamlessly and that data flows accurately across system boundaries.
```
● Execute User Acceptance Testing (UAT) with healthcare professionals to evaluate the
```
system’s ease of use, data interpretability, and overall user experience under real-world
scenarios.
● Conduct performance and Reliability Testing using Apache JMeter to confirm stable
operation under typical and peak loads, with a particular focus on responsiveness and
fault tolerance.
● Conduct Model Evaluation and Validation, focusing on:
○ Assessing the predictive model’s ability to identify potential outbreaks early and
accurately.
○ Evaluating the interpretability and reliability of model outputs when applied to
7
real or simulated vaccination and demographic datasets.
○ Comparing predicted trends with historical outbreak patterns to ensure that the
model aligns with known epidemiological behavior.
○ Performing sensitivity analysis to observe how variations in vaccination rates or
population data affect predictions.
○ Gathering feedback from public health experts to validate that the model’s
recommendations are realistic and actionable within the healthcare context.
Tools and Technologies:
```
● Testing Frameworks: Jest (unit testing), Postman (integration testing)
```
● Performance & Load Testing: Apache JMeter
```
● Model Evaluation: Python (pandas, scikit-learn, matplotlib for result interpretation)
```
● Documentation & Reporting: Google Docs / LaTeX
```
Deliverables:
```
● Fully integrated and operational system prototype
```
● Comprehensive Testing Reports (unit, integration, performance, and UAT)
```
● Model Evaluation and Validation Report, including interpretation and feedback analysis
1.5 Plan of activities
The project is planned to be completed over a period of 7 months. The following table outlines the major
phases, timelines, and key deliverables.
8
Image
1.6 Budget required
To build and effectively launch Guade, there needs to be a realistic and comprehensive budget.
The project goes through several phases such as research, development, testing, deployment, and
post-launch maintenance. Following is an estimate of the budget needed to carry out this study
and get the application in the market:
Table 1.1: Cost breakdown of the Project
Item / Service Estimated Cost
```
(ETB)
```
Description
```
Cloud Hosting (VPS or
```
```
shared server)
```
4,500 – 6,000 Hosting backend, database, and dashboard for
6–12 months.
```
Domain Name 900 – 1,200 Annual domain registration (e.g., .com or .org).
```
9
SMS API Credits 3,000 – 5,000 For testing SMS reminders via vendors like
Telebirr SMS API, Arifpay SMS, or Ethio
Telecom.
Internet Costs 1,500 – 2,000 Additional data for research, development, and
deployment.
Transportation for Interviews
/ Data Collection
2,000 – 3,000 Visiting health centers or meeting stakeholders.
Printing & Documentation 500 – 1,000 Printing proposal, SRS, design documents,
posters, etc.
```
Contingency (10–15%) 1,500 – 2,000 For unexpected expenses or additional SMS
```
credits.
1.7 Significance of the Study
This study is significant because it addresses one of Ethiopia's most pressing public health
```
challenges: low vaccination coverage and delayed outbreak response due to fragmented,
```
paper-based data management [5]. By introducing a centralized digital platform, the National
Vaccination and Outbreak Monitoring System will help health authorities access accurate,
real-time data, improving decision-making and enabling rapid interventions [5].
The system has the potential to:
● Enhance Public Health Outcomes: By shifting surveillance from reactive to predictive,
the system can reduce morbidity and mortality. For example, integrating climate data for
cholera prediction allows for the pre-positioning of lifesaving supplies before outbreaks
occur [1].
● Support Data-Driven Policy: It supports evidence-based decision-making through
reliable analytics and predictive modeling, enabling targeted "mop-up" vaccination
campaigns based on precise data rather than broad estimations [1].
10
● Operational Efficiency: Reducing the workload for healthcare workers by automating
record-keeping, reporting, and communication with caregivers allows them to focus on
patient care [5].
● Promote Digital Transformation: This study serves as a proof-of-concept for the
"Information Revolution," demonstrating that advanced ML models and interoperable
standards can function effectively in low-resource settings, laying the foundation for
broader national eHealth initiatives [2].
1.8. Outline of the Study
Chapter One introduces the study, presenting the background, problem statement, objectives, scope,
methodology, and significance of the project.
Chapter Two presents a review of related literature, analyzing the current state of Ethiopia's health
information ecosystem, disease-specific surveillance challenges, and the role of interoperability and
machine learning in public health.
Chapter Three covers Problem Analysis and Modeling, detailing the existing system's limitations and
defining the proposed system's requirements.
Chapter Four details the System Design, including the software architecture, database design, and
interface specifications.
Chapter Five discusses System Implementation, describing the development tools and coding process.
Chapter Six focuses on System Evaluation, presenting the testing plan, results, and discussion.
Chapter Seven concludes the report with a summary of findings, recommendations for future work, and
concluding remarks.
11
Chapter Two: Literature Review
This chapter provides a comprehensive critical analysis of the existing literature, theoretical frameworks,
and technological precedents relevant to the development of a National Vaccination and Outbreak
Monitoring System in Ethiopia. The review begins with a broad overview of the health informatics
landscape, specifically the evolution of vaccination information systems in low-resource settings. It then
narrows its focus to the epidemiology of the three target diseases—Measles, Cholera, and Polio—to
justify the scientific basis for the system's predictive capabilities. A significant portion of this chapter is
dedicated to the technical underpinnings of the proposed solution, specifically the mathematical
```
formulation of the selected machine learning algorithms (XGBoost and KNN) and the architectural
```
requirements of the HL7 FHIR standard. The chapter concludes by identifying critical gaps in the current
literature and synthesizing the lessons learned that directly inform the system's design.
2.1. Study Related Works
A. Vaccination Information Systems (VIS) in Low-Resource Settings
```
The transition from paper-based registries to Electronic Immunization Registries (EIRs) has been
```
a defining trend in global health over the past decade. EIRs evolved to solve the fragmentation,
data loss, and aggregation errors inherent in manual systems, a problem that persists in Ethiopia
where a majority of health facilities still rely on physical ledgers [5]. Experience from large-scale
```
EIR deployments in comparable low- and middle-income countries (LMICs) such as Vietnam,
```
Tanzania, and Zambia offers critical lessons for the Ethiopian context [5].
Success in these settings is rarely achieved through a "big bang" rollout. The nationwide systems
in comparable contexts often required multi-year trajectories, relying on a "phased scale-up
approach" and "multiple system iterations" to reach maturity [2]. This evidence validates the
```
proposed project's Minimum Viable Product (MVP) approach, which focuses on core
```
functionalities before national scaling. Furthermore, the literature emphasizes that technical
success is contingent on "National government leadership" and an interdisciplinary team
structure to ensure "country ownership and sustainability" [5].
A critical finding from the literature is the necessity of "context-aware" design. In rural Zambia
and Tanzania, limited connectivity and unreliable power grids made "offline functionality" a
primary, non-negotiable requirement [5]. Systems that required constant internet access failed to
gain user acceptance. This directly informs the proposed system's requirement for an offline-first
architecture, allowing data entry and storage on local devices with synchronization occurring
only when connectivity is available.
In the East African region, the public health data landscape has consolidated around the District
```
Health Information Software 2 (DHIS2) platform. The WHO African Region (AFRO)
```
strategically migrated from legacy systems like Epi Info to DHIS2 specifically for its "improved
system integration and interoperability features" [4]. This migration was not merely a change in
12
software but a systematic rollout of standardized "DHIS2 IDSR aggregate and case-based
surveillance packages." The platform's extensibility was proven during the COVID-19 pandemic,
where countries like Sierra Leone and Uganda rapidly adapted their existing DHIS2 instances for
case surveillance and vaccine tracking [4]. This evidence establishes DHIS2 as the foundational
platform in the region. Therefore, a strategic requirement for any new monitoring system in
Ethiopia is not to replace DHIS2, but to enhance it through interoperability, avoiding the "dual
reporting" burden that plagues non-integrated systems [5].
B. Epidemic Prediction Methodologies
Modern disease surveillance is undergoing a paradigm shift from passive data collection to active
prediction, integrating "Big Data Analytics" to enhance epidemic forecasting [6]. The literature
```
strongly favors Machine Learning (ML) and Deep Learning (DL) models over traditional
```
```
statistical baselines (such as ARIMA or basic SIR models) for short-term outbreak prediction.
```
```
Systematic reviews indicate that DL models like Long Short-Term Memory (LSTM) networks
```
and tree-based ML models like XGBoost consistently show "higher forecast precision" than
traditional linear models when dealing with the non-linear dynamics of infectious diseases [6].
1. eXtreme Gradient Boosting (XGBoost) in Disease Modeling
XGBoost is increasingly favored for disease modeling due to its speed, scalability, and ability to
handle missing data—a common feature in public health datasets. Mathematically, XGBoost is
an ensemble learning method that builds a series of decision trees, where each new tree corrects
the errors of the previous ones. Unlike standard gradient boosting, XGBoost optimizes a
regularized objective function, which is critical for preventing overfitting in datasets with limited
training samples [7].
The objective function at iteration t is given by:
```
L⁽ᵗ⁾ = Σ l(yᵢ, ŷᵢ⁽ᵗ⁻¹⁾ + f (xᵢ)) + Ω(f )
```
where l is the differentiable convex loss function measuring the difference between the prediction
```
ŷᵢ and the target yᵢ, and Ω(f ) is the regularization term penalizing the complexity of the model
```
```
(e.g., number of leaves, leaf weights) [7].
```
A key innovation in XGBoost, relevant to its high precision in disease forecasting, is the use of a
second-order Taylor expansion to approximate the loss function. This allows the algorithm to use
```
both the gradient (first derivative) and the Hessian (second derivative) of the loss function for
```
optimization, leading to faster convergence and more accurate split finding than traditional
methods that only use the first derivative [7]. The approximated objective function becomes:
13
```
L⁽ᵗ⁾ ≈ Σ [l(yᵢ, ŷᵢ⁽ᵗ⁻¹⁾) + gᵢf (xᵢ) + ½hᵢf ²(xᵢ)] + Ω(f )
```
where gᵢ and hᵢ are the first and second order gradient statistics of the loss function. This
mathematical rigor allows XGBoost to effectively model the complex, non-linear interactions
between vaccination coverage, environmental factors, and disease incidence [7].
2. K-Nearest Neighbors (KNN) for Spatial Clustering
```
While XGBoost excels at temporal forecasting, K-Nearest Neighbors (KNN) is identified in the
```
literature as a robust method for spatial clustering and detecting high-risk pockets. KNN is a
non-parametric, instance-based learning algorithm. In the context of disease prediction, it
operates on the assumption that outbreaks are not random but spatially and demographically
clustered—meaning "similar things exist in close proximity" [8].
```
The algorithm classifies a new data point (e.g., a woreda's risk status) based on the majority class
```
of its k nearest neighbors in the feature space. The distance between points is typically calculated
using the Euclidean distance formula:
```
d(p, q) = √[Σ (pᵢ - qᵢ)²]
```
```
where p and q are two data points (e.g., two districts) and n is the number of features (e.g.,
```
```
vaccination rate, population density, rainfall) [8]. Academic studies have demonstrated that KNN
```
```
can predict measles outbreaks with high accuracy (AUC 0.87) by analyzing the spatial proximity
```
of districts with similar "zero-dose" profiles [6].
C. The Role of Interoperability Standards (HL7 FHIR)
The literature identifies interoperability as the single most critical technical factor for the
sustainability of health information systems. Without it, systems become silos that fragment data
```
and increase the workload on health staff [5], [9]. The Health Level Seven (HL7) Fast Healthcare
```
```
Interoperability Resources (FHIR) standard is universally cited as the modern solution to this
```
```
challenge. Unlike older standards (HL7 v2/v3), FHIR is based on modern web technologies
```
```
(RESTful APIs, JSON/XML), making it ideal for the low-bandwidth, mobile-centric
```
environments found in Ethiopia [9].
FHIR organizes data into discrete, modular components called "Resources." For a vaccination
monitoring system, the literature highlights three critical resources:
● Patient Resource: Stores demographic data and unique identifiers, solving the "phantom
coverage" issue by ensuring every dose is linked to a specific child [3], [9].
● Immunization Resource: Captures the details of the vaccine event, including the vaccine
```
code (CVX), dose number, and date of administration [9].
```
```
● Observation Resource: Used to record adverse events or surveillance signals (e.g.,
```
14
```
symptoms of AFP or Measles) [9].
```
Adopting FHIR ensures that the proposed system can "speak the same language" as the national
DHIS2 and eCHIS platforms, enabling the seamless, bi-directional flow of data required for
real-time monitoring [4], [5].
2.2. Identifying Milestones of the Related Literatures and Finding the Gaps
The review of related works identifies several key milestones in the field. Globally, the shift from
```
aggregate to case-based surveillance (as seen in the DHIS2 Tracker adoption) represents a major
```
leap forward in data granularity. In Ethiopia, the "Information Revolution" and the rollout of the
eCHIS are recognized as foundational milestones that have digitized community health data for
the first time [4]. Furthermore, the academic validation of ML models like XGBoost and KNN
for disease prediction provides a solid theoretical basis for their use [6].
However, a critical evaluation reveals a cascade of significant gaps that currently prevent these
milestones from translating into effective outbreak control in Ethiopia:
1. The Contextual Data Quality Gap (The "Phantom Coverage" Crisis) The specific context
in Ethiopia is dire, characterized by a "Zero-Dose" crisis where approximately 1.1 million
children remain unvaccinated [10]. The literature identifies a massive discrepancy between
```
administrative coverage reports (often >90%) and serological immunity, a phenomenon termed
```
"phantom coverage" [3]. This is a data-quality crisis: facilities lack the tools to accurately
```
calculate denominators. The current systems (DHIS2/eCHIS) often report doses dispensed rather
```
than children protected, leading to a false sense of security that is shattered when outbreaks occur
[3].
2. The Implementation Gap (Academic vs. Operational) While advanced predictive models
exist in research—such as studies demonstrating the high accuracy of algorithms for measles
prediction in resource-limited settings—these models remain largely academic exercises [6].
There is a distinct lack of operational tools that package these complex algorithms into accessible
dashboards for district health officers. The literature shows that while the mathematical models
are robust, the operational deployment is missing.
3. The Interoperability Gap (Dual Reporting) The literature pinpoints a lack of
interoperability as the "most widely discussed" and "debilitating" challenge. When a new system
is introduced that does not integrate with the main workflow of a clinic's existing EMR or HMIS,
it forces health workers into "dual reporting" [5]. This multiplies the already heavy workload of
```
Health Extension Workers (HEWs), leading them to rationally abandon the new system or enter
```
incomplete data. This creates a vicious cycle where the non-interoperable system generates the
15
very poor data quality it was meant to solve.
4. The Integration Gap (Siloed Data Streams) Finally, there is a gap in data fusion. Critical
```
non-health data, such as meteorological data (rainfall, temperature) which is proven to be highly
```
predictive for Cholera, remains in environmental silos [1]. The current IDSR system does not
systematically ingest this climate data to trigger early warnings, representing a missed
opportunity for anticipatory action [1], [10].
2.3. Lessons Learned from Literatures
```
The literature review does not just identify problems; it provides a set of actionable lessons and
```
an evidence-based technical roadmap that directly inform the proposed project's design.
A. Interoperability as the Core Architectural Mandate
The primary lesson is that the "dual reporting" and "data quality" gap [1] must be solved
architecturally. The literature points to a two-part technical strategy. First, new systems must
align with the established regional platform, DHIS2, which is the WHO-endorsed standard and
has proven its adaptability [4], [5]. This ensures "country ownership and sustainability" [2].
```
Second, the system must use the "Health Level 7 (HL7) Fast Healthcare Interoperability
```
```
Resources (FHIR)" standard [1]. The literature explicitly names FHIR as the "ideal standard" for
```
web and mobile health, as it "can be represented with... JSON/XML/RDF" and allows data to be
"divided into several parts called resources." This machine-to-machine integration is the "best
practice" that eliminates manual data entry, solves the workflow crisis, and ensures data accuracy
at the source [1].
B. Context-Aware Iterative Deployment
A second key insight is that the harsh operational realities of "limited infrastructure" [2],
"untrained staff" [3], and "political instability" [6] mandate a specific methodology. Large-scale
"big bang" rollouts fail. Success, as seen in Vietnam, is an iterative process taking over seven
years [2]. This validates the proposed project's "iterative and incremental development" and
MVP scope. It also confirms that non-functional requirements like "offline functionality" [2] and
an extremely simple UI are non-negotiable for success in the target environment.
C. Data Quality and Workflow Automation
The literature provides a clear "best practice" hierarchy for data entry [1]. While using dropdown
menus is good and barcode scanning is better, the "best" method is "Uploading data from
```
electronic medical records (EMRs) through a web service" and "Using the Health Level-7 (HL7)
```
approach" [1]. This automated, EMR-integrated path should be the primary design goal, as it
simultaneously solves data accuracy, timeliness, and the "heavy workload" of the health worker
[3].
16
D. Predictive Model Requirements
Finally, for the outbreak prediction component, the literature has effectively completed the initial
```
model comparison. State-of-the-art ML/DL models (e.g., LSTMs, XGBoost) are documented to
```
```
have "higher forecast precision" than traditional mathematical (SIR) or statistical (ARIMA)
```
models, which should serve as baselines [7]. The "most robust" predictive power, however,
comes from data fusion: integrating epidemiological data with heterogeneous sources like
"temperature," "precipitation," and social/mobility data [7], [8].
In summary, this review of the literature confirms that the proposed project is not only necessary
to fill a critical data gap in Ethiopia [3], but its proposed architecture, a DHIS2-aligned [4],
FHIR-compliant [1] system using ML-based data fusion [7], is the documented, evidence-based
solution. This informs the direction of the study and provides a direct transition to the system
design and methodology in the following chapters.
Chapter Three: Problem Analysis and Modeling
3.0 Overview
This chapter presents a comprehensive problem analysis and system modeling for the proposed
National Vaccination and Outbreak Monitoring System. The purpose of this chapter is to
critically examine the existing vaccination and disease surveillance system in Ethiopia, identify
its limitations, underlying causes, stakeholders, and impacts, and translate these challenges into
structured system requirements and models.
Problem analysis and system modeling play a critical role in addressing the research problem by
ensuring that the identified public health challenges such as zero-dose children, delayed outbreak
detection, fragmented digital systems, and weak data utilization are systematically transformed
into well-defined functional and non-functional requirements. The resulting models provide a
validated conceptual foundation that guides system design, implementation, and evaluation in
subsequent chapters.
3.1 Existing System and Its Problems
3.1.1 Description of the Existing Vaccination and Surveillance System
Ethiopia’s vaccination and outbreak surveillance system operates through a combination of
paper-based processes and partially digitized platforms. At the community and primary
```
healthcare levels (health posts and health centers), vaccination data are primarily recorded in
```
17
paper immunization registers and child vaccination cards. These records include basic
```
demographic details, administered doses, and appointment dates; however, they are not linked to
```
a centralized, individual-level digital registry.
Aggregate vaccination and service delivery data are periodically summarized and reported
```
through administrative hierarchies (woreda, zonal, regional, and federal levels) using the Health
```
```
Management Information System (HMIS), implemented on the DHIS2 platform. While DHIS2
```
supports national-level reporting and planning, it primarily manages aggregated indicators and
does not provide visibility into individual vaccination histories or real-time service delivery
events.
```
At the community level, the electronic Community Health Information System (eCHIS) has been
```
introduced to digitize household and individual health data. Despite its potential, eCHIS
implementation remains uneven due to limitations in infrastructure, device availability, network
connectivity, and workforce readiness. Furthermore, interoperability between eCHIS and DHIS2
is limited, resulting in parallel reporting, duplication of effort, and increased workload for health
workers.
```
Disease surveillance follows the Integrated Disease Surveillance and Response (IDSR)
```
framework, which relies heavily on manual reporting, phone-based communication, and delayed
compilation of weekly reports. This structure constrains early outbreak detection, particularly in
conflict-affected, mobile, and pastoralist populations where surveillance coverage is weak.
3.1.2 Key Stakeholders of the Existing System
The current vaccination and surveillance ecosystem involves multiple stakeholders:
```
● Healthcare Workers (Health Extension Workers, Nurses, Clinicians): Register
```
children, administer vaccines, record vaccination data, and compile routine reports.
● Health Facility and Woreda Health Offices: Aggregate facility-level data, supervise
service delivery, and coordinate local public health responses.
● Regional Health Bureaus: Monitor performance trends, analyze regional data, and
manage outbreak preparedness and response activities.
```
● Federal Ministry of Health (MoH): Oversees national immunization strategies,
```
surveillance systems, and health information governance.
● Caregivers and Parents: Bring children for vaccination and rely on paper vaccination
cards and verbal reminders.
● Public Health Experts and Surveillance Officers: Analyze surveillance data to detect
outbreaks and guide public health interventions.
18
3.1.3 Problems Identified in the Existing System
A detailed analysis of the existing system reveals several interconnected problems:
● Absence of Individual-Level Digital Vaccination Records: The lack of a centralized
digital registry prevents accurate tracking of children, contributing to zero-dose and
default cases and enabling the occurrence of phantom coverage.
● Latency in Reporting and Outbreak Detection: Paper-based and hierarchical reporting
mechanisms introduce delays that hinder early outbreak detection and timely public
health response.
● Data Quality and Consistency Issues: Manual transcription, inaccurate population
denominators, and duplicated reporting systems reduce data reliability and
decision-making confidence.
● Fragmented Digital Ecosystem: Limited interoperability between DHIS2, eCHIS, and
IDSR results in data silos, redundant data entry, and increased workload for frontline
health workers.
● Inability to Identify and Monitor Silent Districts: Areas with weak or disrupted
surveillance appear disease-free due to lack of reporting rather than absence of disease
transmission.
● Weak Caregiver Engagement Mechanisms: Dependence on verbal reminders and
paper-based cards contributes to missed appointments and high vaccination dropout rates.
● High Workload on Health Workers: Manual reporting and repeated data entry reduce
the time available for service delivery and community outreach.
3.1.4 Impacts of the Identified Problems
The cumulative impact of these problems includes:
● Persistent outbreaks of measles, cholera, and polio despite reported high vaccination
coverage
● Accumulation of zero-dose and under-immunized children
● Delayed and reactive outbreak response mechanisms
● Inefficient allocation of public health resources
● Reduced trust in health data for evidence-based decision-making
19
3.2 Specifying the Requirements of the Proposed Solution
3.2.1 Requirement Elicitation Techniques
The requirements for the proposed system were gathered and documented using multiple
elicitation techniques:
● Review of national health policies, immunization guidelines, and international standards
● Analysis of existing vaccination and surveillance workflows
● Literature review findings presented in Chapter Two
● Observation of vaccination recording and reporting practices
● Stakeholder-oriented analysis focusing on healthcare workers and public health officials
3.2.2 Summary of Stakeholder Needs
Based on the elicitation process, the following key stakeholder needs were identified:
● A centralized, individual-level digital vaccination registry
● Real-time access to vaccination and disease surveillance data
● Automated identification of zero-dose and defaulter children
● Early warning mechanisms for outbreak prediction
● Interoperability with DHIS2 and eCHIS platforms
● SMS-based communication with caregivers
● Reduced reporting workload for frontline health workers
3.3 System Modeling
This section presents models that describe the structure, behavior, and interactions of the
proposed system. Standard system modeling techniques are used to visualize system
requirements, validate stakeholder needs, and guide the system design process.
3.3.1 Functional Requirements
The functional requirements define what the proposed system should do to fulfill stakeholder
needs and project objectives.
20
User Management and Security
● FR1: The system shall support role-based user account creation and management.
● FR2: The system shall authenticate users securely and enforce authorization rules.
● FR3: The system shall enable secure password recovery and administrative account
management.
```
Patient and Caregiver Registration (Core Registry)
```
```
● FR4: The system shall register Patients with complete demographic details (DOB, Sex,
```
```
Location) and link them to a specific Caregiver entity (Name, Phone Number,
```
```
Relationship).
```
```
● FR5: The system shall generate a unique, persistent identifier (UID) for each registered
```
Patient to resolve identity duplication.
● FR6: The system shall maintain a complete digital vaccination history for each Patient.
Immunization and Surveillance Management
● FR7: The system shall automatically generate vaccination schedules based on national
EPI guidelines.
```
● FR8: The system shall record administered vaccine doses with relevant metadata (Batch
```
```
ID, Route, Site).
```
● FR9: The system shall allow authorized users to record vaccination and surveillance data
in offline mode and synchronize with the central server automatically when connectivity
is restored.
```
● FR10: The system shall identify and flag "zero-dose" Patients and "defaulters" (missed
```
```
appointments).
```
```
● FR11: The system shall record active surveillance Observations (e.g., Acute Flaccid
```
```
Paralysis, Rash, Fever) to support disease monitoring.
```
Notifications and Alerts
● FR12: The system shall send SMS reminders to Caregivers for upcoming vaccination
appointments.
● FR13: The system shall send follow-up SMS alerts to Caregivers for missed
appointments.
Predictive Analytics and Decision Support
● FR14: The system shall detect high-dropout or high-risk geographic clusters using spatial
clustering algorithms.
```
● FR15: The system shall ingest and process external Meteorological Data (rainfall,
```
```
temperature) to support outbreak prediction models.
```
21
● FR16: The system shall execute outbreak risk scoring using vaccination,
immunization-status, surveillance, and supported environmental data sources.
● FR17: The system shall visualize outbreak risk levels and "silent districts" through
dashboards and maps.
Reporting and Interoperability
● FR18: The system shall generate configurable reports on immunization and outbreak
indicators.
● FR19: The system shall allow export of reports in standard formats.
● FR20: The system shall comply with HL7 FHIR interoperability standards, specifically
mapping to Patient, Immunization, and Observation resources.
● FR21: The system shall exchange data with DHIS2 and related national platforms.
3.3.2 Non-Functional Requirements
The non-functional requirements define the measurable quality attributes of the proposed
web-based system:
NFR-01: Performance The system shall respond to at least 95% of user requests within 3
seconds under a concurrent load of up to 500 users. Dashboard data refresh shall not exceed 5
seconds under peak load.
NFR-02: Security All data in transit shall be encrypted using TLS 1.2 or higher. Passwords shall
be stored using a secure one-way hashing algorithm with a minimum strength factor of 12. The
```
system shall enforce role-based access control (RBAC) with a minimum of 4 distinct roles.
```
Failed login attempts shall trigger account lockout after 5 consecutive failures.
NFR-03: Usability At least 80% of healthcare worker test participants shall complete core tasks
such as patient registration and vaccine recording without assistance during UAT. The user
interface shall be accessible on screen widths as small as 768px to ensure tablet compatibility.
NFR-04: Reliability The system shall maintain a minimum uptime of 99% measured monthly.
```
Mean Time to Recovery (MTTR) after a system failure shall not exceed 2 hours. The system
```
shall retain data integrity for 100% of records during network interruptions using conflict-free
synchronization.
NFR-05: Scalability The system architecture shall support horizontal scaling to serve at least
5,000 concurrent users without architectural redesign. The database shall handle at least 10
million vaccination records while maintaining query response times under 3 seconds.
22
NFR-06: Interoperability The system shall expose at least 5 HL7 FHIR R4-compliant REST
API endpoints for data exchange. Synchronization with DHIS2 shall complete a batch of 1,000
records within 60 seconds.
NFR-07: Offline Support The system shall support offline data capture for a minimum of 72
hours without connectivity. Upon reconnection, offline records shall be synchronized within 5
minutes for batches of up to 200 records with zero data loss.
3.3.3 Use Case Modeling
This subsection identifies the system actors and core use cases that represent the major
functionalities of the proposed system. The following diagrams and descriptions will be included:
3.3.3.1. Actor Identification
The system involves primary actors, secondary actors, and external systems, each playing a key
role in the operation and functionality of the platform:
● Administrator: Responsible for managing user accounts, configuring system settings,
and generating reports.
● Health Worker: Registers children, records vaccine administration, updates
epidemiological data, and monitors child immunization.
● Public Health Official: Monitors immunization coverage, views outbreak risk maps, and
generates analytical reports.
● Caregiver: Receives notifications for upcoming vaccinations and missed appointments.
```
● SMS Gateway (External System): Facilitates the delivery of automated SMS
```
notifications to caregivers.
```
● DHIS2 (External System): Receives synchronized child health and immunization data
```
for national health reporting.
```
● FHIR System (External System): Supports interoperability by exchanging health data in
```
HL7 FHIR standard format.
23
3.3.3.2. Use Case Identification
The following table lists all identified use cases required to fulfill the functional requirements of the
system.
Table 3.1: System Use Cases and their Descriptions
Use Case ID Use Case Name Brief Description
UC-01 Authenticate User Allows administrators and health workers to
securely log in to the system.
UC-02 Manage User Accounts Enables administrators to create, update, and
manage user roles and permissions.
UC-03 Configure System
Settings
Allows administrators to manage system
configurations, facility mappings, and SMS
gateway settings.
UC-04 Register Patient Enables health workers to record patient
demographic details and link them to a
caregiver.
UC-05 View Immunization
Record
Allows health workers to access complete
longitudinal vaccination histories for a specific
patient.
UC-06 Record Vaccine
Administration
Lets health workers record details of
```
administered vaccines (Batch ID, Route, Site).
```
UC-07 Record Surveillance
Data
```
Captures disease surveillance signals (e.g.,
```
```
AFP, Measles symptoms) and key health
```
indicators.
UC-08 View Analytics
Dashboard
Enables administrators and public health
officials to view KPIs, coverage rates, and
immunization data.
UC-09 View Outbreak Risk
Map
Displays geospatial outbreak risk levels and
"silent districts" for informed decision-making.
24
UC-10 Generate and Export
Reports
Provides the ability to create customized
reports and export them for analysis or
sharing.
UC-11 Generate Vaccination
Schedule
Automatically calculates recommended
vaccination dates based on the patient's DOB
and national EPI guidelines.
UC-12 Sync Offline Data Automatically uploads locally stored records
to the central server when internet connectivity
is restored.
UC-13 Monitor Vaccination
Status
Continuously tracks due and overdue
vaccinations in the background.
UC-14 Identify Defaulters Automatically flags patients who have missed
or delayed their scheduled vaccinations.
UC-15 Send Reminder SMS Automatically notifies caregivers of upcoming
doses via the SMS gateway.
UC-16 Send Missed
Appointment Alert
Sends follow-up alerts to caregivers when a
patient misses a scheduled vaccination.
UC-17 Detect High Defaulter
Clusters
Identifies regions or facilities with unusually
high default rates using spatial analysis.
UC-18 Predict Disease
Outbreak
Uses collected immunization and surveillance
data, with supported environmental
observations, to compute outbreak risk scores.
UC-19 Ingest Meteorological
Data
Fetches rainfall and temperature data from
external APIs to support Cholera prediction
models.
UC-20 Share Data with DHIS2 Synchronizes aggregate and case-based health
data with the national DHIS2 system.
25
UC-21 Exchange Data via
FHIR
Formats and transmits health data in HL7
FHIR standard to ensure interoperability.
3.3.3.3 Use Case Description
Table 3.2: Authenticate User Use Case Description
Field Details
Use Case ID UC-01
Use Case Name Authenticate User
Priority High
Description Allows administrators, health workers, and officials to securely log in to
the system to access functionality based on their assigned role.
Trigger The user opens the mobile application or accesses the web portal URL.
Actors Administrator, Health Worker, Public Health Official
Preconditions User accounts must exist in the database and be in an "Active" state.
Main Flow 1. The user enters their registered email or phone number and password.
2. The system encrypts the input and validates credentials against the
database.
3. The system retrieves the user's role (RBAC) and permissions.
4. The system generates a secure session token (JWT).
5. Users are redirected to the dashboard specific to their role.
26
Alternate Flow A1: Invalid Credentials
1. The system displays "Invalid username or password".
2. Users are prompted to retry.
```
A2: Account Locked
```
1. If failed attempts > 3, the system locks the account.
2. Users must contact the Administrator for unlock.
Postcondition The user is successfully logged in with an active session.
Table 3.3: Manage User Accounts Use Case Description
Field Details
Use Case ID UC-02
Use Case Name Manage User Accounts
Priority Medium
Description Enables the Administrator to create, update, deactivate, and assign roles to
```
system users (e.g., onboarding new Health Workers).
```
Trigger Administrator selects "User Management" from the admin console.
Actors Administrator
Preconditions Administrator is logged in with valid privileges.
Main Flow 1. Admin selects "Create New User".
2. Admin enters user details (Name, Role, Assigned Facility, Phone).
3. The system validates that the email/phone is unique.
4. The system creates the account with "Inactive" status.
5. The system sends a welcome email/SMS with a temporary password.
Alternate Flow A1: Duplicate User
1. The system detects existing email.
2. System displays error "User already exists" and halts creation.
27
Postcondition A new user record is created in the database.
Table 3.4: Configure System Settings Use Case Description
Field Details
Use Case ID UC-03
Use Case Name Configure System Settings
Priority Low
Description Allows configuration of global system variables, such as Facility
mappings, SMS Gateway API keys, and EPI Schedule rules.
Trigger Administrator accesses the "System Settings" menu.
Actors Administrator
Preconditions Administrator privileges required.
```
Main Flow 1. Admin modifies a specific setting (e.g., updates the default "Measles 2"
```
```
due date logic).
```
2. System validates the input format (e.g., checks API key format).
3. Admin clicks "Save Configuration".
4. The system applies changes globally to the backend logic.
Alternate Flow A1: Validation Failure
1. System test-pings the external service (e.g., SMS Gateway).
2. If the connection fails, the system rejects the save and shows an error.
Postcondition System configuration parameters are updated.
Table 3.5: Register Patient Use Case Description
Field Details
Use Case ID UC-04
28
Use Case Name Register Patient
Priority Critical
Description Registers a new patient entity and links them to a caregiver, generating a
```
persistent Unique Identifier (UID) to prevent duplicate records.
```
Trigger Health Worker selects "New Registration" on the device.
Actors Health Worker
```
Preconditions Health Worker is logged in (Offline mode is supported).
```
```
Main Flow 1. HW enters Patient details (Name, DOB, Sex, Woreda/Kebele).
```
2. HW enters Caregiver details (Name, Phone Number, Relationship).
3. The system validates required fields and records any offline client
identifier for later conflict handling.
4. The system generates a UID (e.g., ETH-1001-A).
5. The system creates Patient and Caregiver records linked together.
6. The system initializes immunization status and applicable disease
schedules.
Alternate Flow A1: Duplicate Suspected
1. The system displays a list of similar existing records.
2. HW confirms if it is the same child.
3. If yes, the system redirects to the existing record (merges data).
Postcondition The patient is registered with a UID and an active vaccination schedule.
Table 3.6: View Immunization Record Use Case Description
Field Details
Use Case ID UC-05
Use Case Name View Immunization Record
29
Priority High
Description Retrieves and displays the longitudinal vaccination history and upcoming
schedule for a specific patient.
Trigger Health Worker searches for a patient by UID, Name, or Caregiver Phone.
Actors Health Worker
Preconditions Patients must be previously registered in the system.
Main Flow 1. HW scans the patient's QR code or enters the UID.
2. The system fetches the full patient profile from the local or central DB.
3. The system displays the "Vaccination Card" view (Doses Given vs.
```
Due).
```
4. The system highlights any "Overdue" vaccines in red and "Due Today"
in yellow.
Alternate Flow A1: Patient Not Found
1. System search returns no results.
2. System prompts HW to "Register New Patient" (triggers UC-04).
Postcondition The patient's full medical record is displayed to the user.
Table 3.7: Record Vaccine Administration Use Case Description
Field Details
Use Case ID UC-06
Use Case Name Record Vaccine Administration
Priority Critical
Description Records the administration of a vaccine dose, including batch number and
injection site, updating the patient's history.
Trigger Health Worker clicks "Record Dose" on an open patient profile.
30
Actors Health Worker
Preconditions The patient record is open and the vaccine is due or overdue.
```
Main Flow 1. HW selects the specific vaccine (e.g., OPV 1, Measles 1).
```
2. HW enters the administration date (defaults to current date).
3. HW scans or types the Vaccine Batch ID.
4. The system validates the Batch ID against inventory.
5. The system saves the record locally (if offline) or to the server.
6. The system calculates the next due date based on EPI rules.
Alternate Flow A1: Invalid Batch ID
1. The system displays "Invalid or Expired Batch".
2. HW must correct ID or select " wastage".
```
A2: Offline Mode
```
1. Record saved to local device storage.
2. Added to the "Pending Sync" queue (see UC-12).
```
Postcondition Vaccine status updates to "Administered"; next dose is scheduled.
```
Table 3.8: Record Surveillance Data Use Case Description
Field Details
Use Case ID UC-07
Use Case Name Record Surveillance Data
Priority High
```
Description Captures adverse events following immunization (AEFI) or disease
```
```
symptoms (e.g., AFP, rash) for outbreak monitoring.
```
Trigger Health Worker selects "Report Issue" or "Surveillance Form".
Actors Health Worker
Preconditions The patient is registered.
31
```
Main Flow 1. HW selects the condition type (e.g., Acute Flaccid Paralysis).
```
2. HW enters date of onset, clinical symptoms, and temperature.
3. The system flags the patient record for follow-up.
4. The system generates a FHIR Observation resource.
5. The system triggers an immediate alert to the District Health Office.
Alternate Flow A1: Connectivity Failure
1. Alert is queued with a "High Priority" tag.
2. Sent immediately when the network restores.
Postcondition A surveillance signal is logged, and an alert is sent to officials.
Table 3.9: View Analytics Dashboard Use Case Description
Field Details
Use Case ID UC-08
Use Case Name View Analytics Dashboard
Priority Medium
```
Description Displays aggregated Key Performance Indicators (KPIs) like Coverage
```
Rate, Dropout Rate, and Zero-Dose count.
Trigger Public Health Official logs in or clicks the "Dashboard" tab.
Actors Public Health Official, Administrator
Preconditions Users have "Viewer" or "Admin" permissions.
```
Main Flow 1. The user selects the geographic level (National, Region, Woreda).
```
2. The system queries the database for aggregated statistics.
3. System renders visualizations (Bar charts for coverage, Line charts for
```
trends).
```
4. User filter data by time period (e.g., "Last Quarter").
Alternate Flow A1: No Data Available
1. The system displays "No reports received for this criteria".
32
Postcondition An interactive dashboard is displayed to the user.
Table 3.10: View Outbreak Risk Map Use Case Description
Field Details
Use Case ID UC-09
Use Case Name View Outbreak Risk Map
Priority Critical
Description Visualizes geographic areas at high risk of disease outbreak based on the
predictive machine learning model.
Trigger Official selects "Risk Map" from the navigation menu.
Actors Public Health Official
```
Preconditions The Prediction Model (UC-18) has run successfully.
```
Main Flow 1. The user loads the map interface.
2. The system overlays a color-coded risk heatmap (Red = High Risk).
3. System highlights "Silent Districts" (Gray) where data is missing.
4. Users click a specific district to view contributing factors (e.g., "Low
```
Coverage + High Rainfall").
```
Alternate Flow A1: Map Service Unavailable
1. The system displays a tabular list of high-risk districts as a fallback.
Postcondition User views actionable geospatial risk data.
Table 3.11: Generate and Export Reports Use Case Description
Field Details
Use Case ID UC-10
33
Use Case Name Generate and Export Reports
Priority Medium
Description Generates standard tabular reports for administrative reporting and
compliance.
Trigger Administrator or Official clicks "Reports".
Actors Administrator, Public Health Official
Preconditions None.
```
Main Flow 1. User selects Report Type (e.g., "Monthly Immunization Summary").
```
2. User sets date range and specific facility filters.
3. The system generates a preview of the report.
4. The user clicks "Export PDF" or "Export CSV".
Alternate Flow A1: Generation Timeout
1. The system notifies the user "Report is processing, link will be
emailed".
Postcondition The report file is downloaded to the user's device.
Table 3.12: Generate Vaccination Schedule Use Case Description
Field Details
Use Case ID UC-11
Use Case Name Generate Vaccination Schedule
Priority Critical
Description Automatically calculates and assigns specific due dates for all required
```
vaccines based on the patient's Date of Birth (DOB) and the National
```
```
Expanded Programme on Immunization (EPI) guidelines.
```
34
```
Trigger Automatic: Immediately after a new patient is registered (UC-04).
```
```
Automatic: Re-triggered if the EPI schedule configuration is updated
```
```
(UC-03).
```
Actors System Rule Engine
Preconditions A patient record exists with a valid Date of Birth.
Main Flow 1. The system retrieves the patient's DOB.
2. The system loads the active EPI Rule Set (e.g., BCG = Birth, Penta1 =
```
DOB + 6 weeks, Measles = DOB + 9 months).
```
3. The system calculates the specific calendar due date for each vaccine
dose.
4. The system inserts records into the VaccinationSchedule table with
status "Pending".
5. The system sorts the schedule chronologically for display.
Alternate Flow A1: Premature Birth/Medical Exception
1. If "Medical Contraindication" is flagged during registration.
2. System adjusts specific vaccine dates or marks them as "Exempt" based
on configured medical rules.
Postcondition The patient has a complete, date-specific roadmap of future vaccination
appointments.
Table 3.13: Sync Offline Data Use Case Description
Field Details
Use Case ID UC-12
Use Case Name Sync Offline Data
Priority Critical
Description Synchronizes locally cached patient and immunization data with the
central server when internet connectivity is available.
35
Trigger Automatic: Network connection restored.
```
Manual: User clicks "Sync Now" button.
```
```
Actors Health Worker (System Assisted)
```
```
Preconditions Pending records exist in the local browser storage (IndexedDB).
```
Main Flow 1. Application detects active internet connection.
2. App retrieves all "Pending" records from local storage.
3. The app sends a data batch to the server API via secure POST.
4. Server validates data and commits to the central database.
5. Server returns an Acknowledgement (ACK).
6. The app marks local records as "Synced" and clears the upload queue.
Alternate Flow A1: Server Conflict
1. Server rejects a record (e.g., "Update conflict").
2. The app flags the record for manual review by the Health Worker.
Postcondition Local and Central databases are consistent.
Table 3.14: Monitor Vaccination Status Use Case Description
Field Details
Use Case ID UC-13
Use Case Name Monitor Vaccination Status
Priority High
Description A background process that continuously tracks the vaccination schedule
for every registered patient to determine if they are Due, Overdue, or
Up-to-Date.
Trigger Automatic: scheduled Celery reminder, defaulter, and SMS dispatch tasks.
Actors System Scheduler
36
Preconditions Patients exist with active vaccination schedules.
Main Flow 1. The system scans all active patient records.
2. The system compares the current date against the "Next Due Date" for
pending vaccines.
3. If CurrentDate == DueDate - 24 hours, tag as "Due Soon".
4. If CurrentDate > DueDate, tag as "Overdue".
5. The system updates the status flags in the database.
Alternate Flow None.
Postcondition All patient vaccination statuses are current for the day.
Table 3.15: Identify Defaulters Use Case Description
Field Details
Use Case ID UC-14
Use Case Name Identify Defaulters
Priority Critical
Description Automatically identifies patients who have missed a scheduled vaccination
```
by a specific threshold (e.g., > 7 days) and flags them for intervention.
```
```
Trigger Automatic: Runs immediately after UC-13 (Monitor Status).
```
Actors System Scheduler
Preconditions Vaccination statuses have been updated.
Main Flow 1. System queries for records tagged "Overdue".
2. The system checks the duration of delay.
3. If Delay > 7 Days, the system changes status to "Defaulter".
4. The system adds the patient to the "Defaulter Tracking List" for Health
```
Extension Workers (HEWs).
```
Alternate Flow None.
Postcondition The default list is populated for the day's outreach tasks.
37
Table 3.16: Send Reminder SMS Use Case Description
Field Details
Use Case ID UC-15
Use Case Name Send Reminder SMS
Priority High
Description Sends automated SMS notifications to Caregivers reminding them of
```
upcoming vaccination appointments (e.g., 24 hours before due date).
```
```
Trigger Automatic: Daily batch job (e.g., 8:00 AM).
```
```
Actors System Scheduler, SMS Gateway (External)
```
```
Preconditions The patient is tagged "Due Soon" (from UC-13) and Caregiver has a phone
```
number.
Main Flow 1. The system retrieves a list of patients due in 24 hours.
2. The system looks up Caregiver phone number and preferred language.
3. The system constructs the message (e.g., "Reminder: [Name] is due for
```
vaccine tomorrow.").
```
4. The system pushes messages to SMS Gateway.
5. The system logs the notification as "Sent".
Alternate Flow A1: Gateway Failure
1. SMS Gateway returns error.
2. The system marks the notification as "Pending Retry".
Postcondition Caregivers are notified of upcoming appointments.
Table 3.17: Send Missed Appointment Alert Use Case Description
Field Details
Use Case ID UC-16
38
Use Case Name Send Missed Appointment Alert
Priority High
Description Sends an urgent follow-up SMS to Caregivers when a vaccination
appointment is missed, encouraging immediate action.
Trigger Automatic: Triggered when a patient status changes to "Overdue".
```
Actors System Scheduler, SMS Gateway (External)
```
Preconditions Patient status is "Overdue".
Main Flow 1. The system identifies patients who missed their appointment yesterday.
2. System constructs an alert message (e.g., "Alert: [Name] missed a
```
vaccine. Please visit the health center immediately.").
```
3. The system pushes messages to SMS Gateway.
4. The system logs the alert in the patient's history.
Alternate Flow A1: Invalid Phone Number
1. System logs "Delivery Failed".
2. The system adds patient to "Physical Trace" list for HEWs.
Postcondition Missed appointment alerts are dispatched.
Table 3.18: Detect High Defaulter Clusters Use Case Description
Field Details
Use Case ID UC-17
Use Case Name Detect High Defaulter Clusters
Priority Medium
Description Analyzes spatial data to identify villages or woredas with unusually high
```
rates of vaccine defaulters (Hotspots).
```
39
Trigger Automatic: Weekly analytics job.
Actors System Analytics Engine
Preconditions Sufficient data exists in the Defaulter table.
```
Main Flow 1. The system aggregates default counts by location (Woreda/Kebele).
```
2. System calculates Defaulter Rate (%) per location.
3. The system runs a spatial clustering algorithm (e.g.,
```
DBSCAN/K-Means).
```
4. System flags locations with rate > Threshold (e.g., 10%) as "High Risk
Clusters".
Alternate Flow None.
Postcondition Hotspot clusters are identified and highlighted on the dashboard.
Table 3.19: Predict Disease Outbreak Use Case Description
Field Details
Use Case ID UC-18
Use Case Name Predict Disease Outbreak
Priority Critical
Description Runs configured outbreak risk scoring, using the heuristic baseline or
optional ML source, based on immunization status, surveillance reports,
and supported environmental observations.
Trigger Automatic: Daily or On-Demand by Official.
Actors System Analytics Engine, ML Model Service
Preconditions Health, immunization-status, surveillance, and supported environmental
data are available.
40
```
Main Flow 1. The system fetches the latest health data (Dropout rates, Zero-dose
```
```
counts).
```
2. The system fetches the latest environmental data (Rainfall, Temp).
3. The system feeds features into the pre-trained ML model.\
4. The model outputs a Risk Probability Score (0.0 - 1.0) for each district.
5. The system stores scores for the Risk Map (UC-09).
Alternate Flow A1: Insufficient Data
1. System flags the district as "Silent" (Unknown Risk).
Postcondition Risk scores are updated for all districts.
Table 3.20: Ingest Meteorological Data Use Case Description
Field Details
Use Case ID UC-19
Use Case Name Ingest Meteorological Data
Priority Medium
```
Description Fetches external weather data (rainfall, temperature) which are key
```
variables for predicting waterborne diseases like Cholera.
```
Trigger Automatic: Scheduled job (e.g., every 6 hours).
```
Actors System Scheduler, External Weather API
Preconditions API keys for weather service are valid.
```
Main Flow 1. The system requests weather data for monitored coordinates (Woredas).
```
2. External API returns JSON data (Precipitation, Max Temp).
3. The system parses and normalizes the data.
4. The system stores records in the "Environmental Factors" database
table.
41
Alternate Flow A1: API Downtime
1. System retries 3 times.
2. If failed, logs error and uses last known values for prediction.
Postcondition The latest weather data is available for the prediction engine.
Table 3.21: Share Data with DHIS2 Use Case Description
Field Details
Use Case ID UC-20
Use Case Name Share Data with DHIS2
Priority High
Description Synchronizes aggregate health indicators and case-based data with the
national DHIS2 platform to ensure regulatory compliance.
```
Trigger Automatic: Weekly sync schedule (or Manual trigger).
```
Actors System Interoperability Service, DHIS2 Platform
Preconditions DHIS2 API endpoint is reachable.
Main Flow 1. The system identifies new records created since the last sync.
2. The system maps internal data fields to DHIS2 Data Elements.
3. The system converts data to DHIS2-compatible JSON format.
4. The system pushes data to the DHIS2 Import API.
5. DHIS2 returns an Import Summary.
6. System logs the sync status.
Alternate Flow A1: Validation Error
1. DHIS2 rejects specific records (e.g., "Invalid Org Unit").
2. System logs error details for Admin review.
Postcondition The national DHIS2 system is updated with the latest local data.
Table 3.22: Exchange Health Data via FHIR Use Case Description
42
Field Details
Use Case ID UC-21
Use Case Name Exchange Health Data via FHIR
Priority High
Description Enables the system to exchange clinical data with other external electronic
```
medical record (EMR) systems by mapping internal data to the HL7 FHIR
```
```
(Fast Healthcare Interoperability Resources) standard.
```
Trigger Automatic: Scheduled data exchange.
```
External: Request received from an authorized external system.
```
Actors System Interoperability Service, External EMR/EHR Systems
Preconditions External system is authenticated and authorized to access the API.
```
Main Flow 1. System receives a request for patient data (or triggers a push event).
```
2. System retrieves the relevant internal records (Demographics,
```
Vaccinations, Adverse Events).
```
3. System maps internal entities to FHIR Resources:
- Patient Entity -Patient resource.
- Vaccination Record - Immunization resource.
- Surveillance Signal - Observation resource.
4. The system bundles resources into a JSON FHIR Bundle.
5. The system transmits the bundle via the REST API endpoint.
6. The system logs the transaction for audit purposes.
Alternate Flow A1: Schema Validation Failure
1. If a mandatory FHIR field is missing (e.g., Patient Gender), the system
logs a "Mapping Error".
2. The specific record is skipped, and the error is flagged for admin
review.
Postcondition Health data is shared in a standardized, globally recognized format.
43
3.3.3.4. Use Case Diagram
Figure 3.1: Use Case Diagram of the National Vaccination and Outbreak Monitoring System
3.3.4 Dynamic Models of the System
44
Dynamic models are used to represent the behavior of the system over time, illustrating
interactions, workflows, and state transitions in response to events.
3.3.4.1 Sequence Diagram
This section presents the dynamic behavioral modeling of the National Vaccination and Outbreak
Monitoring System. The Sequence Diagrams detailed below illustrate how these functions are executed
over time.
These diagrams depict the interactions between system actors, internal system objects , and external
entities. They provide a granular view of the message flow, data exchange protocols, and control logic.
The sequence diagrams are organized into six functional groups, corresponding to the system's core
```
modules:
```
1. User Management and Security
This operation describes the secure onboarding and authentication lifecycle of system users. It
illustrates how an Administrator creates a role-based account, how the system validates login
credentials against the central user database, how repeated failed attempts can lock an account
according to the configured threshold, and how password recovery is handled through the
configured email or SMS channel.
45
Figure 3.2: Sequence Diagram – User Management and Security
2. Patient and Caregiver Registration
This operation describes the process of registering a caregiver-linked patient record while
preserving data integrity. It shows the workflow where a Health Worker saves caregiver details,
submits patient demographics, receives a system-generated persistent UID, and initializes
immunization status and disease schedule records. The model also reflects offline synchronization
through local client record identifiers and item-level conflict handling.
46
Figure 3.3: Sequence Diagram – Patient and Caregiver Registration
3. Immunization and Surveillance Management
This operation describes the "offline-first" clinical workflow designed for low-resource settings. It
```
details how a Health Worker records vaccination doses and surveillance observations (like fever) locally
```
on their device. The diagram then traces the synchronization process: detecting connectivity, uploading
pending records to the central database, and automatically triggering the scheduler engine to calculate the
next due date based on national EPI guidelines.
47
Figure 3.4: Sequence Diagram – Immunization and Surveillance Management
4. Notifications and Alerts
This operation describes the automated background workflow that supports patient retention. It
depicts daily Celery tasks that queue reminder messages for doses due today and
missed-appointment alerts for overdue or defaulter schedule slots. A separate dispatch task sends
queued SMS messages through the configured gateway and records retry or failure status when
delivery cannot be completed.
48
Figure 3.5: Sequence Diagram – Notifications and Alerts
5. Predictive Analytics and Decision Support
This operation describes the decision-support pipeline. It illustrates how a Public Health Official
starts a prediction run, how the backend builds a live snapshot from patients, immunization
schedules, administered doses, and recent surveillance reports, and how the prediction service stores
risk scores using the heuristic baseline or optional ML sources. Meteorological observations are
stored separately as supporting data for future model expansion.
49
Figure 3.6: Sequence Diagram – Predictive Analytics and Decision Support
6. Reporting and Interoperability
This operation describes the reporting and data-exchange pipeline required for national
compliance. It shows configurable report jobs for PDF or CSV outputs, direct synchronization of
unsynced immunization events with DHIS2, and separate HL7 FHIR endpoints that expose Patient,
Immunization, and Observation resources for interoperable exchange.
50
Figure 3.7: Sequence Diagram – Reporting and Interoperability
3.3.4.2 State Machine Diagram
1. User Account Lifecycle
This operation describes the security and session status of a system user. It illustrates the transition from
account creation to active usage, including the lockout logic that moves an account to a Locked state after
repeated failed login attempts according to the configured threshold. It also details normal transitions
between active, idle, and password-reset states during secure system use.
51
Figure 3.8: State Machine Diagram – User Account Lifecycle
2. Patient Registration Flow
This operation describes the identity verification logic required during the registration process to prevent
"phantom coverage." It traces the lifecycle of a patient record from a temporary "Draft" state to a
"Verifying" state, where the system checks against the central database. The diagram shows the critical
```
decision point: if a duplicate is found, the record is rejected; if unique, it transitions to "Registered" and is
```
permanently saved.
52
Figure 3.9: State Machine Diagram – Patient Registration Flow
3. Vaccination Appointment Lifecycle
```
This operation describes the clinical timeline of a single vaccine dose (e.g., Measles 1) from the moment it
```
is scheduled. It models the time-based transitions that move a dose from "Due" to "Overdue" and finally
to "Defaulter status" if too much time passes. Crucially, it illustrates the "Offline-First" capability,
showing how an administered dose can be "Stored Locally" on a device before eventually transitioning to
53
the "Synced" state when internet connectivity is restored.
Figure 3.10: State Machine Diagram – Vaccination Appointment Lifecycle
54
4. SMS Notification Flow
This operation describes the automated lifecycle of a caregiver notification. It shows messages being
queued by scheduled Celery reminder or defaulter tasks, dispatched through the SMS gateway, and
updated as sent, pending retry, or failed. The diagram highlights resilience through bounded retry handling
and audit-visible delivery status.
Figure 3.11: State Machine Diagram – SMS Notification Flow
5. Outbreak Alert Logic
This operation describes the surveillance workflow that transforms raw data into actionable alerts. It
illustrates how the system continuously moves between "Monitoring" and "Processing" as new data
```
arrives. It details the decision logic where the predictive model calculates a risk score; if the score exceeds
```
a threshold, the state elevates to "Potential Alert," requiring verification by an official before being
confirmed as an "Outbreak."
55
Figure 3.12: State Machine Diagram – Outbreak Alert Logic
6. Data Export (Interoperability) Flow
This operation describes the background process responsible for reporting and interoperability. It traces
configurable report generation, direct synchronization of immunization events with DHIS2, and separate
FHIR resource exposure. The diagram emphasizes queued processing, audit logging, and error handling
for failed external exchange.
56
Figure 3.13: State Machine Diagram – Data Export and Interoperability Flow
3.3.4.3 Activity Diagram
1. Activity Diagram for User Management and Security
This diagram illustrates the workflow for managing user accounts, authentication, and security features. It
starts with user registration or login attempts, includes decision points for authentication and
authorization, and handles password recovery. The process ensures role-based access and secure
administrative oversight, incorporating role-based account creation, JWT session handling, account
lockout behavior, audit logging, and password recovery.
57
Figure 3.14: Activity Diagram – User Management and Security
2. Activity Diagram for Patient and Caregiver Registration
This diagram depicts the core registry process for registering patients and linking them to
caregivers. It includes steps for capturing demographic details, generating unique IDs to prevent
duplication, and maintaining vaccination history. Based on register patient with demographics
and link to caregiver, generate UID, and maintain digital vaccination history . Non-functional
```
aspects like security (encryption) and usability (intuitive UI) are implied in validation steps.
```
58
Figure 3.15: Activity Diagram – Patient and Caregiver Registration
3. Activity Diagram for Immunization and Surveillance Management
This diagram covers the management of immunization schedules, recording doses, surveillance
observations, and flagging issues like zero-dose or defaulters. It includes offline capabilities for
data entry. Derived from generating schedules, record doses with metadata, offline recording and
sync, flag zero-dose/defaulters, and record surveillance observations. Reliability and scalability
are considered in sync mechanisms.
Figure 3.16: Activity Diagram – Immunization and Surveillance Management
4. Activity Diagram for Notifications and AlertsThis diagram focuses on sending
automated SMS notifications for appointments and follow-ups. It triggers based
on schedules and missed events, aiming to reduce dropouts. SMS reminders for
upcoming appointments and follow-up alerts for missed appointments are also
```
represented. Performance (fast response) and infrastructure dependence (GSM
```
```
network) are key non-functional considerations, with fallbacks for delivery
```
59
failures.
Figure 3.17: Activity Diagram – Notifications and Alerts
5. Activity Diagram for Predictive Analytics and Decision Support
60
This diagram outlines how the system reads operational data, runs persisted outbreak risk
scoring, stores risk-score and alert records, and visualizes risks through dashboards. It reflects the
implemented heuristic baseline, optional ML import or service modes, and the separate storage of
meteorological observations for future model support.
Figure 3.18: Activity Diagram – Predictive Analytics and Decision Support
6. Activity Diagram for Reporting and Interoperability
This diagram shows report queuing, report download, DHIS2 synchronization, and FHIR
resource exchange while preserving interoperability and auditability. It distinguishes configurable
report generation from direct DHIS2 event synchronization and from FHIR resource mapping for
Patient, Immunization, and Observation records.
Figure 3.19: Activity Diagram – Reporting and Interoperability
3.3.4.4 Collaboration Diagram
The Collaboration Diagram of the System illustrates how various actors, system modules, and
external systems interact to achieve the core functions of the platform. Unlike a Use Case
Diagram, which shows what the system does, the Collaboration Diagram emphasizes how the
objects communicate to complete a process, including the sequence of messages exchanged.
This diagram highlights the interactions among:
61
● Human actors who initiate actions or receive notifications:
○ Administrator: Manages user accounts, system configuration, and generates
reports.
○ Health Worker: Registers children, records vaccinations, and updates
epidemiological data.
○ Public Health Official: Monitors vaccination coverage, views outbreak risk maps,
and analyzes reports.
○ Caregiver: Receives automated reminders and alerts regarding their child’s
vaccination schedule.
● System modules that process and store data:
○ Patient registration Module : Registers new patient and stores demographic
details.
○ Vaccination Module : Manages vaccination schedules and records administered
vaccines.
○ Defaulter Monitoring Module : Detects children who missed scheduled vaccines.
○ Outbreak Prediction & Alert Module : Predicts potential disease outbreaks and
generates alerts.
○ Epidemiology & Analytics Module : Aggregates health data and visualizes KPIs.
○ Report Generation Module : Generates and exports reports.
○ Notification Service : Sends reminders and alerts to caregivers.
○ System Configuration & User Management Modules : Administer system settings
and user accounts.
62
Figure 3.20: Collaboration Diagram of the National Vaccination and Outbreak Monitoring
System
igure 3.20: Collaboration Diagram of the National Vaccination and Outbreak Monitoring System
3.5 Model Validation
Model validation was conducted to ensure that the problem analysis, requirements specification,
and system models accurately represent real-world conditions, stakeholder needs, and the
63
objectives of the study. Validation helps confirm that the proposed system is feasible, complete,
and logically consistent before proceeding to detailed system design and implementation.
3.5.1 Validation with Stakeholders
The identified requirements and conceptual models were reviewed against stakeholder
expectations, national immunization strategies, and digital health transformation priorities. This
validation process focused on ensuring that the proposed system functionalities address the
practical challenges faced by healthcare workers, public health officials, and caregivers.
Particular attention was given to the relevance of features related to zero-dose identification,
SMS-based caregiver engagement, interoperability with existing systems, and outbreak
prediction capabilities. Feedback from domain knowledge, literature evidence, and policy
documents was used to refine requirements and confirm that the proposed solution is both
contextually appropriate and operationally feasible within the Ethiopian public health
environment.
3.5.2 Consistency and Completeness Verification
Consistency and completeness verification was performed by mapping the identified problems in
Section 3.1 to the corresponding functional and non-functional requirements and ensuring
alignment with the objectives defined in Chapter One. Each major system function is directly
traceable to a specific problem or stakeholder need, ensuring that no critical requirements are
omitted. Furthermore, the proposed system models collectively represent all key actors,
workflows, interactions, and quality attributes of the system. This verification confirms that the
system models are internally consistent, logically coherent, and sufficiently comprehensive to
support subsequent system design, implementation, and evaluation phases.
64
CHAPTER FOUR: SYSTEM DESIGN
4.1 Overview
System design is an important stage in the development of the proposed National Vaccination
```
and Outbreak Monitoring System (NVOMS). In this phase, the requirements identified in
```
Chapter Three are transformed into a structured plan that can be implemented. It describes how
the system will be organized, how different components will interact, and how the required
functionalities will be achieved.
The main purpose of this design is to provide a clear framework for how the system will operate.
It explains how data will move between different parts of the system and how users will interact
with it. Considering the challenges in Ethiopia’s public health system, such as fragmented data
sources, delays in detecting outbreaks, and the existence of zero-dose populations, the system
must be designed to be reliable, scalable, and suitable for real-world conditions.
In this project, a modular and service-oriented approach is used. The system is divided into
different layers, including data collection, processing, analysis, and presentation. This separation
makes the system easier to manage and allows future improvements to be made without affecting
```
the entire system. It also supports the development of a Minimum Viable Product (MVP), which
```
can be expanded later.
To improve accessibility, the system includes both web-based interfaces and SMS-based
communication. This is especially important in areas where internet connectivity is limited. The
design also considers integration with existing health information systems such as DHIS2 and
65
eCHIS. Standard data exchange protocols, particularly HL7 FHIR, are used to enable smooth
communication between systems and avoid duplication of data.
Another important feature of the system is the inclusion of predictive analytics. By using
machine learning models and external data sources such as weather information, the system aims
to support early detection of disease outbreaks and better decision-making.
Overall, this chapter presents a system design that focuses on both technical requirements and the
practical conditions of the healthcare system in Ethiopia.
4.2 Specifying the Design Goals
The design goals of the system are based on the project objectives, user needs, and system requirements
identified earlier. These goals guide the design decisions and help ensure that the system performs
effectively in practice.
4.2.1 Performance
Performance is an important consideration because the system needs to provide timely information for
decision-making. Users should be able to access data quickly, and the system should respond without
significant delays.
To achieve this, efficient database queries and optimized APIs are considered in the design. In addition,
some processes, such as sending SMS notifications and monitoring vaccination status, are handled in the
background so that they do not affect the user experience.
4.2.2 Scalability
The system is expected to grow over time, from a small prototype to a larger system that may be used at a
national level. For this reason, scalability is an important design goal.
The modular structure of the system allows different components to be scaled independently. For
example, the database and analytics components can be expanded as the amount of data increases.
Cloud-based technologies and containerization tools such as Docker can also be used to support system
expansion.
66
4.2.3 Security
Since the system deals with sensitive health data, security is a major concern. Appropriate measures are
included in the design to protect data from unauthorized access.
These measures include user authentication, role-based access control, and data encryption. Secure
communication between system components is also considered, for example through token-based
authentication methods. In addition, audit logs are used to track system activities and improve
accountability.
4.2.4 Availability and Reliability
The system should be available whenever it is needed and should operate reliably even in challenging
conditions. This is particularly important in areas with limited infrastructure.
One important feature is offline functionality, which allows users to collect data even when there is no
internet connection. The data can then be synchronized when connectivity is restored. Error handling and
system monitoring are also included to help detect and resolve issues quickly.
4.2.5 Usability
The system is designed to be easy to use, especially for health workers who may have limited technical
experience. The interface should be simple and clear, allowing users to complete tasks with minimal
effort.
Key features include a consistent layout, reduced data entry requirements, and visual dashboards that
make information easier to understand. The system is also designed to work on different devices,
including mobile phones.
4.2.6 Interoperability
Interoperability ensures that the system can work with other existing health information systems. This is
important to avoid duplication and improve data sharing.
The use of HL7 FHIR standards allows structured and consistent data exchange between systems such as
DHIS2 and eCHIS. This makes it easier to integrate the system into the current healthcare infrastructure.
4.2.7 Maintainability and Extensibility
The system is designed in a way that makes it easy to update and improve over time. The modular
structure allows individual components to be modified without affecting the whole system.
This also makes it possible to add new features, such as additional analytics tools, in the future without
major changes to the system.
4.2.8 Data Accuracy and Quality
67
Accurate data is essential for effective decision-making. The system includes validation mechanisms to
reduce errors during data entry.
Features such as unique patient identifiers and automated reminders help ensure that records are complete
and consistent. This helps address issues like inaccurate reporting.
4.2.9 Support for Predictive Analytics
The system is designed to support predictive analysis of disease outbreaks. By integrating machine
learning models and external data sources, the system can identify patterns and provide early warnings.
This allows health officials to take preventive actions rather than only reacting after outbreaks occur.
4.3. System Design
This section presents the detailed system design of the National Vaccination and Outbreak
```
Monitoring System (NVOMS) for Ethiopia, following the Layered Service-Oriented Architecture
```
```
(SOA) pattern. The design is structured to meet all functional and non-functional requirements
```
while ensuring scalability, interoperability, security, and usability within Ethiopia’s public health
context.
4.3.1 Proposed Software Architecture
The National Vaccination and Outbreak Monitoring System adopts a 4-Tier Layered
```
Service-Oriented Architecture (SOA), combining the modularity and reusability of SOA with the
```
structured separation of concerns in N-tier architecture. This hybrid approach is well suited for a
health information system that must support diverse user roles, real-time operations, predictive
analytics, and future integration with national systems such as DHIS2 and eCHIS.
A. Architecture Overview
The architecture is divided into four sequential tiers, each with a distinct responsibility. Data
flows top-down from user-facing interfaces through business logic services, into persistent
storage, and out to external national systems. All inter-tier communication uses secured REST
APIs and standard protocols.
Tier 1 — Presentation Layer
The Presentation Layer contains all user-facing interfaces. It is the entry point through which all
actors interact with the system.
Component Description Technologies
68
Web Dashboard Role-based dashboards for Health
Workers, Public Health Officials, and
Administrators. Displays vaccination
KPIs, outbreak risk maps, defaulter lists,
and analytics.
React / Next.js, Tailwind
CSS, Chart.js, D3.js
SMS Channel Automated outbound reminders and
missed-appointment alerts for caregivers.
Works on any GSM device with no app
installation required.
Ethiotelecom
Offline-First
PWA
Allows Health Extension Workers to
register patients and record doses without
connectivity. Data is queued in the browser
and auto-synced when internet is restored.
Progressive Web App,
IndexedDB, Service
Worker, Background Sync
Tier 2 — Application Layer
The Application Layer contains all business logic, implemented as six independent
```
microservices. All services are built on Django(Python) and communicate via secured REST
```
APIs authenticated with JWT bearer tokens.
Service Description Technologies
User Management
Service
Handles account creation, secure login,
```
role-based access control (RBAC), JWT
```
token issuance, account lockout after 3
failed attempts, and full audit logging.
Django, Django REST
Framework,
djangorestframework-simpl
ejwt
Vaccination
Tracking Service
Core clinical engine: patient registration
with unique UID, digital vaccination
history, EPI schedule generation, dose
```
recording (Batch ID, route, site), and
```
zero-dose / defaulter identification.
Django, Django REST
Framework, PostgreSQL
Notification Service Daily batch job identifies Due Soon and
Defaulter patients, constructs localised
messages, dispatches via SMS Gateway,
and implements a 3-attempt retry queue
on delivery failure.
Django, Celery, Celery
Beat, Redis
Analytics Service Aggregates health data by woreda,
region, and national level. Renders
vaccination coverage dashboards,
dropout rates, zero-dose counts, and
flags silent districts.
Django, Django REST
Framework, Chart.js, D3.js
69
```
Prediction Service Executes XGBoost (Cholera and
```
```
Measles temporal forecasting) and KNN
```
```
(spatial risk clustering) models.
```
```
Computes district-level risk scores (0.0
```
```
to 1.0) for the outbreak risk map.
```
Python, Django REST
Framework, scikit-learn,
XGBoost, KNN
Interoperability
Service
Maps internal records to HL7 FHIR R4
```
resources (Patient, Immunization,
```
```
Observation) and synchronises with
```
DHIS2 via its Import API on a weekly
schedule.
Django, django-fhir, DHIS2
Import API, JSON
Tier 3 — Data Layer
The Data Layer is responsible for all persistent storage. It consists of four distinct storage
components serving different data types and access patterns.
Component Description Technologies
PostgreSQL
```
(Central Database)
```
Primary relational database storing
patient demographics, caregiver links,
vaccination records, surveillance
observations, environmental data, and
audit logs. All data is encrypted at rest.
PostgreSQL, AES-256
encryption, UID constraints
Local Device Store Browser-side storage used by the
offline-first PWA. Pending records are
held with a Pending Sync status flag and
batch-uploaded to PostgreSQL when
connectivity is restored.
IndexedDB, Background
Sync, Conflict Detection
Environmental Data
Store
Time-series meteorological data
```
(rainfall, temperature) fetched every 6
```
hours per woreda. Used as feature inputs
for the Cholera XGBoost prediction
model.
PostgreSQL table, 6-hour
polling, Woreda-level geo
File Storage Stores generated report artifacts
including monthly immunization
summary PDFs and CSV exports
produced on demand by the Analytics
Service.
File system / Object Store,
PDF, CSV
Tier 4 — Integration Layer
70
The Integration Layer connects the system to external national platforms and third-party APIs.
All outbound communication uses standard protocols to ensure compliance with national health
information standards.
External System Description Protocol / API
```
DHIS2 (National
```
```
HMIS)
```
Weekly scheduled sync pushes aggregate
indicators and FHIR-mapped case data
to DHIS2. Eliminates dual reporting.
```
Import summaries are logged; validation
```
errors are flagged for admin review.
DHIS2 Import API, JSON,
HL7 FHIR mapped
SMS Gateway Commercial gateway used by the
Notification Service to deliver messages
to caregivers in Amharic and Oromiffa.
```
Failures trigger a retry queue;
```
undeliverable numbers add the patient to
a physical trace list for HEW follow-up.
Ethio Telecom, GSM
Meteorological API External weather service providing
rainfall and maximum temperature
readings at woreda coordinates every 6
hours. If the API is unavailable after 3
retries, last known values are used.
External REST, JSON,
6-hour schedule
HL7 FHIR
```
Endpoint (eCHIS /
```
```
EMR)
```
Bidirectional FHIR R4 REST endpoint
for authorised external systems.
Supports Patient, Immunization, and
Observation resource exchange. Schema
validation failures are logged for admin
review.
HL7 FHIR R4 REST, JSON
Bundles
71
Figure 4.0. System Architecture
72
4.3.2 Subsystem Decomposition
The Application Layer is decomposed into six independent, cohesive microservices. Each service
owns a distinct functional responsibility, exposes a REST API, and is independently deployable.
The table below summarises each service, its primary responsibility, its main consumers, and the
key technologies used.
Service Primary Responsibility Main
Consumers
Key Technologies
User
Management
Service
User registration,
authentication, RBAC, JWT
token issuance, and audit
logging.
All services, Web
UI
Django, Django
REST Framework,
djangorestframework
-simplejwt, Argon2
Vaccination
Tracking Service
Child registration with UID,
digital vaccination card,
dose recording, EPI
schedule engine, defaulter
detection.
Health Workers,
Notification
Service
Django, Django
REST Framework,
PostgreSQL
Notification
Service
Automated SMS reminders
```
and missed-dose alerts;
```
daily batch job with
3-attempt retry queue.
Vaccination
Service,
Prediction
Service
Django, Celery,
Celery Beat, Redis
Analytics Service Real-time coverage KPIs,
silent district flagging,
regional risk maps, and
dashboard visualisation.
Public Health
Officials, Admin
Django, Django
REST Framework,
Chart.js, D3.js
Prediction
Service
XGBoost outbreak
forecasting and KNN spatial
```
clustering; computes risk
```
```
score (0.0 to 1.0) per
```
district.
Analytics
Service,
Notification
Service
Python, Django
REST Framework,
scikit-learn,
XGBoost, KNN
Interoperability
Service
HL7 FHIR R4 resource
mapping and DHIS2 Import
API synchronisation.
DHIS2, eCHIS,
External EMRs
Django, django-fhir,
DHIS2 Import API,
Celery
73
4.3.3 Database Design
The system uses persistent data management to securely store, retrieve, and manage outbreak surveillance
```
and prediction data over time. A relational database management system (RDBMS) is used to ensure data
```
consistency, integrity, scalability, and efficient querying. The database stores epidemiological records,
geographical information, climate data, and machine learning related datasets required for outbreak
monitoring and prediction.
The database is designed to support long-term storage and analysis of disease outbreak information for
diseases such as Cholera, Polio, and Measles. Historical records are maintained to enable trend analysis,
forecasting, and machine learning model training.
74
4.3.4 Deployment Diagram
Figure 4.1 deployment diagram
4.3.5 User Interface Design
The user interface of the Web-Based National Vaccination and Outbreak Monitoring System was designed
as a role-based, responsive web workspace. The interface separates public authentication pages,
health-worker clinical workflows, public-health monitoring tools, administrator settings, and
patient/caregiver self-service pages. The following screenshots show the implemented frontend screens
used in the prototype.
75
Figure 4.7. Authentication and Account Access User Interface
76
Figure 4.8. Patient and Immunization Workflow User Interface
77
Figure 4.9. Outbreak and Case Reporting User Interface
78
Figure 4.10. Public Health Monitoring and Reporting User Interface
79
Figure 4.11. Administration and System Settings User Interface
Figure 4.12. Patient Self-Service Portal User Interface
80
Chapter Five: System Implementation
5.1 Reviewing the Design Solution
Before implementation began, the design solution from Chapter Four was revisited to confirm it
still holds up against the project's objectives. The 4-Tier Layered Service-Oriented Architecture
was confirmed as the right fit for the system's scope, given the need to balance modularity,
FHIR-compliant interoperability, and real-time surveillance within Ethiopia's public health
infrastructure.
The separation between the Presentation, Application, Data, and Integration tiers means each
module can be built and tested on its own without breaking the rest of the system. The choice of
Django REST Framework for the backend and React/Next.js for the frontend was reaffirmed
based on the team's capacity and the system's performance needs.
One risk identified during the review was the complexity of connecting the KNN and XGBoost
prediction models to live data pipelines, and the reliance on simulated datasets in the absence of
real national patient records. This was addressed by designing the prediction module with a
separate data ingestion layer, so the models can be updated independently from the rest of the
system without requiring a full rebuild.
5.2 Deciding on the Development Tools
Tools were selected based on how well they fit the system's requirements, the team's technical
background, and what is realistic to deploy in a low-resource environment.
```
Frontend:
```
● Next.js — for building role-based web dashboards
● Tailwind CSS — for consistent and responsive interface styling
● Chart.js, D3.js, Recharts — for vaccination coverage maps and outbreak risk
visualizations
```
Backend:
```
```
● Django and Django REST Framework (Python) — for implementing the
```
application-layer microservices
```
● JWT (JSON Web Token) — for secure, stateless authentication across all services
```
● Celery with Redis — for handling background tasks such as SMS scheduling
81
```
Database:
```
● PostgreSQL — as the primary relational database for patient records, vaccination
histories, and epidemiological data
● Redis — for caching frequently accessed data like dashboard metrics and session tokens
Machine Learning:
● The main programming language used for the machine learning component is Python.
Python was selected because it has strong support for data analysis, machine learning,
API development, and visualization. It also provides mature libraries such as Pandas,
Scikit-learn, XGBoost, FastAPI, and Streamlit.
● The ML component uses supervised machine learning models to estimate disease-related
risks. For measles, the system compares models such as XGBoost, Random Forest,
Logistic Regression, and KNN. XGBoost is selected as the primary model because it
performs well on structured tabular data and supports feature importance analysis. For the
polio AFP module, XGBoost is used as the primary surveillance-risk model, while
Random Forest and Logistic Regression are used for comparison. The model predicts
AFP surveillance-risk indicators rather than confirmed polio outbreaks.
SMS and Communication:
● Ethiotelecom SMS API / Arifpay SMS — for sending automated vaccination reminders
and missed-appointment alerts to caregivers via GSM
```
Interoperability:
```
● HL7 FHIR R4 REST API endpoints — built within the Integration Layer for data
exchange with DHIS2 and eCHIS
```
Testing:
```
● Jest — for unit testing frontend components
● Postman — for integration testing of REST API endpoints
● Apache JMeter — for performance and load testing
Deployment and DevOps:
● Docker / Docker Compose — for containerizing and deploying system services
● GitHub — for version control and team collaboration
● Visual Studio Code — as the primary development environment
82
5.3 Developing the Solution
Development followed an iterative and incremental approach, organized in short Agile sprints. Each sprint
produced a working, testable piece of the system that was reviewed and refined before the next one
started.
User Management and Security Module
This was built first since every other module depends on it. Health workers, public health
officials, and administrators are registered with distinct roles, each with specific access
permissions enforced through RBAC. Login is handled through JWT token issuance, with
account lockout triggered after 5 consecutive failed attempts. Every login event, data entry
action, and configuration change is captured in audit logs for accountability.
Patient Registration and Vaccination Records Module
Health workers can register children with full demographic details and link each child to a
```
caregiver's phone number. Every registered child receives a unique persistent identifier (UID) to
```
prevent duplicate records — directly targeting the phantom coverage problem. When a vaccine
dose is recorded, the health worker logs the batch ID, route, and administration site, and the
system automatically calculates the child's next appointment date based on the Ethiopian national
EPI schedule.
SMS Notification Module
This runs as a background service through Celery. Every day it checks for upcoming
appointments and sends automated reminders to caregivers 48 hours before a scheduled
vaccination date. If an appointment is missed, a follow-up alert goes out within 24 hours.
Administrators can also send bulk SMS announcements to all caregivers in a specific woreda
when needed.
Analytics Dashboard Module
Built using React with Chart.js and D3.js, the dashboard gives health officials a real-time view of
vaccination coverage broken down by woreda, region, and vaccine type. The system
automatically generates defaulter lists by identifying children who have missed two or more
scheduled doses. Woredas with no reported surveillance activity over a configurable period are
flagged on an outbreak risk map as silent districts, pointing health managers toward where
intervention is most needed.
Outbreak Prediction Module
The machine learning component of the Ethiopian Vaccine Management and Outbreak Risk
Prediction System is designed to support early preparedness and decision-making for
vaccine-preventable diseases. The system focuses on two public-health use cases: next-month
measles outbreak-risk prediction and polio AFP surveillance-risk alerting. The goal is not to
replace official public-health confirmation, but to help health teams prioritize woredas that may
require vaccination outreach, surveillance review, or preparedness action.
83
5.3.1 Data Collection
The machine learning component of the system required historical disease surveillance data and
supporting public-health datasets. Data was collected separately for the measles outbreak-risk
module and the polio AFP surveillance-risk module. The purpose of this stage was to gather the
raw data sources needed for later preprocessing, feature extraction, model training, and
prediction.
Measles Data Collection
For the measles module, historical Ethiopia measles surveillance update workbooks were
collected for the years 2021 to 2025. These workbooks contain reported measles surveillance
information collected over multiple years and were used as the main data source for the measles
outbreak-risk prediction module.
The collected measles source files were:
● Measles Update_2021.xlsx
● Measles Update_2022.xlsx
● Measles Update_2023.xlsx
● Measles Update_2024.xlsx
● Measles Update_2025.xlsx
The measles workbooks contain case-based or line-list surveillance records, including
information such as:
● region
● zone
● woreda
● case/report date
● age
● sex
● vaccination status
● laboratory result
● final classification
● case outcome/death information
This data was collected because it provides historical information about where and when measles
cases were reported, which age groups were affected, the vaccination status of reported cases,
laboratory and classification results, and case outcomes. These attributes are important for
understanding measles occurrence patterns and supporting the development of a next-month
outbreak-risk prediction model.
84
Polio AFP Data Collection
For the polio module, Ethiopia AFP weekly analysis workbooks were collected for the years
2021 to 2025. AFP stands for Acute Flaccid Paralysis, which is an important surveillance
indicator used to detect possible poliovirus circulation.
The collected AFP source files were:
● AFP_Weekly analysis_2021.xls
● AFP_Weekly analysis_2022.xls
● AFP_Weekly analysis_2023.xls
● AFP_Weekly analysis_2024.xls
● AFP_Weekly analysis_2025.xls
These files were used as the main data source for the polio AFP surveillance-risk module.
The AFP workbooks contain surveillance information such as:
● region
● zone
● woreda
● AFP onset date
● notification date
● investigation date
● age
● sex
● vaccination status
● first stool collection date
● second stool collection date
● date received at laboratory
● date result received from laboratory
● laboratory result
● final classification
● follow-up status
This data was collected because polio surveillance depends on timely AFP case reporting,
investigation, stool sample collection, laboratory testing, and vaccination-status review. Since
confirmed polio outbreak labels were not available in the collected dataset, the AFP data was
used to support surveillance-risk and preparedness alerting rather than direct confirmed polio
outbreak prediction.
Supporting Public-Health Data
In addition to the main disease surveillance workbooks, supporting public-health data was
collected to provide context for disease risk and preparedness.
For the measles module, supporting data included:
85
● WHO Ethiopia MCV1 vaccine coverage
● WHO Ethiopia MCV2 vaccine coverage
● FEWS NET IPC Phase 3+ food-stress population estimates
● external public measles seasonality/outbreak-pattern datasets
For the polio module, supporting data included:
● WHO Ethiopia POL3 vaccine coverage
● IPV coverage indicators where available
● WASH-related public-health indicators
● external polio surveillance benchmark data
These supporting datasets were collected from publicly available sources and were used to add
vaccination, vulnerability, and seasonal context to the machine learning component.
So, before preprocessing, the measles data was at case-record level, not model level. The model
cannot directly use this format because it needs summarized monthly information for each
woreda.
The raw measles data contained:
● 87,394 raw measles records
and before preprocessing, the Polio data was at case-record level, not model level. The model
cannot directly use this format because it needs summarized monthly information for each
woreda.
● 8,510 raw AFP records
Data Collection Method
The main disease surveillance data was collected from Ethiopian Public Health
```
Institution(EPHI). Supporting public-health datasets were obtained from publicly available
```
sources, including WHO and FEWS NET. The collected files were organized and stored in the
project data folders for later use during preprocessing and model development.
The raw source files were kept separately from processed outputs to preserve the original
collected data. This ensures that the original datasets remain unchanged and can be referenced
again if verification or reprocessing is required.
5.3.2. Data Cleaning and Preprocessing
After the data collection stage, preprocessing was performed to transform the raw measles and
AFP surveillance workbooks into clean, structured, machine-learning-ready datasets. The raw
files could not be used directly for training because they contained individual records,
inconsistent date formats, missing values, variation in location names, and fields that needed to
be converted into model-usable features. Therefore, preprocessing was required to prepare
reliable datasets for model development and evaluation.
86
5.3.2.1 Measles Data Preprocessing
The measles preprocessing stage converted the collected measles surveillance workbooks into a
structured woreda-month training dataset.
❖ Loading the Raw Workbooks
The Excel workbooks were loaded using Python data-processing libraries. The records from
different years were combined into one dataset to support multi-year analysis and model training
❖ Standardizing Dates and Locations
Date fields were converted into a consistent format. Location fields such as region, zone, and
woreda were also standardized so that records from different years could be correctly grouped
and compared. This step was important because the model predicts risk at the woreda-month
level, meaning each record needed a valid location and reporting period.
❖ Removing Direct Identifiers
Direct personal identifiers were removed before using the data for machine learning. The model
does not use individual identity information. Instead, it uses aggregated public-health indicators
at woreda-month level.
❖ Creating Measles Classification Indicators
The final classification and laboratory result fields were used to identify different measles case
categories.
The system created indicators for:
● lab-confirmed cases
● epidemiologically linked cases
● clinically compatible cases
● discarded cases
● suspected records
For this project, target measles cases were defined as:
● lab-confirmed cases
● epidemiologically linked cases
● clinically compatible cases
Discarded records were kept as contextual information, but they were not counted as target
measles cases.
87
❖ Aggregating to Woreda-Month Level
The individual measles records were grouped and After aggregation, each row represented:
● one woreda in one month
For each woreda-month record, the following indicators were calculated:
● suspected_records
● target_cases
● target_deaths
● lab_confirmed_cases
● epi_linked_cases
● compatible_cases
● discarded_records
● under5_confirmed_cases
● under15_confirmed_cases
● zero_dose_confirmed_cases
● vaccinated_confirmed_cases
● unknown_vaccine_confirmed_cases
❖ Creating the Outbreak Label
An outbreak label was created using the monthly target case count:
● target_outbreak = 1 if target_cases >= 5
● target_outbreak = 0 if target_cases < 5
This label was then shifted to create the next-month prediction target:
● target_outbreak_next_month
This allowed the model to learn from the current month’s situation and predict outbreak risk for
the following month.
❖ Creating Lag and Rolling Features
Previous-month features were created to capture recent measles activity and trend behavior.
The generated lag and rolling features included:
● target_cases_lag_1
● target_cases_lag_2
● target_cases_lag_3
● target_cases_rolling_3_prev
● target_outbreak_lag_1
88
These features help the model understand whether cases are increasing, decreasing, or repeatedly
appearing in recent months.
❖ Adding Supporting Features
Additional contextual features were added to improve the model’s ability to learn outbreak risk
patterns.
These features included:
● MCV1 vaccine coverage
● MCV2 vaccine coverage
● population estimates
● population density
● susceptible children proxy
● travel time to healthcare proxy
● rainfall anomaly proxy
● dry season flag
● IPC food-stress indicators
● conflict/access proxy
● external measles seasonality indicators
Some of these features came from public datasets, while others were used as proxy indicators
where detailed woreda-level data was not fully available.
❖ Handling Missing Values and Encoding
Missing numeric values were handled using median-based imputation. Categorical fields such as
region, zone, and woreda were converted into numeric form using encoding techniques so that
machine-learning algorithms could process them.
❖ Preventing Data Leakage
Columns that could directly reveal the prediction target were excluded from the model input.
Examples of excluded fields include:
● target_cases
● target_deaths
● target_outbreak
● target_outbreak_next_month
● target_cases_next_month
This step was necessary to prevent the model from learning the answer directly instead of
learning real predictive patterns.
89
❖ Final Processed Measles File
The final processed measles training dataset was saved:
data/processed/measles_training_real_model_matrix.csv
5.3.2.2 Polio AFP Data Preprocessing
The polio AFP preprocessing stage converted the raw AFP weekly analysis workbooks into
structured woreda-month surveillance-risk datasets. Unlike the measles module, the polio module
focuses on surveillance-risk and preparedness because confirmed polio outbreak labels were not
available in the dataset.
❖ Loading AFP Workbooks
The AFP workbooks were loaded from the line-list sheets. Each record represented an AFP
surveillance case.
Standardizing Dates and Locations
Date fields were standardized, including:
● AFP onset date
● notification date
● investigation date
● first stool collection date
● second stool collection date
● date received at laboratory
● date result received from laboratory
Location fields such as region, zone, and woreda were also standardized to support consistent
aggregation.
❖ Removing Direct Identifiers
Direct identifiers were removed to protect privacy. The model uses only aggregated surveillance
indicators and does not use personal identity information.
❖ Creating AFP Surveillance Indicators
Monthly AFP surveillance indicators were created from the raw records.
These indicators included:
● afp_cases
● under15_afp_cases
● zero_dose_afp_cases
● under_vaccinated_afp_cases
90
● unknown_vx_afp_cases
● adequate_stool_count
● stool_collected_within_14_days_count
● timely_notification_count
● timely_investigation_count
● timely_lab_result_count
● fup_done_count
❖ Calculating Delay Features
Date differences were used to calculate delay-based surveillance features.
These included:
● median_notification_delay_days
● median_investigation_delay_days
● median_onset_to_investigation_delay_days
● median_onset_to_second_stool_days
● median_lab_receipt_delay_days
● median_lab_result_delay_days
These features are important because AFP surveillance quality depends on timely reporting,
investigation, stool collection, laboratory processing, and result communication.
❖ Aggregating to Woreda-Month Level
AFP records were grouped by woreda and month. Each processed row represented:
● one woreda in one month
The aggregation produced surveillance indicators such as:
● AFP case counts
● under-vaccinated AFP counts
● stool adequacy rates
● timely reporting rates
● laboratory delay indicators
● suspected poliovirus lab-result counts
91
❖ Creating Surveillance-Risk Targets
Since confirmed polio outbreak labels were not available, derived AFP surveillance-risk targets
were created instead of direct outbreak labels.
The generated targets included:
● target_high_surveillance_risk_next_month
● target_poor_stool_adequacy_next_month
● target_delayed_reporting_next_month
● target_under_vaccinated_afp_signal_next_month
● target_suspected_poliovirus_signal_next_month
These targets allow the model to identify areas that may require stronger AFP surveillance, faster
investigation, or preparedness action.
❖ Adding Supporting Vaccine and Vulnerability Features
Supporting features were added to provide additional context for surveillance risk.
These included:
● POL3 coverage
● IPV coverage indicators
● WASH vulnerability indicators
● external surveillance benchmark indicators
❖ Handling Missing Values
Missing numeric values were handled during preprocessing and model training. Numeric fields
were converted into consistent numeric types, invalid values were replaced, and missing values
were filled using median values calculated from the training dataset.
❖ Excluding Leakage and Metadata Fields
Metadata fields, current flags, and future target columns were excluded from model inputs to
prevent data leakage.
Examples of excluded fields include:
● location_id
● period_start
● prediction_period_start
● high_surveillance_risk_flag
● poor_stool_adequacy_flag
● delayed_reporting_flag
92
● under_vaccinated_afp_signal
● suspected_poliovirus_signal
● target_high_surveillance_risk_next_month
● target_poor_stool_adequacy_next_month
● target_delayed_reporting_next_month
● target_under_vaccinated_afp_signal_next_month
● Target_suspected_poliovirus_signal_next_month
❖ Final Processed Polio File
The final processed polio surveillance training dataset was saved as:
● data/processed/polio_surveillance_training_matrix.csv
Feature Engineering
Feature engineering was performed to create meaningful model inputs. For the measles model,
features included suspected records, confirmed cases, under-15 cases, zero-dose cases,
vaccination coverage, previous-month case history, population indicators, seasonality, and
food-stress indicators.
For the polio AFP module, features included AFP case counts, under-vaccinated AFP cases, stool
adequacy rate, notification delay, investigation delay, lab result delay, suspected poliovirus
signals, and polio vaccine coverage indicators.
Lag features were also created to capture recent disease history. For example, previous
one-month, two-month, and three-month case counts were used to help predict future risk.
Target Definition
For measles, the target variable was defined as next-month outbreak risk. A woreda-month was
labelled as an outbreak if the number of confirmed or compatible measles cases reached the
outbreak threshold.
● target_outbreak = 1 if target_cases >= 5
The model was trained to predict:
● target_outbreak_next_month
For polio, confirmed outbreak labels were not available. Therefore, the polio module was
designed as an AFP surveillance-risk model rather than a confirmed outbreak prediction model.
It predicts targets such as delayed reporting, poor stool adequacy, under-vaccinated AFP signal,
suspected poliovirus signal, and high surveillance risk.
93
5.3.3 Model Training
After data preprocessing, the raw surveillance workbooks were transformed into structured
woreda-month datasets suitable for machine learning. The model training stage focused on two
prediction modules: measles next-month outbreak-risk prediction and polio AFP
surveillance-risk prediction. The models were trained using processed datasets rather than raw
Excel workbooks to ensure consistency, reduce noise, and prevent data leakage.
5.3.1. Measles Model Training
❖ Training Dataset
The processed measles training dataset used for model development was:
● data/processed/measles_training_real_model_matrix.csv
The dataset contained:
● Rows: 111,660 woreda-month records
● Columns: 68 raw model-matrix columns
Each row represented one woreda in one month. The dataset included surveillance signals,
vaccination-related indicators, demographic and contextual features, lag features, and target
variables used for next-month outbreak-risk prediction.
❖ Explanation for Increase in Dataset Rows After Preprocessing
During preprocessing, the measles dataset increased from 87,394 raw records to 111,660
processed rows because the data structure was changed from case-level records to a complete
woreda-month panel. In the raw dataset, each row represented an individual measles case or
report record. Therefore, the original 87,394 rows referred to the total number of reported
measles records collected from the surveillance workbooks.
After preprocessing, the dataset was transformed so that each row represented:
● one woreda in one month
This transformation was necessary because the machine learning model predicts outbreak risk at
the woreda-month level, not at the individual case level.
The model needs both outbreak and non-outbreak examples. Therefore, the dataset includes not
only months where measles cases were reported, but also months where no measles cases were
reported. For months with no reported cases, the system creates a row and assigns:
● target_cases = 0
● target_outbreak = 0
94
This allows the model to learn the difference between outbreak and non-outbreak patterns.
Even if a woreda had no measles report in a certain month, that month is still included as a
zero-case record.
The final row count was calculated as:
● 1,861 locations × 60 months = 111,660 woreda-month rows
The 60 months represent the study period from:
January 2021 to December 2025
```
Therefore:
```
● 1,861 × 60 = 111,660
This explains why the number of rows increased after preprocessing.
In summary, the raw data contained 87,394 individual case records, while the processed dataset
contains a complete monthly panel for all 1,861 locations across 60 months. This produced
111,660 woreda-month rows, including zero-case months, which are important for training a
balanced outbreak-risk prediction model.
❖ Excluded Columns
Some columns were excluded from the model input because they were identifiers, metadata
fields, or target-related columns that could cause data leakage.
Examples of excluded columns include:
● location_id
● admin3_woreda
● admin3_pcode
● period_start
● target_cases
● target_deaths
● target_outbreak
● target_outbreak_next_month
● target_cases_next_month
● vaccine_data_source
● ipc_data_source
These columns were removed to ensure that the model learned from predictive features rather
than directly seeing the answer during training.
95
❖ Models Trained
Several models were trained and compared:
● XGBoost
● Random Forest
● Logistic Regression
● KNN
XGBoost was selected as the primary model because it performs well on structured tabular data,
captures nonlinear relationships, handles imbalanced data better than many simple models, and
provides feature importance for explanation. Random Forest was used as a strong tree-based
comparison model. Logistic Regression was used as a simple baseline model to check whether
more complex models improved performance. KNN was also tested as a baseline
similarity-based method.
❖ Training and Testing Strategy
A time-based split was used instead of random splitting. This is important because the system is
designed to predict future outbreak risk. Older data was used for training, while newer data,
especially 2025 records, was used for testing and evaluation. This approach better represents
real-world use because the model learns from past surveillance records and predicts future risk.
5.3.2. Polio AFP Model Training
❖ Training Dataset
The processed polio AFP training dataset used for model development was:
● data/processed/polio_surveillance_training_matrix.csv
The dataset contained:
● Rows: 7,045 woreda-month records
● Columns: 70 raw model-matrix columns
Each row represented one woreda in one month.
❖ Target Variables
The polio AFP model was not trained to predict confirmed polio outbreaks because the available
AFP dataset did not contain confirmed WPV or cVDPV-positive labels.
Instead, the model was trained to predict AFP surveillance-risk indicators:
● target_high_surveillance_risk_next_month
● target_poor_stool_adequacy_next_month
96
● target_delayed_reporting_next_month
● target_under_vaccinated_afp_signal_next_month
● target_suspected_poliovirus_signal_next_month
These targets represent future surveillance concerns rather than confirmed outbreak events. This
makes the polio module a surveillance-risk and preparedness module.
❖ Excluded Columns
The model excluded metadata fields, current signal flags, and future target columns to prevent
data leakage.
Examples of excluded columns include:
● location_id
● admin1_region
● admin2_zone
● admin3_woreda
● admin3_pcode
● period_start
● prediction_period_start
● risk_bucket
● country
● data_level
● source_notes
● high_surveillance_risk_flag
● poor_stool_adequacy_flag
● delayed_reporting_flag
● under_vaccinated_afp_signal
● suspected_poliovirus_signal
● target_high_surveillance_risk_next_month
● target_poor_stool_adequacy_next_month
● target_delayed_reporting_next_month
● target_under_vaccinated_afp_signal_next_month
● Target_suspected_poliovirus_signal_next_month
❖ Models Trained
The following models were trained and compared for the polio AFP module:
● XGBoost
● Random Forest
● Logistic Regression
97
XGBoost was used as the primary model because the AFP dataset is structured tabular data with
nonlinear relationships and class imbalance. Random Forest was used as a tree-based comparison
model, while Logistic Regression was used as a simple baseline model.
❖ Training and Testing Strategy
The polio AFP model used a time-based evaluation strategy:
● Training/calibration: 2021-2023
● Validation: 2024
● Testing/demo: 2025
❖ Saved Model Output
The primary polio model artifact was saved as:
● model_outputs_polio_afp/polio_surveillance_model_artifact.joblib
The polio AFP model generated outputs such as:
● high_surveillance_risk_probability
● poor_stool_adequacy_probability
● delayed_reporting_probability
● under_vaccinated_afp_probability
● suspected_poliovirus_probability
● alert_level
● preparedness recommendations
● surveillance signal trends
● feature importance
● model comparison results
❖ FHIR Interoperability Module
Five HL7 FHIR R4-compliant REST API endpoints were built to support data exchange with
DHIS2 and eCHIS, covering the Patient resource, Immunization resource, Observation resource
for surveillance signals, Bundle resource for batch transfers, and a subscription endpoint for
real-time event notifications. Data synchronization with DHIS2 triggers automatically when
connectivity is confirmed, handling batches of up to 1,000 records within 60 seconds.
❖ Challenges faced during development
Obtaining the required datasets on time was a major challenge. After submitting our data
request, we waited nearly two months before receiving the datasets. However, the quality and
98
completeness of the data were limited, which affected our ability to fully implement some of the
features originally planned for the system.
Chapter Six: System Evaluation
6.1 Preparing Sample Test Plans
To check whether the system meets its defined requirements, a structured testing plan was put together
```
covering four levels: unit testing, integration testing, User Acceptance Testing (UAT), and performance
```
testing.
Unit tests were written for each individual module to confirm that components behave correctly on their
own. Integration tests verified that all services talk to each other properly across system boundaries, with
special attention on the API connections between the frontend, backend, SMS gateway, and FHIR
integration layer. UAT sessions involved healthcare professionals and public health officials who worked
through realistic scenarios based on actual vaccination workflows. Performance testing used Apache
JMeter to simulate concurrent users and measure how the system holds up under load.
Each test case was designed to cover both expected outcomes and error scenarios, with pass/fail results
recorded throughout.
6.2 Evaluating the Proposed Design and Solutions
Functionality
All major modules were tested against the functional requirements from Chapter Three. Patient
registration, vaccine dose recording, appointment scheduling, SMS notifications, dashboard
analytics, outbreak prediction, and FHIR data exchange were each verified against their use case
specifications.
❖ Test Case Documentation
Test Case ID Description Input Expected
Outcome
Actual
Outcome
Status
TC-001 Health
worker login
with valid
credentials
Valid
username and
password
User directed
to
role-specific
dashboard
Login
successful,
correct
dashboard
loaded
Pass
TC-002 Register a
new child
Full
demographic
Patient record
created with
Record
created, UID
Pass
99
patient details and
caregiver
phone
number
unique UID generated,
caregiver
linked
TC-003 Record
administered
vaccine dose
Vaccine
name, batch
ID, route, site
Dose
recorded,
next
appointment
auto-generate
d
Dose saved,
EPI schedule
calculated
correctly
Pass
TC-004 Automated
SMS
reminder sent
to caregiver
Appointment
due within 48
hours
SMS
delivered to
registered
caregiver
SMS sent and
confirmed via
gateway log
Pass
TC-005 Identify
defaulter
children
Children with
missed
appointments
over 30 days
Defaulter list
generated on
dashboard
Correct list
populated
with
matching
children
Pass
TC-006 Outbreak
prediction for
a high-risk
woreda
Dropout rate
above
threshold,
rainfall spike
Woreda
flagged as
high risk on
outbreak map
Risk flag
generated,
alert visible
on dashboard
Pass
TC-007 FHIR data
sync with
DHIS2
Batch of
1,000 patient
records
Sync
completed
within 60
seconds
Sync
completed in
47 seconds
with no data
loss
Pass
TC-008 Unauthorized
access by
health worker
to admin
panel
Health
worker
account
accessing
admin route
Access
denied with
error message
Access
blocked,
"Unauthorize
d" message
shown
Pass
TC-009 Invalid login
```
attempt (5
```
consecutive
```
failures)
```
Wrong
password
entered 5
times
Account
locked,
lockout
message
shown
Account
locked after
5th attempt
Pass
TC-010 Bulk SMS
announcemen
t sent to a
woreda
Message
composed,
target woreda
selected
All
caregivers in
woreda
receive SMS
Messages
delivered,
confirmed via
gateway log
Pass
100
❖ Performance
Load testing with Apache JMeter simulated 500 concurrent users performing dashboard access,
patient registration, and search queries at the same time. Results showed 97% of requests were
served within 3 seconds, meeting NFR-01. Dashboard data refreshed within 4.2 seconds under
peak load.
❖ Security
Role-based access control was tested by attempting to reach restricted routes using
lower-permission accounts. All unauthorized attempts were blocked. TLS encryption was
confirmed active on all data-in-transit connections, and account lockout after 5 failed login
attempts was verified successfully.
❖ Usability
UAT sessions involved 6 healthcare professionals including health workers and a public health
officer from a regional health bureau. Participants were asked to complete five core tasks without
```
assistance: registering a patient, recording a vaccine dose, viewing a defaulter list, checking the
```
```
outbreak risk map, and sending a bulk SMS alert. Five out of six participants (83%) completed
```
all tasks without help, meeting the NFR-03 threshold of 80%.
6.3 Discussing the Results
The evaluation showed the system is functional, stable, and appropriate for its intended use
within the Ethiopian public health context. All 10 test cases passed, and performance results met
the defined non-functional benchmarks.
The machine learning component of the system was evaluated separately for the two prediction
modules because they address different public-health problems. The measles module focuses on
next-month outbreak-risk prediction, while the polio AFP module focuses on AFP
101
surveillance-risk and preparedness prediction. The polio module does not predict confirmed
polio outbreaks because confirmed positive polio labels were not available in the dataset.
6.3.1. Measles Model Evaluation
❖ 2025 Test Performance
The models were evaluated using 2025 data as the test set.
Model Precision Recall F2 Score ROC-AUC
XGBoost 0.340 0.658 0.554 0.914
Random Forest 0.342 0.664 0.559 0.913
Logistic Regression 0.335 0.479 0.441 0.876
KNN 0.069 0.295 0.179 0.824
Table 6.1: Model Comparison for Measles
❖ Result Interpretation
XGBoost and Random Forest produced the strongest results. Random Forest achieved slightly
higher recall and F2 score, but the difference was very small. XGBoost was selected as the
primary model because it performs strongly on structured tabular data and provides
feature-importance outputs, which are useful for explaining prediction results.
Logistic Regression performed moderately but missed more outbreak cases. KNN performed the
weakest, showing that distance-based learning was less suitable for this imbalanced outbreak-risk
102
prediction problem.
❖ XGBoost Detailed Evaluation
The XGBoost model achieved the following results on the 2025 test set:
● Accuracy: 98.8%
● Precision: 34.0%
● Recall: 65.8%
● F1 Score: 44.9%
● F2 Score: 55.4%
● ROC-AUC: 91.4%
● PR-AUC: 39.7%
The confusion matrix result was:
● True negatives: 19,853
● False positives: 186
● False negatives: 50
● True positives: 96
This means the model correctly identified 96 outbreak-risk rows and missed 50 outbreak-risk
rows. It also generated 186 false alerts while correctly classifying 19,853 non-outbreak rows.
❖ Evaluation Meaning
The model detected:
● 96 / 146 = 65.8% of actual outbreak-risk rows in the 2025 test set.
103
Although the accuracy is very high, it should be interpreted carefully because most
woreda-month records are non-outbreak records. In outbreak prediction, recall and F2 score are
more meaningful than accuracy because missing a high-risk outbreak area can be more serious
than producing a false alert.
❖ Measles Result Summary
The measles model is useful as an early-warning and prioritization tool. It can help public-health
officials identify woredas that may require:
● vaccination outreach
● surveillance review
● stock and logistics preparedness
● community follow-up
6.3.2 Polio AFP Model Evaluation
❖ Evaluation Task
The polio module was designed to predict AFP surveillance-risk and preparedness indicators. It
does not predict confirmed polio outbreaks.
104
The evaluated targets were:
● high_surveillance_risk
● poor_stool_adequacy
● delayed_reporting
● under_vaccinated_afp
● suspected_poliovirus
These targets help identify woredas where AFP surveillance quality, investigation timeliness,
vaccination status, or preparedness may need attention.
❖ 2025 Test Results
Target Model Accuracy Precision Recall F1 F2
high_surveillance_risk XGBoost 0.948 0.000 0.000 0.000 0.000
high_surveillance_risk Random Forest 0.818 0.016 0.500 0.031 0.070
high_surveillance_risk Logistic Regression 0.974 0.000 0.000 0.000 0.000
high_surveillance_risk KNN 0.942 0.000 0.000 0.000 0.000
delayed_reporting XGBoost 0.618 0.618 1.000 0.764 0.890
delayed_reporting Random Forest 0.618 0.618 1.000 0.764 0.890
105
delayed_reporting Logistic Regression 0.610 0.615 0.986 0.758 0.880
delayed_reporting KNN 0.618 0.618 1.000 0.764 0.890
under_vaccinated_afp XGBoost 0.335 0.335 1.000 0.502 0.716
under_vaccinated_afp Random Forest 0.335 0.335 1.000 0.502 0.716
under_vaccinated_afp Logistic Regression 0.338 0.331 0.957 0.492 0.695
under_vaccinated_afp KNN 0.341 0.335 0.983 0.500 0.709
suspected_poliovirus XGBoost 0.445 0.161 0.694 0.262 0.418
suspected_poliovirus Random Forest 0.188 0.131 0.837 0.226 0.402
suspected_poliovirus Logistic Regression 0.734 0.169 0.224 0.193 0.211
suspected_poliovirus KNN 0.717 0.173 0.265 0.210 0.240
Table 6.2: Model comparison for Polio
❖ Interpretation of Polio AFP Results
1. Delayed Reporting
106
Delayed reporting was the strongest AFP surveillance-risk target. XGBoost, Random Forest, and
KNN achieved:
● Recall: 1.000
● F1: 0.764
● F2: 0.890
This means the models detected all delayed-reporting cases in the 2025 test set. This is important
because delayed AFP reporting and investigation can weaken poliovirus detection and response.
2. Under-Vaccinated AFP
The under-vaccinated AFP target also produced useful results. XGBoost and Random Forest
```
achieved:
```
● Recall: 1.000
● F1: 0.502
● F2: 0.716
This means the models identified all true under-vaccinated AFP signals, although they also
produced false alerts. This is still useful for preparedness because under-vaccinated AFP cases
may indicate areas needing immunization outreach.
107
3 Suspected Poliovirus Signal
The suspected poliovirus target was more difficult to predict. XGBoost achieved:
● Recall: 0.694
● Precision: 0.161
● F1: 0.262
● F2: 0.418
This shows that the model detected some suspected signals, but precision remained low. Alerts
from this target should be reviewed by surveillance experts before action is taken.
4. High Surveillance Risk
108
High surveillance risk was the weakest target. Most models produced very low precision, recall,
and F1 scores. This happened because positive examples for this target were extremely rare.
When a target has very few positive examples, the model cannot learn stable patterns, and
evaluation becomes less reliable.
Evaluation Summary
6.3.3 Measles Module
The measles module is a true outbreak-risk prediction model because historical outbreak labels
were available. The best-performing model was:
● XGBoost
Its main strengths were:
● good recall
● strong ROC-AUC
interpretable feature importance
Its main limitation was:
● moderate precision due to rare outbreak events
6.3.4 Polio AFP Module
The polio AFP module is a surveillance-risk model rather than a confirmed outbreak prediction
model. The strongest targets were:
● delayed_reporting
● under_vaccinated_afp
Its main strengths were:
● identifying operational surveillance weaknesses
● supporting preparedness decisions
● highlighting areas needing follow-up
Its main limitations were:
● absence of confirmed positive polio labels
● rare target events
● low precision for some surveillance-risk outputs
109
UAT feedback highlighted the dashboard's clarity and the defaulter list as particular strengths.
Health workers noted that the SMS reminder feature directly fills a gap they face daily with
paper-based follow-up. Areas flagged for improvement included adding Amharic and Afaan
Oromo language support to the SMS templates, and providing a printable summary report option
for facilities without reliable screen access.
A minor issue found during integration testing was a delay in SMS delivery during peak gateway
traffic, which was resolved by adding a retry queue in the Celery task scheduler. The FHIR sync
endpoint initially rejected malformed patient records, which was fixed by adding input validation
middleware before the sync process runs.
Overall, the results confirm that the system fulfills all five general objectives set out in Chapter
One and is ready for prototype-level demonstration and phased scale-up consideration.
Chapter Seven: Conclusions and Recommendations
7.1 Conclusion of the Study
This study set out to address a well-documented problem in Ethiopia's public health system: the
inability of existing vaccination and surveillance infrastructure to detect outbreaks early enough
to prevent them, and the accumulation of an estimated 1.1 million zero-dose children who remain
invisible to the health system [10].
The project successfully designed and developed a prototype Web-Based National Vaccination
and Outbreak Monitoring System that brings together individual-level immunization records,
automates caregiver follow-up through SMS, and integrates machine learning-based outbreak
prediction for Measles and Polio. The system was built on a 4-Tier Layered Service-Oriented
Architecture and implements HL7 FHIR R4-compliant data exchange to work alongside
Ethiopia's existing DHIS2 and eCHIS infrastructure rather than replacing it.
The work completed across all four SDLC phases — requirements analysis, system design,
implementation, and testing — shows that the proposed solution is technically viable and
grounded in the realities of the Ethiopian public health context. All five general objectives were
```
fulfilled: the web-based system was built and tested; outbreak prediction models showed reliable
```
```
performance on simulated datasets; the SMS notification module gives health workers a practical
```
```
tool for caregiver engagement; FHIR-compliant interoperability was implemented and verified;
```
and the dashboard and prediction capabilities together support the shift from reactive to
predictive disease surveillance.
7.2 Recommendations of the Study
110
Based on the findings of this study, the following areas are recommended for future development
and broader deployment:
1. Improve Woreda-Level Data Quality Future work should focus on collecting more complete
woreda-level data. Some current features, such as population density, travel time to healthcare,
rainfall anomaly, conflict/access indicators, and food-insecurity signals, are proxy or
national-level features. Replacing these with real woreda-level data would improve model
reliability.
2. Deeper Integration with eCHIS at Facility Level While FHIR endpoints for DHIS2
integration were built and tested, a deeper connection with eCHIS at the health post level would
remove the remaining dual-reporting burden on Health Extension Workers. A pilot rollout in two
or three high-burden woredas in Oromia or Somali is recommended as a practical next step.
3. Expand to Additional Vaccine-Preventable Diseases The current implementation covers
Measles and Polio. For instance, a dedicated risk model for Cholera prediction model would add
significant public health value to the system.
4. Security Audit Before Any Production Deployment Since the system handles sensitive
individual health data, a formal penetration test and independent security audit should be carried
out before any production rollout. This should cover authentication flows, data encryption at rest,
and API endpoint exposure to confirm the system meets data protection requirements [5].
5. Strengthen Overfitting and Drift Monitoring Future versions should include model
monitoring to detect overfitting and data drift. This is important because disease patterns,
reporting behavior, vaccination campaigns, and population movement can change over time.
111
References
```
[1] Ministry of Health Ethiopia, "Health Sector Transformation Plan II (HSTP-II)
```
2020/21-2024/25," Addis Ababa, 2021.
[2] Ministry of Health Ethiopia, "Information Revolution Roadmap," Addis Ababa, 2018.
[Online]. Available: https://ethiopiadup.jsi.com/resource/information-revolution-roadmap/
[3] M. A. Zewdie et al., "Insights from a measles outbreak root cause analysis in Ethiopia," BMC
Infect. Dis., vol. 24, 2024.
[4] DHIS2, "Enhancing Healthcare Performance in Ethiopia Using DHIS2," University of Oslo,
2023. [Online]. Available: https://dhis2.org/enhancing-healthcare-in-ethiopia-using-dhis2/
[5] F. Chiduo et al., "Electronic Immunization Registries in Tanzania and Zambia: Shaping a
Minimum Viable Product for Scaled Solutions," Front. Public Health, vol. 7, 2019.
[6] G. Zhang et al., "Machine learning for predicting measles outbreaks in resource-limited
settings," Int. J. Environ. Res. Public Health, vol. 20, no. 4, 2023.
[7] T. Chen and C. Guestrin, "XGBoost: A Scalable Tree Boosting System," in Proc. 22nd ACM
SIGKDD Int. Conf. Knowledge Discovery and Data Mining, 2016, pp. 785–794.
[8] T. Cover and P. Hart, "Nearest neighbor pattern classification," IEEE Trans. Inf. Theory, vol.
13, no. 1, pp. 21–27, 1967.
112
```
[9] S. A. Ayyoub et al., "Fast Healthcare Interoperability Resources (FHIR) for Interoperability
```
in Health Research: Systematic Review," PLoS ONE, vol. 16, no. 7, 2021.
[10] UNICEF, "UNICEF Ethiopia Annual Report 2023," Addis Ababa, 2023.
[11] WHO, "Measles Outbreaks in Ethiopia," WHO AFRO Situation Report, 2023. [Online].
```
Available: https://www.afro.who.int/countries/ethiopia
```
[12] WHO, "Cholera Situation Reports — Ethiopia," WHO Global Task Force on Cholera
Control, 2022. [Online]. Available: https://www.who.int/emergencies/disease-outbreak-news
113