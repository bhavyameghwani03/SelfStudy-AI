# SelfStudy AI --- Product Requirements Document

**Product name:** SelfStudy AI\
**Document type:** Product Requirements Document (PRD)\
**Version:** 1.0\
**Status:** Initial requirements baseline\
**Product scope:** Personal-use application\
**Primary career paths:** AI/ML Engineer and Software Developer

------------------------------------------------------------------------

## 1. Product Overview

SelfStudy AI is a personal AI-powered learning, skill intelligence,
interview preparation, and career management platform. It brings a
user's learning history, academic background, coding activity, projects,
certificates, career goals, and job applications into one organized
workspace.

The platform analyzes this information alongside current role and job
requirements. It identifies skill gaps, explains why those gaps matter,
recommends learning actions, and helps the user assess progress through
structured interviews and coding practice.

SelfStudy AI is intended to be used continuously by its owner for actual
career and placement preparation. It is not initially a multi-user
student portal, college placement management system, or generic course
platform.

### 1.1 Product vision

Create a personal system that understands the user's current skills and
evidence, compares them with selected career paths, and provides a
practical, explainable plan for improving career readiness.

### 1.2 Product principles

1.  **Personal-first:** Design workflows around one user's profile and
    goals.
2.  **Evidence-based:** Do not treat a skill mentioned in a resume or
    syllabus as proof of proficiency.
3.  **Explainable:** Every important gap and recommendation should
    include its rationale and supporting evidence.
4.  **User-controlled:** Agents may research and recommend, but
    consequential changes require user approval.
5.  **Source-aware:** Imported information must retain its origin,
    retrieval date, and relevant source reference.
6.  **Incremental:** Build a reliable core before adding advanced agents
    or integrations.
7.  **Privacy-conscious:** Use official APIs and permitted imports;
    protect credentials and personal documents.

------------------------------------------------------------------------

## 2. Goals and Non-Goals

### 2.1 Product goals

-   Maintain a unified personal career and learning profile.
-   Connect and import information from GitHub, LeetCode, resumes,
    academic syllabi, LinkedIn-provided data, certificates, and courses.
-   Maintain a normalized skill catalogue and evidence ledger.
-   Track two separate target career paths: AI/ML Engineer and Software
    Developer.
-   Research role and job-description requirements.
-   Compare career requirements with the user's evidence and
    assessments.
-   Identify, explain, and prioritize skill gaps.
-   Generate a user-reviewable learning roadmap.
-   Conduct structured technical, DSA, project-specific, and behavioural
    mock interviews.
-   Track job applications, companies, interview stages, and deadlines.
-   Show progress over time without presenting unsupported readiness
    scores.

### 2.2 Non-goals for the initial release

-   A public multi-user social learning platform.
-   A college-wide placement management system.
-   Automatic job applications or unsolicited messages.
-   Unrestricted LinkedIn scraping or unsupported third-party
    integrations.
-   Training a large language model from scratch.
-   Replacing human judgement in career decisions.
-   A fully autonomous agent system that changes user data without
    approval.
-   A requirement to run large AI models locally or use a dedicated GPU.

------------------------------------------------------------------------

## 3. Target User and Career Goals

### 3.1 Primary user

One individual using the platform for personal learning, technical
development, interview preparation, and placement planning.

### 3.2 Target career paths

The system must maintain separate requirement profiles for:

1.  **AI/ML Engineer**
2.  **Software Developer**

Shared skills should be represented once in the canonical skill
catalogue but evaluated separately against each career path.

### 3.3 Career profile fields

The profile should support:

-   Name and contact details.
-   Institution, degree, branch, graduation year, semester, and CGPA.
-   Education history.
-   Projects and practical experience.
-   Technical and non-technical skills.
-   Certificates and courses.
-   Achievements and extracurricular activities.
-   Resume versions.
-   Target roles and priorities.
-   Career preferences and goals.

The user must be able to review and correct extracted information.

------------------------------------------------------------------------

## 4. Core Product Modules

### 4.1 Personal Dashboard

The dashboard is the main landing page and should answer:

-   What should I focus on today?
-   What are my highest-priority skill gaps for each target role?
-   What learning and assessment activities are in progress?
-   What has changed since the last review?
-   What interviews, application deadlines, or tasks are upcoming?
-   Are any integrations out of date or failing?

Dashboard sections:

-   Separate AI/ML Engineer and Software Developer summaries.
-   Priority skill gaps with explanations.
-   Recent GitHub and LeetCode activity.
-   Current learning roadmap.
-   Recent interview assessments.
-   Agent findings awaiting review.
-   Job application status and upcoming deadlines.
-   Integration health and last synchronization times.

Do not show a single unexplained "placement readiness" percentage. Any
readiness indicator must expose its calculation, inputs, confidence, and
limitations.

### 4.2 Personal Profile

The user must be able to:

-   View and edit personal and academic information.
-   Set, prioritize, and update target career paths.
-   Add or edit projects, experience, achievements, and skills.
-   Upload and manage resume versions.
-   Review data extracted from uploaded documents.
-   Correct inaccurate or duplicate records.

### 4.3 Integration Centre

The integration centre manages connections and imports.

Each integration must display:

-   Provider and connection/import status.
-   Permissions or import method.
-   Last successful synchronization.
-   Number of imported records.
-   Sync errors, if any.
-   Manual refresh or re-import action.
-   Disconnect or remove imported data action where applicable.

Priority integrations:

  -----------------------------------------------------------------------
  Integration             Initial supported data  Preferred method
  ----------------------- ----------------------- -----------------------
  GitHub                  Repositories,           Official OAuth and
                          descriptions,           GitHub API
                          languages, README       
                          content, commit         
                          metadata where          
                          permitted               

  LeetCode                Profile information,    User-controlled import
                          solved problems, topic  or permitted
                          and difficulty          profile-based retrieval
                          information where       
                          available               

  Resume                  Education, skills,      PDF/DOCX upload and
                          projects, experience,   parsing
                          achievements            

  College syllabus        Subjects, units,        PDF/DOCX upload and
                          topics, learning        parsing
                          outcomes                

  LinkedIn                Profile details and     User-provided
                          experience supplied by  information or
                          the user                permitted export

  Job application tracker Company, role, source,  Native SelfStudy AI
                          status, dates, notes    module

  Certificates and        Provider, course,       Upload and manual entry
  courses                 topics, completion      
                          date, credential        
                          details                 
  -----------------------------------------------------------------------

**Integration constraints:**

-   Use official APIs and OAuth where available.
-   Do not request or store another platform's password.
-   Do not depend on unofficial APIs or unauthorized scraping.
-   Provide manual CSV, JSON, document, or form-based alternatives where
    direct integration is unavailable.
-   Clearly label imported, manually entered, and inferred information.

### 4.4 Document Processing

The platform must support upload and processing of:

-   Resumes.
-   Academic syllabi.
-   Course certificates.
-   Course notes or learning records where useful.
-   Project documentation.

Processing workflow:

1.  Validate file type and size.
2.  Store the original file securely.
3.  Extract text and metadata.
4.  Identify candidate entities such as skills, courses, projects,
    dates, and qualifications.
5.  Normalize extracted terms.
6.  Present extracted information for user review.
7.  Save approved records and link them to evidence.
8.  Retain document provenance.

The system must handle parsing failures and allow manual correction.

### 4.5 Skill Catalogue and Evidence Ledger

The skill catalogue is the canonical list of skills and concepts used
across the application.

Each skill should support:

-   Unique identifier.
-   Canonical name.
-   Category and subcategory.
-   Aliases and related skills.
-   Prerequisite relationships where relevant.
-   Description.
-   Version or taxonomy metadata where appropriate.

The evidence ledger must record why the system believes the user has
exposure to or proficiency in a skill.

Evidence categories:

-   Claimed: mentioned in a resume or profile.
-   Academic: included in a course or syllabus.
-   Learning: covered in a course or learning activity.
-   Practical: demonstrated in a project or repository.
-   Coding: demonstrated through coding activity or assessments.
-   Assessment: demonstrated in a quiz, mock interview, or structured
    test.
-   Professional: demonstrated through verified work experience, if
    applicable.

Each evidence record should include:

-   Skill reference.
-   Evidence type.
-   Source type and source record.
-   Supporting excerpt, metadata, or result.
-   Date observed or completed.
-   Source URL or document reference, when available.
-   Confidence and verification status.
-   User review status.

The system must distinguish exposure from demonstrated proficiency. A
syllabus mention, resume claim, or certificate must not automatically
establish mastery.

### 4.6 Proficiency and Assessment Engine

Use a transparent proficiency scale:

  -----------------------------------------------------------------------
  Level                   Label                   Meaning
  ----------------------- ----------------------- -----------------------
  0                       No evidence             No relevant evidence
                                                  has been recorded

  1                       Awareness               Can recognize basic
                                                  terms and concepts

  2                       Foundation              Understands
                                                  fundamentals and can
                                                  explain basic concepts

  3                       Practical               Can implement or apply
                                                  the skill independently
                                                  in familiar tasks

  4                       Strong                  Can solve varied
                                                  problems and explain
                                                  design choices

  5                       Advanced                Can handle complex
                                                  applications,
                                                  trade-offs, and
                                                  unfamiliar problems
  -----------------------------------------------------------------------

The platform must store:

-   Proficiency level.
-   Confidence in the estimate.
-   Evidence used in the calculation.
-   Assessment date.
-   Assessment type.
-   Assessor or evaluation method.
-   Changes from previous assessments.

Proficiency must be derived from multiple evidence sources and
structured assessments. The system must not use an LLM-generated score
as the sole source of truth.

Scoring weights should be configurable and versioned. The user must be
able to inspect why a level was assigned and request reassessment.

### 4.7 Career Research

The Career Research Agent and supporting services must:

-   Research selected target roles and relevant job descriptions.
-   Extract skills, tools, frameworks, qualifications, and experience
    requirements.
-   Normalize skills to the canonical catalogue.
-   Identify recurring requirements across collected job descriptions.
-   Distinguish common role requirements from company-specific
    requirements.
-   Preserve job title, company, source URL, location, date collected,
    and source text or permitted excerpt.
-   Mark stale or uncertain findings.
-   Generate a report with supporting sources.

The platform must not present a job-market trend as fact without showing
the source set and collection period.

### 4.8 Skill-Gap Analysis

The skill-gap engine must compare:

-   Skills required by a target role or job description.
-   The user's current evidence.
-   Academic exposure.
-   Practical project evidence.
-   Coding activity.
-   Assessment results.
-   Evidence recency and confidence.

For each skill, display:

-   Required importance.
-   Current proficiency estimate.
-   Evidence available.
-   Evidence missing or weak.
-   Gap severity.
-   Confidence in the finding.
-   Why the skill matters.
-   Recommended next action.

A gap should be described as "insufficient evidence" when the system
cannot establish proficiency, rather than automatically claiming that
the user does not know the skill.

Initial prioritization model:

`Priority(skill) = RoleImportance × GapSeverity × FindingConfidence`

The scoring formula and its inputs must be visible and configurable.
Application deadlines or target dates may be incorporated as a
separately explained urgency factor.

### 4.9 Learning Roadmap

The roadmap must:

-   Convert approved skill-gap findings into learning objectives.
-   Break objectives into manageable tasks.
-   Record prerequisites, resources, estimated effort, and target dates.
-   Allow the user to edit, reorder, defer, or reject tasks.
-   Track not started, in progress, completed, and deferred states.
-   Require user confirmation before marking a task complete based on
    external activity.
-   Link each task to the skill gap it addresses.
-   Reassess the skill after suitable learning or practice.

Agent-generated roadmaps must remain drafts until approved by the user.

### 4.10 AI Interview Coach

The Interview Coach must support:

-   DSA and coding interviews.
-   Java and Python questions.
-   Core computer science subjects.
-   AI/ML and GenAI concepts.
-   Project-specific technical interviews.
-   Role-specific interviews.
-   Behavioural questions.

Initial interaction mode: text-based. Voice can be added later.

Each interview should support:

-   Selected role and interview category.
-   Difficulty and duration.
-   Question history.
-   User responses.
-   Follow-up questions.
-   Structured evaluation.
-   Feedback and suggested improvements.
-   Links to relevant skills and learning tasks.

Evaluation rubric:

-   Technical correctness.
-   Completeness.
-   Reasoning and explanation.
-   Appropriate terminology.
-   Practical application or examples.
-   Communication clarity.

The system must show rubric-level feedback rather than relying only on
one opaque overall score. The user should be able to flag incorrect
evaluations.

Interview results may create new assessment evidence, but must retain
the question, response, rubric, evaluation model/version, and date.

### 4.11 Project Intelligence

The platform should maintain project records with:

-   Project name and description.
-   Problem statement and objectives.
-   Technologies and skills used.
-   Repository and documentation links.
-   User's individual contribution.
-   Architecture and implementation decisions.
-   Limitations and future improvements.
-   Supporting evidence.

Where repository access is authorized, the system may inspect README
files and selected source files to generate project-specific interview
questions.

The system must not infer that the user personally implemented all code
in a team repository. Contribution information should be user-confirmed
or supported by available evidence.

### 4.12 Job Application Tracker

The user must be able to create and manage applications with:

-   Company.
-   Role and job description.
-   Job source URL.
-   Location and work mode.
-   Application deadline.
-   Date applied.
-   Resume version used.
-   Application status.
-   Interview rounds and dates.
-   Notes and follow-up reminders.
-   Outcome and feedback.

Suggested statuses:

-   Saved
-   Researching
-   Ready to apply
-   Applied
-   Assessment
-   Interview
-   Offer
-   Rejected
-   Withdrawn

Applications and external submissions must be controlled by the user.
The initial product must not automatically submit applications.

### 4.13 Personal Knowledge Map

The knowledge graph is an exploration and explanation feature, not the
main dashboard.

It should connect:

-   Person/profile.
-   Skills.
-   Projects and repositories.
-   Courses and certificates.
-   Academic subjects and syllabus topics.
-   Career roles.
-   Job descriptions.
-   Assessments and evidence.

Example relationships:

-   Person targets Role.
-   Role requires Skill.
-   Project demonstrates Skill.
-   Repository uses Skill.
-   Course teaches Skill.
-   Subject covers Skill.
-   Assessment evaluates Skill.
-   Evidence supports Skill.

Required graph views:

1.  Skill exploration view.
2.  Career path view.
3.  Project intelligence view.
4.  Academic coverage view.

Graph usability requirements:

-   Do not render the entire graph by default.
-   Begin with a focused set of nodes.
-   Expand connected nodes on demand.
-   Provide search and filters.
-   Use readable relationship labels.
-   Group nodes by domain.
-   Provide a details panel for the selected node.
-   Offer a table/list alternative.
-   Preserve provenance for every evidence-backed relationship.

------------------------------------------------------------------------

## 5. AI Agent Requirements

The platform must have three collaborating agents coordinated through a
controlled workflow.

### 5.1 Career Research Agent

**Purpose:** Understand external career and job-market requirements.

Responsibilities:

-   Research AI/ML Engineer and Software Developer roles.
-   Collect permitted job-description information.
-   Extract and normalize requirements.
-   Compare job descriptions.
-   Identify recurring and company-specific skills.
-   Generate sourced career reports.

Outputs:

-   Structured job requirements.
-   Role skill summaries.
-   Company-specific findings.
-   Source references and collection dates.
-   Research report.

### 5.2 Personal Skill-Gap Investigation Agent

**Purpose:** Compare the user's personal evidence with career
requirements.

Responsibilities:

-   Inspect authorized personal data.
-   Query the skill and evidence stores.
-   Compare requirements with current proficiency estimates.
-   Identify missing prerequisites and weak evidence.
-   Explain the reason for each gap.
-   Propose learning and assessment actions.
-   Draft roadmap updates.

Outputs:

-   Skill-gap findings.
-   Evidence-backed explanations.
-   Priority ranking.
-   Suggested assessments.
-   Draft roadmap changes.

### 5.3 AI Interview Coach

**Purpose:** Assess knowledge and improve interview performance.

Responsibilities:

-   Generate role-specific and topic-specific questions.
-   Conduct structured mock interviews.
-   Ask follow-up questions.
-   Evaluate answers using explicit rubrics.
-   Identify recurring weaknesses.
-   Create assessment records.
-   Recommend follow-up practice.

Outputs:

-   Interview session.
-   Question and response records.
-   Rubric-level feedback.
-   Assessment evidence.
-   Suggested improvement tasks.

### 5.4 Agent orchestration

Use LangGraph or an equivalent stateful orchestration framework.

The orchestrator must:

-   Maintain structured shared state.
-   Invoke agents through bounded tools.
-   Track workflow status and errors.
-   Persist important checkpoints.
-   Prevent unauthorized tool use.
-   Require approval for consequential actions.
-   Record agent runs and outputs.
-   Support retry and recovery for failed workflows.

Agents must return validated structured outputs, not only free-form
text.

### 5.5 Approval-based autonomy

The following actions may occur without approval:

-   Read authorized profile and integration data.
-   Analyze existing evidence.
-   Research job descriptions.
-   Generate draft reports.
-   Identify potential gaps.
-   Suggest learning resources.
-   Prepare draft roadmap changes.

The following require explicit user approval or confirmation:

-   Applying changes to the official roadmap.
-   Changing target career goals.
-   Deleting or replacing user records.
-   Marking externally completed work as complete.
-   Submitting job applications.
-   Sending messages or other external communications.
-   Taking any other consequential external action.

Every approval request must show the proposed action, reason, supporting
evidence, affected records, and available approve/reject choices.
Approval decisions must be logged.

------------------------------------------------------------------------

## 6. Knowledge and Data Architecture

### 6.1 System of record

PostgreSQL is the authoritative application database.

Neo4j is a derived relationship store used for graph traversal and graph
exploration.

pgvector may be used within PostgreSQL for semantic retrieval. A
separate vector database is not required for the initial release.

### 6.2 Logical data domains

1.  **Profile:** user, education, career goals, projects, experience.
2.  **Integrations:** providers, connections, sync runs, imported
    records.
3.  **Skills and evidence:** skills, aliases, evidence, assessments,
    proficiency snapshots.
4.  **Learning:** courses, syllabus subjects, topics, certificates,
    activities, resources.
5.  **Career intelligence:** roles, companies, job descriptions, role
    requirements.
6.  **Placement:** applications, interviews, rounds, deadlines, notes.
7.  **Agents:** agent runs, findings, recommendations, approval
    requests.
8.  **Roadmap:** objectives, tasks, dependencies, progress.

### 6.3 Core entity fields

  -----------------------------------------------------------------------
  Entity                              Important fields
  ----------------------------------- -----------------------------------
  User                                id, name, email, created_at

  Education                           institution, degree, branch,
                                      graduation_year, semester, CGPA

  CareerGoal                          role_id, priority, target_date

  Integration                         provider, status, last_synced_at,
                                      permission_scope

  SyncRun                             integration_id, status, started_at,
                                      completed_at, error

  Document                            type, storage_key, file_name,
                                      uploaded_at, processing_status

  Skill                               id, canonical_name, category,
                                      description

  SkillAlias                          skill_id, alias

  Evidence                            skill_id, evidence_type,
                                      source_type, source_id,
                                      observed_at, confidence

  SkillAssessment                     skill_id, assessment_type, score,
                                      rubric, assessed_at

  SkillSnapshot                       skill_id, level, confidence,
                                      calculated_at, scoring_version

  Project                             name, description, contribution,
                                      repository_url

  Course                              name, provider, status,
                                      completion_date

  SyllabusSubject                     name, semester, institution

  SyllabusTopic                       subject_id, topic_name

  Certificate                         course_id, issue_date,
                                      credential_reference

  JobRole                             name, description

  Company                             name, website, location

  JobDescription                      company_id, role_id, source_url,
                                      collected_at

  JobSkillRequirement                 job_id, skill_id, importance

  Application                         company_id, role_id, status,
                                      applied_at, deadline

  Interview                           application_id, type, scheduled_at,
                                      status

  InterviewQuestion                   category, topic, difficulty,
                                      question

  InterviewResponse                   question_id, answer, submitted_at

  InterviewEvaluation                 response_id, rubric_scores,
                                      feedback

  AgentRun                            agent_type, status, started_at,
                                      completed_at

  AgentFinding                        agent_run_id, finding_type,
                                      content, evidence_refs

  Recommendation                      title, rationale, priority, status

  ApprovalRequest                     action_type, payload, status,
                                      requested_at, decided_at

  RoadmapItem                         skill_id, objective, status,
                                      due_date
  -----------------------------------------------------------------------

Use UUIDs or another consistent identifier strategy. Add created/updated
timestamps and appropriate indexes. Avoid storing duplicate copies of
the same canonical skill.

### 6.4 Data provenance

Every imported or inferred record should retain:

-   Source provider or document.
-   Source record identifier where available.
-   Source URL or file reference.
-   Retrieval or upload timestamp.
-   Processing version.
-   User verification status.
-   Confidence where inference is involved.

When a source is updated or disconnected, the platform should be able to
identify affected records.

------------------------------------------------------------------------

## 7. Technical Architecture

### 7.1 Recommended stack

  Layer                 Technology
  --------------------- ---------------------------------------
  Frontend              React + TypeScript
  UI styling            Tailwind CSS
  Graph visualization   React Flow or Cytoscape.js
  Backend               Python + FastAPI
  Validation            Pydantic
  ORM and migrations    SQLAlchemy + Alembic
  Primary database      PostgreSQL
  Graph database        Neo4j
  Vector retrieval      pgvector
  Agent orchestration   LangGraph
  Embeddings            Sentence Transformers
  Data analysis         pandas, NumPy, scikit-learn as needed
  Testing               Pytest, Vitest
  Packaging             Docker and Docker Compose

### 7.2 Architecture style

Use a modular monolith for the initial release.

The backend should be organized into modules for:

-   API and authentication.
-   Profile and documents.
-   Integrations.
-   Skill and evidence engine.
-   Career research.
-   Gap analysis.
-   Agents and orchestration.
-   Knowledge graph.
-   Applications and interviews.
-   Approval management.

Use background jobs for document processing, large imports,
synchronization, and long-running agent workflows. A lightweight
scheduler is sufficient initially; introduce a dedicated queue only when
required.

### 7.3 Suggested repository structure

``` text
selfstudy-ai/
├── frontend/
│   └── src/
│       ├── components/
│       ├── pages/
│       ├── features/
│       │   ├── dashboard/
│       │   ├── profile/
│       │   ├── integrations/
│       │   ├── knowledge-map/
│       │   ├── skill-gap/
│       │   ├── agents/
│       │   ├── interviews/
│       │   ├── projects/
│       │   ├── applications/
│       │   └── roadmap/
│       ├── services/
│       └── types/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── database/
│   │   ├── integrations/
│   │   ├── documents/
│   │   ├── intelligence/
│   │   │   ├── skill_extraction/
│   │   │   ├── evidence_engine/
│   │   │   ├── proficiency/
│   │   │   ├── gap_analysis/
│   │   │   └── retrieval/
│   │   ├── agents/
│   │   │   ├── career_research/
│   │   │   ├── skill_gap/
│   │   │   ├── interview_coach/
│   │   │   ├── orchestrator/
│   │   │   └── state/
│   │   ├── graph/
│   │   ├── services/
│   │   └── main.py
│   ├── migrations/
│   └── tests/
├── documents/
├── scripts/
├── docker-compose.yml
├── .env.example
├── .gitignore
├── AGENTS.md
├── README.md
└── REQUIREMENTS.md
```

Create modules incrementally. Do not build empty scaffolding for every
future feature on day one.

------------------------------------------------------------------------

## 8. API Requirements

Use versioned REST endpoints under `/api/v1`.

Suggested endpoint groups:

  Endpoint group          Responsibility
  ----------------------- --------------------------------------------------
  `/profile`              Read and update personal profile
  `/integrations`         Connect, disconnect, inspect, and sync providers
  `/documents`            Upload, process, and retrieve documents
  `/skills`               List skills and inspect evidence
  `/assessments`          Create and retrieve skill assessments
  `/career/roles`         Retrieve target roles and requirements
  `/career/jobs`          Manage collected job descriptions
  `/analysis/skill-gap`   Run and retrieve gap analyses
  `/agents`               Start workflows and inspect agent runs
  `/approvals`            Review, approve, or reject proposed actions
  `/roadmap`              Manage approved learning plans
  `/interviews`           Manage interview sessions and evaluations
  `/applications`         Manage job applications
  `/knowledge-map`        Retrieve filtered graph subgraphs

Long-running operations should return a job or run identifier and expose
status endpoints. Avoid keeping normal HTTP requests open while large
imports or agent workflows execute.

------------------------------------------------------------------------

## 9. Non-Functional Requirements

### 9.1 Security and privacy

-   Use secure authentication even for a personal deployment.
-   Store OAuth tokens and API credentials encrypted.
-   Never commit secrets to Git.
-   Use environment variables or a secrets manager.
-   Request minimum required integration scopes.
-   Use read-only permissions by default.
-   Protect uploaded documents and generated reports.
-   Validate uploads and restrict file types and sizes.
-   Apply authorization checks to all personal data endpoints.
-   Maintain audit logs for approvals and consequential actions.
-   Provide disconnect and data deletion workflows.
-   Do not expose private repository content or personal documents to
    external models without explicit configuration and user awareness.

### 9.2 Reliability

-   Handle unavailable providers and rate limits.
-   Make imports idempotent to avoid duplicate records.
-   Record failed sync attempts.
-   Support retry for recoverable jobs.
-   Preserve original source data where appropriate.
-   Prevent partial processing from silently appearing as complete.
-   Provide clear error messages.

### 9.3 Performance

-   Paginate large repository, job, and application lists.
-   Process documents and large imports asynchronously.
-   Cache stable role and skill metadata where appropriate.
-   Retrieve focused graph subgraphs rather than the complete graph.
-   Avoid unnecessary LLM calls for deterministic operations.

### 9.4 Maintainability

-   Use typed request and response schemas.
-   Maintain database migrations.
-   Separate provider connectors from core business logic.
-   Version scoring rules and agent output schemas.
-   Add unit and integration tests.
-   Document setup, environment variables, and recovery procedures.

### 9.5 Accessibility and usability

-   Responsive desktop-first interface.
-   Consistent navigation and terminology.
-   Clear loading, empty, success, and error states.
-   Keyboard-accessible primary controls.
-   Tables and lists as alternatives to complex graph visualizations.
-   Clear distinction between verified facts, inferred findings, and
    recommendations.

------------------------------------------------------------------------

## 10. User Experience and Navigation

Suggested primary navigation:

1.  Dashboard
2.  My Profile
3.  Integrations
4.  Skills and Evidence
5.  Knowledge Map
6.  Skill Gap Analysis
7.  AI Agents
8.  DSA and Coding
9.  Projects and Resume
10. Learning Roadmap
11. Interview Practice
12. Job Applications

The dashboard should remain the default entry point. The Knowledge Map
should be an optional exploration area, not the only way to understand
relationships.

### 10.1 Visual design requirements

-   Clean, professional SaaS interface.
-   Clear typography and restrained use of colour.
-   Avoid excessive cards, decorative illustrations, and unnecessary
    visual complexity.
-   Use consistent status indicators.
-   Make important actions and approval requests easy to identify.
-   Ensure graphs remain readable and focused.
-   Provide detail panels and table views for graph data.

------------------------------------------------------------------------

## 11. Implementation Plan

Target: an initial usable MVP in approximately eight focused development
weeks. This is a planning estimate, not a guarantee. Integration access,
document quality, and testing may affect the schedule.

### Week 1 --- Foundation and profile

-   Initialize repository and development environment.
-   Set up React, FastAPI, PostgreSQL, and migrations.
-   Implement profile, education, and career goals.
-   Create initial dashboard and navigation.
-   Add secure document upload foundation.

**Exit criteria:** User can create and edit a profile and view the
dashboard.

### Week 2 --- Data ingestion and integrations

-   Implement GitHub OAuth and repository import.
-   Implement LeetCode import/manual entry workflow.
-   Add resume and syllabus parsing.
-   Add certificates and courses.
-   Implement integration status and sync history.

**Exit criteria:** Core personal data can be imported and reviewed.

### Week 3 --- Skill and evidence engine

-   Create canonical skill catalogue and aliases.
-   Extract skills from profile documents and repository metadata.
-   Create evidence records with provenance.
-   Implement initial proficiency rules.
-   Build skill detail and evidence views.

**Exit criteria:** Each stored skill can show its supporting evidence
and source.

### Week 4 --- Career requirements and knowledge map

-   Define role requirement structures for both career paths.
-   Import and normalize job descriptions.
-   Create Neo4j schema and synchronization process.
-   Implement filtered graph queries.
-   Build focused graph views.

**Exit criteria:** User can explore role, project, course, and skill
relationships.

### Week 5 --- Skill-gap engine and Career Research Agent

-   Implement requirement-to-skill matching.
-   Implement explainable gap prioritization.
-   Build sourced research reports.
-   Add Career Research Agent.
-   Add agent run history.

**Exit criteria:** User can compare a target role with personal evidence
and inspect the reasons.

### Week 6 --- Skill-Gap Agent and roadmap

-   Build Personal Skill-Gap Investigation Agent.
-   Generate draft recommendations and learning objectives.
-   Implement roadmap management.
-   Implement approval and rejection workflows.
-   Add progress tracking.

**Exit criteria:** Agent recommendations can be reviewed and approved
before changing the official roadmap.

### Week 7 --- Interview Coach

-   Implement question generation by role and topic.
-   Build text-based mock interview sessions.
-   Add rubric-based evaluation.
-   Store assessment evidence.
-   Connect assessment results to proficiency updates.

**Exit criteria:** Completed interviews produce traceable assessment
records and actionable feedback.

### Week 8 --- Placement tracker and hardening

-   Implement job application tracking.
-   Add user-controlled LinkedIn data import.
-   Complete dashboard summaries.
-   Test end-to-end workflows.
-   Add audit logs, error handling, and security checks.
-   Prepare Docker-based deployment and documentation.

**Exit criteria:** The core platform is usable for ongoing personal
placement preparation.

------------------------------------------------------------------------

## 12. MVP Acceptance Criteria

The initial release is complete when the following conditions are met:

  -----------------------------------------------------------------------
  Area                                Acceptance criterion
  ----------------------------------- -----------------------------------
  Profile                             User can maintain personal,
                                      academic, and career information

  Career paths                        AI/ML Engineer and Software
                                      Developer are tracked separately

  GitHub                              Authorized repository data can be
                                      imported and refreshed

  LeetCode                            User can import or enter available
                                      coding history

  Documents                           Resume, syllabus, and certificates
                                      can be uploaded and reviewed

  Evidence                            Skills have traceable sources and
                                      evidence categories

  Proficiency                         Skill estimates show level,
                                      confidence, and supporting evidence

  Career research                     Role and job requirements are
                                      stored with sources and dates

  Gap analysis                        Gaps show importance, evidence,
                                      confidence, and rationale

  Knowledge map                       Focused, searchable, filtered graph
                                      views work correctly

  Agents                              All three agents can execute their
                                      defined workflows

  Approval                            Consequential changes require
                                      explicit user approval

  Interview Coach                     Evaluations use a structured rubric
                                      and create assessment records

  Roadmap                             Approved learning tasks can be
                                      tracked to completion

  Applications                        User can manage companies, roles,
                                      statuses, and deadlines

  Security                            Credentials are protected and
                                      secrets are excluded from source
                                      control
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 13. Testing Strategy

### Unit tests

-   Skill normalization and alias matching.
-   Evidence classification.
-   Proficiency calculations.
-   Gap-priority calculations.
-   Document field extraction validation.
-   Approval state transitions.

### Integration tests

-   GitHub import and refresh.
-   Database persistence.
-   Neo4j synchronization.
-   Document processing.
-   Agent tool permissions.
-   Approval workflow.
-   Interview assessment storage.

### End-to-end tests

1.  Create profile and set both career goals.
2.  Import a GitHub repository.
3.  Upload resume and syllabus.
4.  Review extracted skills and evidence.
5.  Run a role-based gap analysis.
6.  Review an agent recommendation.
7.  Approve a roadmap change.
8.  Complete a mock interview.
9.  Confirm that assessment evidence is visible in the skill profile.
10. Create and update a job application.

### AI quality checks

-   Require sources for external career claims.
-   Validate agent outputs against schemas.
-   Test for unsupported proficiency claims.
-   Test whether recommendations cite the evidence used.
-   Evaluate interview feedback against reference rubrics.
-   Track hallucinations, failed tool calls, and user corrections.

------------------------------------------------------------------------

## 14. Risks and Mitigations

  -----------------------------------------------------------------------
  Risk                                Mitigation
  ----------------------------------- -----------------------------------
  LeetCode integration limitations    Provide user-controlled import and
                                      manual fallback

  LinkedIn API restrictions           Use user-provided profile data or
                                      permitted exports

  Incorrect skill extraction          Review extracted information and
                                      preserve provenance

  Inflated proficiency estimates      Require multiple evidence types and
                                      structured assessments

  Noisy knowledge graph               Filtered views, focused queries,
                                      expandable nodes

  Agent hallucinations                Structured outputs, source
                                      citations, validation

  Uncontrolled agent actions          Approval gates and audit logs

  Excessive model/API costs           Use deterministic logic where
                                      possible and limit LLM calls

  Stale job requirements              Store source dates and refresh
                                      records

  Sensitive personal data exposure    Encryption, minimum permissions,
                                      secure storage
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 15. Future Enhancements --- Not Required for MVP

-   Voice-based mock interviews.
-   Advanced DSA pattern and weakness analytics.
-   Resume tailoring for individual job descriptions.
-   Company-specific interview preparation.
-   Automated reminders and calendar integration.
-   More detailed project repository analysis.
-   Learning resource recommendations with quality evaluation.
-   Advanced skill dependency and prerequisite analysis.
-   Optional multi-user architecture.
-   Advanced graph analytics.
-   Mobile application.
-   More integrations based on official API availability.

These features should be prioritized only after the core evidence and
skill-gap workflows are reliable.

------------------------------------------------------------------------

## 16. First Development Milestone

The first development milestone should be a complete vertical slice:

1.  Create and edit the personal profile.
2.  Set AI/ML Engineer and Software Developer as target roles.
3.  Connect GitHub using official OAuth.
4.  Import repositories and relevant metadata.
5.  Extract candidate skills.
6.  Ask the user to review extracted skills.
7.  Create evidence records linked to the source repositories.
8.  Display a skill profile with source details.

This milestone validates the core data architecture before adding Neo4j
visualizations or multi-agent workflows.

### Definition of success

SelfStudy AI succeeds when the user can open the platform and reliably
understand:

-   What skills they have evidence for.
-   Which skills they have actually demonstrated.
-   Which requirements matter for each target career path.
-   Where the gaps are and why they matter.
-   What they should do next.
-   Whether their performance is improving over time.

**Product statement:** SelfStudy AI is a personal AI-powered learning
and career intelligence platform that connects a user's skills,
learning, coding activity, projects, and assessments to real career
requirements---helping them identify gaps, improve systematically, and
prepare for interviews and placements with evidence-backed guidance.
