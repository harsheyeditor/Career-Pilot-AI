# CareerPilot AI
## PROJECT_MEMORY.md

> Version: 1.0.0
> Status: Planning (Architecture Frozen)
> Last Updated: July 2026
> Owner: Harsh Sharma
> AI Architect: ChatGPT
> Implementation Partner: Antigravity

---

# Confidentiality

This document serves as the permanent engineering memory of CareerPilot AI.

Every implementation, design decision, architecture modification, dataset integration, machine learning model, API, database schema, UI component, and recommendation engine must follow the rules defined in this document.

If an implementation prompt conflicts with this document, this document takes precedence unless explicitly updated.

---

# Table of Contents

1. Project Identity
2. Vision
3. Mission
4. Problem Statement
5. Why This Product Exists
6. Product Philosophy
7. Target Users
8. User Personas
9. Product Scope
10. Version Scope
11. Product Principles
12. Success Criteria
13. Non-Goals
14. Core User Questions
15. Product Terminology
16. Architecture Freeze Rules

---

# 1. Project Identity

Project Name

CareerPilot AI

Category

AI-Powered Career Intelligence Platform

Version

1.0

Development Style

Agile Development

Architecture

Modular Monolith

Primary Domain

Career Intelligence

Target Industry

Education Technology (EdTech)

Artificial Intelligence

Career Development

Machine Learning

Data Science

---

# 2. Vision

CareerPilot AI exists to help students and professionals make informed career decisions using Artificial Intelligence, Machine Learning, structured knowledge, and explainable recommendations.

The platform should not merely predict outcomes.

It should help users understand:

• where they currently stand

• where they want to go

• what prevents them from reaching that goal

• what actions will produce the highest career growth

CareerPilot AI should become an intelligent career companion rather than a simple prediction tool.

---

# 3. Mission

Our mission is to build a trustworthy, explainable and data-driven career intelligence platform capable of generating personalized career insights using machine learning and knowledge-based reasoning.

Every recommendation must be:

• understandable

• explainable

• actionable

• measurable

Users should leave the platform knowing exactly what to learn next and why.

---

# 4. Problem Statement

Today's career guidance is fragmented.

Salary information exists on one platform.

Job descriptions exist elsewhere.

Learning resources exist somewhere else.

Skill requirements constantly change.

Students struggle to answer questions like:

Am I job-ready?

Which skills should I learn first?

What salary should I expect?

Can I realistically become an AI Engineer?

How long will it take?

CareerPilot AI solves this problem by bringing career intelligence into one platform.

---

# 5. Why This Product Exists

CareerPilot AI is designed to solve five major problems.

Problem 1

Students do not know their current career readiness.

Problem 2

Most career advice is generic.

Problem 3

Learning roadmaps rarely consider individual skill gaps.

Problem 4

Existing platforms explain very little about WHY recommendations are made.

Problem 5

Users cannot easily compare their current profile against their dream career.

---

# 6. Product Philosophy

CareerPilot AI follows one fundamental philosophy:

Explain before recommending.

Never provide recommendations without reasoning.

Never generate predictions that cannot be explained.

Never hide assumptions from users.

Transparency builds trust.

Every prediction should answer:

What?

Why?

How?

What should I do next?

---

# 7. Target Users

Primary Users

• College Students

• Final Year Students

• Fresh Graduates

• Career Switchers

Secondary Users

• Python Developers

• Data Analysts

• AI Enthusiasts

• Machine Learning Engineers

• Working Professionals

---

# 8. User Personas

Persona 1

Name

Rahul

Age

21

Background

Final Year Computer Science Student

Goal

Become a Data Scientist

Pain Points

Doesn't know which skills matter most.

Needs

Roadmap

Salary prediction

Career readiness

---

Persona 2

Name

Ananya

Age

26

Background

Python Developer

Goal

Transition into Machine Learning

Pain Points

Unsure which skills are missing.

Needs

Skill Gap Analysis

Timeline

Learning Plan

---

Persona 3

Name

Rohan

Age

30

Background

Software Engineer

Goal

Increase salary

Pain Points

Doesn't know which skills create maximum salary growth.

Needs

Career Intelligence

Market Insights

Learning ROI

---

# 9. Product Scope

Version 1 focuses exclusively on AI and Data Science careers.

Supported Career Roles

Python Developer

Business Analyst

Data Analyst

Machine Learning Engineer

Data Scientist

AI Engineer

Future versions may include:

Cybersecurity

DevOps

Cloud

Backend

Frontend

UI/UX

Mobile Development

Product Management

---

# 10. Version Scope

Version 1 (Course Submission)

Included

✔ Career Profile

✔ Career Readiness

✔ Salary Prediction

✔ Job Match Prediction

✔ Skill Gap Analysis

✔ Learning Roadmap

✔ Goal Feasibility

✔ Dashboard

✔ Career Intelligence Report

Not Included

✘ Resume Parser

✘ LinkedIn Integration

✘ GitHub Analysis

✘ Live Job APIs

✘ AI Chat Assistant

✘ Interview Coach

✘ ATS Resume Analyzer

---

# 11. Product Principles

CareerPilot AI follows these principles.

1.

Explainability over complexity.

2.

Machine Learning only where prediction is appropriate.

3.

Knowledge Engine for recommendations.

4.

Every recommendation must have reasoning.

5.

Every prediction must include confidence.

6.

Users must always understand why a result was produced.

7.

No hidden scoring.

8.

No black-box recommendations.

---

# 12. Success Criteria

The project is successful if users can answer these five questions after using the platform:

Where do I stand today?

What jobs match my profile?

What salary should I expect?

What skills should I learn next?

How can I reach my target career?

If these questions are answered clearly, the product succeeds.

---

# 13. Non-Goals

CareerPilot AI is NOT:

• A job portal

• A recruitment platform

• A resume builder

• A LinkedIn replacement

• A learning management system

• An online course platform

It is a decision-support system.

---

# 14. Core User Questions

Every feature must answer at least one of these questions.

DISCOVER

Where am I today?

ASPIRE

Where do I want to go?

EVOLVE

How do I get there?

If a feature answers none of these questions, it should not be added.

---

# 15. Product Terminology

Career Readiness

A weighted score representing how prepared a user is for their desired career.

Job Match

The estimated suitability of a user's profile for a target role.

Skill Gap

The difference between a user's current skills and those required for a target role.

Learning Roadmap

A structured sequence of skills and projects designed to close the skill gap.

Goal Feasibility

An estimate of how achievable the user's career goal is based on current profile, target role, available learning time, and experience.

Career Intelligence Report

A comprehensive report combining all predictions and recommendations into one explainable assessment.

---

# 16. Architecture Freeze Rules

The following rules are mandatory.

Do not redesign architecture without approval.

Do not change workflows.

Do not replace explainable logic with black-box AI.

Do not introduce unnecessary complexity.

Do not duplicate business logic.

Maintain modular architecture.

Prefer readability over cleverness.

Every implementation must remain consistent with this document.

This document is the highest authority for CareerPilot AI.

# ============================================================================
# PART 2
# PRODUCT WORKFLOWS & USER JOURNEY
# ============================================================================

# 17. Product Workflow

CareerPilot AI is centered around answering three questions:

1. Where am I today?
2. Where do I want to go?
3. How do I get there?

Every feature in the platform must support one or more of these questions.

No feature should exist outside these workflows.

---

# 18. Primary Workflows

The platform is divided into three major experiences.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

WORKFLOW 1 — DISCOVER

Question

Where am I today?

Purpose

Analyze the user's current career profile.

Inputs

• Education
• Experience
• Skills
• Certifications
• Projects
• Current Salary
• Current Role

Outputs

• Career Readiness Score
• Current Market Salary
• Best Matching Roles
• Strengths
• Weaknesses

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

WORKFLOW 2 — ASPIRE

Question

Where do I want to go?

Purpose

Understand the user's goals.

Inputs

• Dream Role
• Dream Company
• Expected Salary
• Target Timeline
• Weekly Learning Hours

Outputs

• Target Career Profile
• Required Skills
• Expected Salary Range
• Required Experience
• Learning Estimate

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

WORKFLOW 3 — EVOLVE

Question

How do I get there?

Purpose

Generate an action plan.

Outputs

• Skill Gap
• Learning Roadmap
• Recommended Projects
• Recommended Certifications
• Estimated Timeline
• Goal Feasibility
• Progress Tracker

---

# 19. Complete User Journey

Step 1

User Registration

↓

Create Profile

↓

Select Current Skills

↓

Add Education

↓

Add Experience

↓

Choose Target Career

↓

Run Analysis

↓

Receive Career Intelligence Report

↓

Save Report

↓

Track Progress

---

# 20. User Onboarding

The onboarding process should be short but informative.

Screen 1

Welcome

CareerPilot AI

Analyze.

Plan.

Grow.

Button

Start Analysis

---

Screen 2

Education

• Degree
• Branch
• College
• Graduation Year
• CGPA

---

Screen 3

Experience

• Current Role
• Company
• Years of Experience
• Current Salary

---

Screen 4

Technical Skills

Skills should not simply be selected.

Each skill must include proficiency.

Example

Python

○ Beginner

○ Intermediate

○ Advanced

○ Expert

Repeat for all supported skills.

---

Screen 5

Projects

Number of Projects

Project Categories

• Web Development

• Machine Learning

• Data Analysis

• APIs

• Open Source

---

Screen 6

Certifications

Examples

Google

Microsoft

AWS

Coursera

Udemy

Kaggle

---

Screen 7

Career Goal

Dream Role

Dream Company

Target Salary

Timeline

Weekly Study Hours

---

# 21. Dashboard Experience

The dashboard is the home page after analysis.

It should immediately answer:

How am I doing?

Cards

Career Readiness

Current Salary

Target Salary

Goal Progress

Top Job Match

Current Learning Progress

Latest Recommendation

---

# 22. Career Intelligence Report

Every analysis generates a report.

The report contains:

Executive Summary

Career Readiness

Salary Prediction

Job Matches

Skill Gap

Learning Roadmap

Goal Feasibility

Recommended Projects

Recommended Certifications

Recommended Resources

Confidence Scores

Explanation

Next Actions

---

# 23. Decision Tree

The application should internally follow this logic.

User Profile

↓

Normalize Data

↓

Career Analysis

↓

Salary Prediction

↓

Job Prediction

↓

Career Readiness

↓

Skill Gap

↓

Roadmap

↓

Goal Feasibility

↓

Generate Report

---

# 24. User Experience Rules

Always explain results.

Never show only percentages.

Every percentage must have reasoning.

Every recommendation must include:

Why

Estimated Benefit

Learning Time

Difficulty

Priority

---

# 25. Recommendation Rules

Every recommendation must include:

Recommendation

Reason

Priority

Difficulty

Estimated Learning Time

Career Impact

Salary Impact

Confidence Score

Example

Recommendation

Docker

Reason

Required for Machine Learning deployment.

Priority

High

Difficulty

Medium

Learning Time

2–3 Weeks

Expected Career Impact

+8% Job Match

Expected Salary Impact

+₹0.8–1.5 LPA

Confidence

91%

---

# 26. Explainability Rules

Every AI prediction must answer four questions.

What happened?

Why did it happen?

How was it calculated?

What should the user do next?

Example

Predicted Salary

₹10.2 LPA

Reason

Strong Python skills

Relevant ML projects

Good experience

Missing cloud skills

Suggested Action

Learn Docker

Learn AWS

Build one deployment project

---

# 27. Error Handling

If data is missing:

Ask the user.

Never guess.

If confidence is low:

Say so.

Never pretend certainty.

If recommendation quality is poor:

Explain why.

Suggest improving profile completeness.

---

# 28. Progress Tracking

Users should be able to return later.

Update

Skills

Projects

Experience

Certifications

Generate a new report.

Compare

Old Career Score

↓

New Career Score

Show improvements.

---

# 29. Product Personality

CareerPilot AI should behave like:

A career mentor.

Not a search engine.

Not a chatbot.

Not a recruiter.

Tone

Professional

Supportive

Honest

Explainable

Evidence-based

Never exaggerate predictions.

Never promise employment.

Never promise salary.

---

# 30. User Trust Principles

The platform should never:

Guarantee jobs.

Guarantee salary.

Guarantee timelines.

Instead say:

"Based on the available data..."

"This recommendation has high confidence because..."

"Your profile currently aligns with..."

Transparency is mandatory.

# ============================================================================
# PART 3
# AI & INTELLIGENCE ENGINE
# ============================================================================

# 31. AI Philosophy

CareerPilot AI is NOT a chatbot.

CareerPilot AI is NOT a resume checker.

CareerPilot AI is NOT simply a machine learning model.

CareerPilot AI is an explainable Career Intelligence Platform.

The system combines:

• Machine Learning
• Knowledge Engineering
• Decision Rules
• Explainability
• Personalized Recommendations

Every prediction must be explainable.

Every recommendation must have reasoning.

Every roadmap must be personalized.

---

# 32. Intelligence Architecture

The platform consists of three intelligence engines.

────────────────────────────────────────────

Prediction Engine

Responsible for prediction.

Machine Learning Based.

Modules

• Salary Prediction

• Job Match Prediction

────────────────────────────────────────────

Knowledge Engine

Responsible for reasoning.

Rule Based.

Modules

• Skill Gap

• Learning Roadmap

• Career Readiness

• Goal Feasibility

• Skill Importance

────────────────────────────────────────────

Presentation Engine

Responsible for communication.

Modules

• Dashboard

• Reports

• Charts

• Explainability

• Progress Tracking

---

# 33. Career Profile Graph

Instead of treating user information as independent fields,
CareerPilot AI creates a unified Career Profile.

Career Profile

│

├── Education

├── Experience

├── Skills

│     ├── Programming

│     ├── Data

│     ├── Machine Learning

│     ├── Cloud

│     ├── Tools

│     └── Soft Skills

├── Projects

├── Certifications

├── Goals

└── Preferences

Every AI engine reads this profile.

No module should directly read raw user inputs.

---

# 34. Prediction Engine

Machine Learning is used ONLY where prediction is required.

Current Models

Salary Prediction

Job Match Prediction

Future Models

Resume Score

Career Trend Prediction

Salary Growth Prediction

Learning Time Prediction

Interview Success Prediction

Version 1 includes only the first two models.

---

# 35. Salary Prediction

Objective

Estimate current market salary.

Inputs

Education

Experience

Current Role

Skills

Location

Employment Type

Projects

Certifications

Output

Predicted Salary Range

Example

₹9.5 LPA – ₹11.2 LPA

Never predict a single exact value.

Always provide a reasonable range.

Every salary prediction includes:

Confidence

Reasoning

Important Features

Improvement Suggestions

---

# 36. Job Match Prediction

Objective

Recommend suitable career roles.

Example Output

Python Developer

95%

Data Analyst

92%

Machine Learning Engineer

71%

AI Engineer

66%

Business Analyst

60%

Instead of one recommendation,
always return Top 5.

---

# 37. Career Readiness Engine

Career Readiness is NOT a machine learning prediction.

It is an explainable weighted score.

Default Weighting

Technical Skills

35%

Experience

25%

Projects

15%

Education

10%

Certifications

10%

Portfolio

5%

Formula

Career Readiness

=

Weighted Average

Result

0–100

Levels

0–30

Beginner

31–55

Learning

56–75

Intermediate

76–90

Job Ready

91–100

Industry Ready

---

# 38. Skill Importance Engine

Every skill has an importance score.

Example

Target Role

Machine Learning Engineer

Python

10

Statistics

9

Machine Learning

10

TensorFlow

9

Git

8

Docker

8

AWS

7

Linux

6

Importance Scores determine

Career Readiness

Roadmap Priority

Job Match

Recommendation Ranking

---

# 39. Skill Gap Engine

Skill Gap

=

Required Skills

-

Current Skills

Every missing skill receives

Priority

Importance

Difficulty

Estimated Learning Time

Prerequisites

Salary Impact

Career Impact

Confidence

Example

Docker

Priority

High

Importance

8/10

Learning Time

3 Weeks

Difficulty

Intermediate

Career Impact

+7%

Salary Impact

+₹0.8L

Confidence

90%

---

# 40. Learning Roadmap Engine

Roadmaps are dependency driven.

Incorrect

Deep Learning

↓

Python

Correct

Python

↓

NumPy

↓

Pandas

↓

Statistics

↓

Machine Learning

↓

Deep Learning

↓

TensorFlow

↓

Projects

↓

Deployment

↓

Cloud

Every roadmap is automatically generated.

---

# 41. Goal Feasibility Engine

Goal

Estimate whether the user's career target is realistic.

Inputs

Current Salary

Target Salary

Current Skills

Target Role

Timeline

Weekly Learning Hours

Outputs

Success Probability

Estimated Timeline

Critical Missing Skills

Experience Gap

Recommendation

Example

Target

AI Engineer

Target Salary

₹18 LPA

Timeline

8 Months

Output

Success Probability

72%

Estimated Timeline

10–12 Months

Critical Skills

Docker

TensorFlow

AWS

---

# 42. Recommendation Engine

Every recommendation follows one structure.

Recommendation

Reason

Importance

Difficulty

Learning Time

Expected Benefit

Confidence

Example

Recommendation

Learn Docker

Reason

Required by 82% of ML Engineer profiles.

Difficulty

Medium

Learning Time

2 Weeks

Expected Benefit

+8% Job Match

Confidence

91%

---

# 43. Explainability Engine

CareerPilot AI never outputs numbers without explanations.

Every prediction includes

Prediction

↓

Reason

↓

Evidence

↓

Suggested Action

Example

Predicted Salary

₹10.6 LPA

Reason

Strong Python

Strong SQL

Relevant Projects

Missing Cloud Skills

Suggested Action

Learn Docker

Build Deployment Project

Improve AWS Knowledge

---

# 44. Confidence Engine

Every AI output contains a confidence score.

Confidence is based on

Data Completeness

Model Confidence

Skill Coverage

Profile Similarity

Example

Salary Prediction

Confidence

89%

Job Match

Confidence

94%

Roadmap

Confidence

91%

Low confidence predictions should clearly state

"Additional profile information can improve recommendation quality."

---

# 45. Intelligence Rules

Machine Learning predicts.

Knowledge Engine explains.

Recommendation Engine advises.

Presentation Engine communicates.

Never mix responsibilities.

Maintain modular intelligence architecture.

---

# 46. AI Ethics

CareerPilot AI must never

Guarantee employment

Guarantee salary

Guarantee promotions

Guarantee success

Instead use wording like

"Based on your profile..."

"Current analysis suggests..."

"Estimated..."

"Recommended..."

Maintain transparency.

---

# 47. Future AI Modules (Version 2)

Resume Parser

GitHub Analyzer

LinkedIn Analyzer

Interview Readiness

ATS Resume Score

Learning Progress Prediction

Industry Trend Prediction

AI Mentor Chat

These are out of scope for Version 1.

# ============================================================================
# PART 4
# SYSTEM ARCHITECTURE
# ============================================================================

# 48. Architecture Philosophy

CareerPilot AI follows a modular architecture.

Every module must have one responsibility.

No module should directly access another module's internal implementation.

Communication happens only through defined interfaces.

Principles

• High Cohesion

• Low Coupling

• Separation of Concerns

• Feature First Development

• Scalable Architecture

---

# 49. High-Level Architecture

                            CareerPilot AI

                                   │

        ┌──────────────────────────┼───────────────────────────┐

        │                          │                           │

    Frontend                  Backend                    AI Engine

    React TS                  FastAPI                ML + Knowledge

        │                          │                           │

        └────────────── REST API Communication ────────────────┘

                                   │

                            PostgreSQL Database

                                   │

                        Knowledge Base Repository

---

# 50. System Components

CareerPilot AI consists of six major systems.

1. Presentation Layer

2. Backend API Layer

3. Machine Learning Layer

4. Knowledge Engine

5. Database Layer

6. Reporting Layer

Each system must remain independent.

---

# 51. Presentation Layer

Technology

React

TypeScript

TailwindCSS

Shadcn UI

Responsibilities

Display information

Collect user inputs

Call APIs

Render dashboards

Render reports

Handle loading states

Handle errors

Never perform business logic.

Never calculate AI outputs.

---

# 52. Backend Layer

Technology

FastAPI

Responsibilities

Authentication

Validation

Business Logic

Database Access

Calling ML Models

Calling Recommendation Engine

Generating Reports

Never render UI.

---

# 53. AI Layer

Contains

Salary Model

Job Match Model

Career Readiness Engine

Skill Gap Engine

Goal Feasibility Engine

Learning Roadmap Engine

Responsibilities

Predictions

Reasoning

Recommendations

Confidence Scores

---

# 54. Knowledge Base

Purpose

Store domain knowledge.

Contains

Roles

Skills

Skill Dependencies

Projects

Learning Time

Learning Difficulty

Certifications

Resources

Companies

Version 1 uses static structured data.

Version 2 may support dynamic updates.

---

# 55. Database Layer

Stores

Users

Profiles

Skills

Reports

Roadmaps

Predictions

History

No ML models should be stored inside database.

Models remain inside /models.

---

# 56. Reporting Layer

Responsible for

Career Intelligence Report

PDF Export

Dashboard Data

Charts

Analytics

Comparison Reports

---

# 57. Request Flow

User

↓

Frontend

↓

API

↓

Validation

↓

Business Service

↓

ML Engine

↓

Knowledge Engine

↓

Merge Results

↓

Response

↓

Frontend Dashboard

---

# 58. Folder Structure

careerpilot-ai/

│

├── frontend/

│

├── backend/

│

├── datasets/

│

├── models/

│

├── knowledge_base/

│

├── notebooks/

│

├── reports/

│

├── docs/

│

├── scripts/

│

├── tests/

│

└── docker/

---

# 59. Frontend Structure

src/

components/

layouts/

pages/

hooks/

services/

store/

routes/

types/

utils/

assets/

styles/

---

# 60. Backend Structure

backend/

app/

api/

core/

database/

models/

schemas/

services/

repositories/

ml/

knowledge/

utils/

config/

middleware/

tests/

---

# 61. Service Architecture

Every feature gets its own service.

Example

CareerService

SalaryService

JobService

SkillService

RoadmapService

ReportService

Never place business logic inside API routes.

---

# 62. Repository Pattern

Services never communicate directly with database.

Instead

API

↓

Service

↓

Repository

↓

Database

Advantages

Easy testing

Easy maintenance

Loose coupling

---

# 63. ML Module Structure

ml/

salary/

job_match/

preprocessing/

training/

evaluation/

prediction/

saved_models/

Each model has

Training

Evaluation

Prediction

Utilities

---

# 64. Knowledge Base Structure

knowledge/

roles.json

skills.json

companies.json

projects.json

learning_paths.json

resources.json

skill_graph.json

importance.json

Everything should be editable without touching code.

---

# 65. Communication Rules

Frontend

↓

REST API

↓

Business Services

↓

ML + Knowledge

↓

Database

Modules should never skip layers.

Example

Frontend must NEVER call ML directly.

---

# 66. Error Handling

Every API returns

{
    "success": true,
    "message": "...",
    "data": {},
    "errors": []
}

Never return inconsistent responses.

---

# 67. Logging

Application Logs

API Logs

Prediction Logs

Error Logs

Performance Logs

Every prediction should be traceable.

---

# 68. Security

JWT Authentication

Password Hashing

Input Validation

SQL Injection Protection

CORS

Environment Variables

Secrets never stored in repository.

---

# 69. Scalability

Version 1

Modular Monolith

Version 2

Microservices Ready

Architecture should support future separation without major rewrites.

---

# 70. Performance

Lazy Loading

Caching

Pagination

Optimized Queries

Model Loading Cache

Batch Predictions

Avoid repeated model loading.

---

# 71. Deployment

Frontend

Vercel

Backend

Render

Database

Supabase PostgreSQL

Storage

GitHub

Documentation

GitHub Wiki

---

# 72. Documentation Rules

Every module must contain

README

Purpose

Dependencies

Public Functions

Future Improvements

Examples

Documentation is mandatory.

---

# 73. Architecture Principles

Single Responsibility

Open Closed Principle

Dependency Injection

Reusable Components

Type Safety

Feature Isolation

No Circular Dependencies

Readable Code First

Maintainability over cleverness

---

# 74. Version Strategy

Version 1

Course Submission

Version 1.5

Portfolio Improvements

Version 2

Startup MVP

Architecture must support all future versions.

# ============================================================================
# PART 5
# DATABASE DESIGN & API CONTRACT
# ============================================================================

# 75. Database Philosophy

CareerPilot AI stores only user information,
analysis history and platform data.

Machine Learning models are NEVER stored
inside the database.

Knowledge Base is independent.

Predictions are reproducible.

Database must remain normalized.

---

# 76. Database Overview

Version 1 Database

Users
│
├── Profiles
│
├── User Skills
│
├── User Projects
│
├── User Certifications
│
├── Career Goals
│
├── Analysis Reports
│
└── Learning Roadmaps

Knowledge Base

Roles

Skills

Companies

Projects

Resources

Learning Paths

---

# 77. Entity Relationship Diagram

Users
│
├──── Profile
│
├──── Skills
│
├──── Projects
│
├──── Certifications
│
├──── Career Goals
│
├──── Reports
│
└──── Roadmaps

Roles
│
├──── Required Skills
│
├──── Salary Range
│
├──── Learning Path
│
└──── Companies

---

# 78. USERS TABLE

Purpose

Authentication

Columns

id

email

password_hash

created_at

updated_at

status

Indexes

email

---

# 79. PROFILE TABLE

Purpose

Career Profile

Columns

profile_id

user_id

full_name

age

gender (optional)

country

state

city

degree

branch

cgpa

experience_years

current_role

current_company

current_salary

preferred_location

created_at

updated_at

---

# 80. USER_SKILLS TABLE

Purpose

Store skills and proficiency.

Columns

id

user_id

skill_name

category

proficiency

confidence

last_updated

Example

Python

Advanced

95%

Docker

Intermediate

80%

---

# 81. USER_PROJECTS TABLE

Columns

id

user_id

project_name

category

difficulty

github_url

duration

completed

---

# 82. USER_CERTIFICATIONS

Columns

id

user_id

certification_name

provider

issue_date

credential_url

---

# 83. CAREER_GOALS

Columns

id

user_id

dream_role

dream_company

target_salary

target_timeline

weekly_learning_hours

priority

---

# 84. ANALYSIS_REPORTS

Purpose

Store generated reports.

Columns

id

user_id

career_readiness

salary_prediction

salary_confidence

job_matches

goal_feasibility

overall_confidence

generated_at

---

# 85. ROADMAPS

Columns

id

user_id

roadmap_json

completion_percentage

estimated_duration

generated_at

---

# 86. KNOWLEDGE TABLES

Version 1

roles

skills

companies

learning_paths

projects

resources

skill_graph

importance

These are read-only.

---

# 87. API Philosophy

Every API

Accepts JSON

Returns JSON

Versioned

RESTful

Stateless

Consistent

---

# 88. Response Format

Every response

{

"success": true,

"message": "",

"data": {},

"errors": []

}

Never change this format.

---

# 89. Authentication APIs

POST

/api/v1/auth/register

POST

/api/v1/auth/login

POST

/api/v1/auth/logout

GET

/api/v1/auth/me

PUT

/api/v1/auth/change-password

---

# 90. Profile APIs

GET

/profile

PUT

/profile

POST

/profile/complete

DELETE

/profile

---

# 91. Skills APIs

GET

/skills

POST

/skills

PUT

/skills/{id}

DELETE

/skills/{id}

---

# 92. Projects APIs

GET

/projects

POST

/projects

PUT

/projects/{id}

DELETE

/projects/{id}

---

# 93. Certifications APIs

GET

/certifications

POST

/certifications

PUT

/certifications/{id}

DELETE

/certifications/{id}

---

# 94. Career Analysis APIs

POST

/analyze

Purpose

Runs complete AI pipeline.

Returns

Career Readiness

Salary Prediction

Job Matches

Skill Gap

Roadmap

Goal Feasibility

Confidence

Recommendations

---

# 95. Salary APIs

POST

/predict/salary

Input

Career Profile

Output

Salary Range

Confidence

Reasoning

---

# 96. Job APIs

POST

/predict/jobs

Returns

Top 5 Roles

Match %

Confidence

---

# 97. Roadmap APIs

POST

/roadmap/generate

Returns

Learning Roadmap

Timeline

Projects

Resources

---

# 98. Reports APIs

GET

/reports

GET

/reports/{id}

DELETE

/reports/{id}

---

# 99. Dashboard APIs

GET

/dashboard

Returns

Career Readiness

Salary

Goal Progress

Learning Progress

Latest Recommendations

Recent Reports

---

# 100. Validation Rules

Email

Valid Email

Password

Minimum 8 Characters

CGPA

0–10

Experience

0–40 Years

Salary

Positive Integer

Learning Hours

1–60

Skill Proficiency

Beginner

Intermediate

Advanced

Expert

---

# 101. Error Codes

400

Bad Request

401

Unauthorized

403

Forbidden

404

Not Found

409

Conflict

422

Validation Failed

500

Internal Server Error

---

# 102. API Documentation

Every endpoint includes

Purpose

Request Body

Response Body

Validation

Example

Possible Errors

Authentication Required

Swagger/OpenAPI generated automatically.

---

# 103. Database Rules

Never duplicate data.

Never hardcode IDs.

Always use UUIDs where appropriate.

Always validate foreign keys.

Soft delete for user-generated content.

Maintain referential integrity.

---

# 104. Future Expansion

Database should support

Resume Parser

GitHub Integration

LinkedIn Import

Interview History

Learning Analytics

Job Tracking

Portfolio Tracking

without redesigning the schema.

# ============================================================================
# PART 6
# MACHINE LEARNING PIPELINE & DATA SCIENCE ARCHITECTURE
# ============================================================================

# 105. AI/ML Philosophy

CareerPilot AI follows an Explainable AI (XAI) philosophy.

The purpose of Machine Learning is to make predictions.

The purpose of the Knowledge Engine is to explain those predictions and generate actionable recommendations.

Machine Learning must never replace business reasoning.

Every prediction must be explainable.

---

# 106. AI Pipeline Overview

                     Raw Dataset
                           │
                           ▼
                  Data Validation
                           │
                           ▼
                 Data Cleaning
                           │
                           ▼
            Exploratory Data Analysis
                           │
                           ▼
               Feature Engineering
                           │
                           ▼
             Feature Transformation
                           │
                           ▼
                 Train/Test Split
                           │
                           ▼
             Model Training Pipeline
                           │
                           ▼
              Model Evaluation
                           │
                           ▼
              Best Model Selection
                           │
                           ▼
                  Model Export (.pkl)
                           │
                           ▼
                FastAPI Inference API
                           │
                           ▼
              Knowledge Engine
                           │
                           ▼
             Career Intelligence Report

---

# 107. ML Modules

Version 1

Module 1

Salary Prediction

Type

Regression

--------------------------

Module 2

Job Match Prediction

Type

Classification

Future

Career Growth Prediction

Skill Demand Prediction

Interview Readiness

Resume Score

Learning Progress

---

# 108. Dataset Strategy

Version 1 uses multiple datasets.

salary_dataset.csv

Purpose

Salary Prediction

--------------------------

jobs_dataset.csv

Purpose

Job Match Prediction

--------------------------

skills.json

Purpose

Knowledge Base

--------------------------

learning_paths.json

Purpose

Roadmap

--------------------------

companies.json

Purpose

Company Intelligence

No model depends on a single dataset.

---

# 109. Data Validation

Before training

Remove duplicate rows

Handle missing values

Check invalid categories

Remove impossible salaries

Validate experience

Validate CGPA

Validate categorical fields

Training never starts until validation passes.

---

# 110. Data Cleaning

Rules

Remove duplicates

Fill missing values

Remove invalid records

Normalize text

Remove unnecessary columns

Convert units

Standardize categories

---

# 111. Exploratory Data Analysis

EDA must include

Dataset Shape

Feature Types

Missing Values

Correlation Matrix

Distribution Analysis

Outlier Detection

Salary Distribution

Experience Distribution

Skill Frequency

Target Distribution

Visualizations

Histogram

Box Plot

Heatmap

Bar Chart

Scatter Plot

Pair Plot (if useful)

---

# 112. Feature Engineering

Examples

Years of Experience

Number of Skills

Project Count

Certification Count

Learning Hours

Skill Score

Experience Score

Education Level Encoding

Career Stage

Goal Difficulty

No handcrafted feature should be undocumented.

---

# 113. Feature Encoding

Categorical Features

One Hot Encoding

Ordinal Encoding (where appropriate)

Boolean Encoding

Numeric Scaling

StandardScaler

or

MinMaxScaler

depending on model requirements.

---

# 114. Train/Test Split

Default

80%

Training

20%

Testing

Random State

Fixed

for reproducibility.

---

# 115. Salary Prediction Model

Objective

Predict market salary.

Candidate Models

Linear Regression

Random Forest Regressor

Gradient Boosting

XGBoost (Optional)

Model Selection

Lowest MAE

Lowest RMSE

Highest R²

---

# 116. Job Match Model

Objective

Predict suitable roles.

Candidate Models

Logistic Regression

Random Forest

Decision Tree

Gradient Boosting

Evaluation

Accuracy

Precision

Recall

F1 Score

Confusion Matrix

---

# 117. Model Evaluation

Regression

MAE

RMSE

R²

MAPE (Optional)

Classification

Accuracy

Precision

Recall

F1

Confusion Matrix

ROC-AUC (Optional)

---

# 118. Model Comparison

Every trained model must be compared.

Never assume one model is best.

Create a comparison table.

Example

Model

Accuracy

Training Time

Prediction Time

Advantages

Disadvantages

Reason for Selection

---

# 119. Model Versioning

Directory

/models/

salary_model_v1.pkl

job_model_v1.pkl

metadata.json

Each model stores

Version

Training Date

Dataset Version

Metrics

Features Used

Algorithm

---

# 120. Inference Pipeline

User Profile

↓

Validation

↓

Feature Transformation

↓

Salary Prediction

↓

Job Prediction

↓

Knowledge Engine

↓

Recommendations

↓

Career Intelligence Report

Training logic must never run during inference.

---

# 121. Explainability

Every prediction includes

Prediction

Confidence

Top Contributing Features

Suggested Improvements

Example

Predicted Salary

₹10.5 LPA

Top Contributors

Experience

Python

Projects

Education

Missing Cloud Skills

---

# 122. Confidence Score

Confidence is calculated using

Prediction Stability

Feature Completeness

Training Performance

Profile Similarity

Never generate arbitrary confidence percentages.

---

# 123. Knowledge Engine Integration

Machine Learning outputs become inputs for the Knowledge Engine.

Example

Salary Model

↓

₹10.2 LPA

↓

Knowledge Engine

↓

"Learning Docker and AWS could increase salary potential."

ML never generates recommendations directly.

---

# 124. Reproducibility

Every experiment must store

Dataset Version

Random Seed

Algorithm

Hyperparameters

Metrics

Training Time

Git Commit (optional)

This ensures experiments can be reproduced.

---

# 125. Future AI Roadmap

Version 2

Resume Parser

GitHub Profile Analysis

LinkedIn Analysis

Skill Demand Forecasting

Learning Progress Prediction

Interview Readiness Prediction

Industry Trend Analysis

These are intentionally excluded from Version 1.

---

# 126. AI Ethics & Limitations

CareerPilot AI provides guidance based on available data.

It does not guarantee:

Employment

Salary

Promotion

Interview Success

Users must be informed that predictions are estimates, not guarantees.

# ============================================================================
# PART 7
# KNOWLEDGE BASE & RECOMMENDATION ENGINE
# ============================================================================

# 127. Knowledge Engine Philosophy

Machine Learning predicts.

Knowledge explains.

Recommendations guide.

CareerPilot AI separates prediction from reasoning.

Prediction answers

"What is likely?"

Knowledge answers

"What should I do?"

This separation makes recommendations explainable,
maintainable and easy to improve.

---

# 128. Knowledge Base Overview

The Knowledge Base is a structured repository containing
career-specific knowledge.

It is independent from Machine Learning.

The Knowledge Base contains

• Career Roles

• Skills

• Skill Categories

• Skill Dependencies

• Companies

• Salary Bands

• Certifications

• Learning Paths

• Portfolio Projects

• Learning Resources

Version 1 uses JSON files.

Version 2 may migrate to a database.

---

# 129. Knowledge Base Structure

knowledge_base/

roles.json

skills.json

skill_categories.json

skill_dependencies.json

companies.json

projects.json

resources.json

learning_paths.json

salary_ranges.json

importance_scores.json

career_levels.json

Everything should be editable without changing code.

---

# 130. Career Roles

Each role contains

Role Name

Description

Required Skills

Preferred Skills

Minimum Experience

Salary Range

Difficulty

Recommended Projects

Recommended Certifications

Example

Machine Learning Engineer

Required Skills

Python

Machine Learning

Statistics

TensorFlow

Git

Docker

SQL

Preferred Skills

AWS

Linux

FastAPI

MLOps

---

# 131. Skills Database

Every skill contains

Skill Name

Category

Difficulty

Learning Time

Importance

Prerequisites

Resources

Example

Python

Category

Programming

Difficulty

Easy

Learning Time

4 Weeks

Importance

10

Prerequisites

None

---

# 132. Skill Categories

Programming

Data Analysis

Machine Learning

Deep Learning

Cloud

DevOps

Databases

Visualization

Soft Skills

Projects

Career readiness should evaluate every category separately.

---

# 133. Skill Dependency Graph

The roadmap generator depends on this graph.

Example

Python

↓

NumPy

↓

Pandas

↓

Statistics

↓

Machine Learning

↓

Deep Learning

↓

TensorFlow

↓

Deployment

↓

Cloud

The roadmap must always follow dependencies.

---

# 134. Skill Importance Scores

Every role has different priorities.

Example

Role

Data Analyst

SQL

10

Excel

9

Power BI

9

Python

8

Machine Learning

5

----------------------------------------

Role

Machine Learning Engineer

Python

10

Machine Learning

10

Statistics

9

TensorFlow

9

Docker

8

AWS

7

These values influence

Career Readiness

Job Match

Roadmap

Recommendations

---

# 135. Learning Time Database

Each skill stores

Estimated Time

Difficulty

Prerequisites

Example

Docker

Difficulty

Intermediate

Learning Time

2 Weeks

Prerequisites

Linux

Git

---

# 136. Company Intelligence

Each company profile stores

Company Name

Typical Roles

Required Skills

Preferred Skills

Technology Stack

Salary Band

Example

Google

Preferred Skills

Python

TensorFlow

System Design

Algorithms

Docker

Kubernetes

Git

---

# 137. Project Intelligence

Every career role recommends portfolio projects.

Example

Target Role

Data Scientist

Projects

Customer Churn

Recommendation System

Sales Forecasting

Fraud Detection

NLP Sentiment Analysis

----------------------------------------

Target Role

Machine Learning Engineer

Projects

End-to-End ML Pipeline

Image Classification

Object Detection

LLM Chatbot (Version 2)

Model Deployment

Projects should be ordered from beginner to advanced.

---

# 138. Certification Intelligence

Example

Target Role

Machine Learning Engineer

Recommended

Google ML

AWS ML

Azure AI

TensorFlow Developer

Importance

High

Version 1 uses curated recommendations.

---

# 139. Learning Resource Engine

Each skill links to

Official Documentation

YouTube

Kaggle

GitHub

Practice Platform

Books

Version 1 should prioritize free resources.

---

# 140. Recommendation Engine

Every recommendation follows the same structure.

Recommendation

Reason

Importance

Difficulty

Learning Time

Career Impact

Salary Impact

Confidence

Resources

Example

Recommendation

Docker

Reason

Frequently required for ML deployment.

Priority

High

Difficulty

Medium

Learning Time

2 Weeks

Career Impact

High

Salary Impact

+₹1.2 LPA (Estimated)

Confidence

91%

Resources

Docker Docs

Docker Curriculum

YouTube Playlist

---

# 141. Recommendation Ranking

Recommendations are ranked using

Importance

×

Career Impact

×

Learning Efficiency

×

Goal Alignment

÷

Difficulty

Higher score

Higher priority

---

# 142. Learning Roadmap Generation

Inputs

Current Skills

Target Role

Available Learning Hours

Timeline

Roadmap Generation

↓

Remove Known Skills

↓

Find Missing Skills

↓

Sort by Dependencies

↓

Sort by Importance

↓

Estimate Timeline

↓

Generate Weekly Plan

---

# 143. Goal Gap Analysis

Compare

Current Career Profile

↓

Target Career Profile

Calculate

Skill Gap

Experience Gap

Certification Gap

Project Gap

Education Gap

Generate

Priority Action Plan

---

# 144. Recommendation Categories

Immediate

Complete This Week

----------------------------------------

Short Term

1 Month

----------------------------------------

Medium Term

3 Months

----------------------------------------

Long Term

6–12 Months

Users should never receive overwhelming recommendations.

---

# 145. Resource Prioritization

Priority Order

Official Documentation

↓

Hands-on Practice

↓

Project

↓

Certification

↓

Interview Questions

Learning should always end with building a project.

---

# 146. Explainability Rules

Every recommendation must answer

Why is this recommended?

What happens if I learn it?

How long will it take?

How difficult is it?

How much career impact does it have?

Never recommend without explanation.

---

# 147. Future Knowledge Base Expansion

Version 2

Cybersecurity

DevOps

Cloud

Backend

Frontend

Mobile

Blockchain

Product Management

UI/UX

Data Engineering

Knowledge Base should support unlimited career domains.

---

# 148. Knowledge Engine Rules

Knowledge is versioned.

Knowledge is documented.

Knowledge is editable.

Knowledge never depends on ML predictions.

ML predicts.

Knowledge recommends.

Keep both systems independent.

# ============================================================================
# PART 8
# ENGINEERING STANDARDS & DEVELOPMENT GUIDELINES
# ============================================================================

# 149. Engineering Philosophy

CareerPilot AI is developed as production-quality software.

The objective is not merely to complete the project.

The objective is to build maintainable, scalable and readable software.

Every implementation must prioritize

• Readability

• Maintainability

• Reusability

• Testability

• Scalability

Code written today should still be understandable after one year.

---

# 150. Development Principles

The project follows

SOLID Principles

DRY (Don't Repeat Yourself)

KISS (Keep It Simple)

YAGNI (You Aren't Gonna Need It)

Composition over Inheritance

Convention over Configuration

Feature-first Architecture

---

# 151. Folder Standards

Frontend

src/

components/

pages/

layouts/

hooks/

services/

types/

utils/

store/

routes/

assets/

styles/

Backend

backend/

app/

api/

core/

database/

schemas/

models/

repositories/

services/

knowledge/

ml/

utils/

middleware/

tests/

config/

Never mix responsibilities.

---

# 152. Naming Conventions

Files

career_service.py

salary_model.py

job_routes.py

React Components

CareerDashboard.tsx

SalaryCard.tsx

SkillGapChart.tsx

Variables

camelCase

Functions

camelCase

Classes

PascalCase

Constants

UPPER_SNAKE_CASE

Database Tables

snake_case

API Endpoints

kebab-case

---

# 153. Frontend Standards

Use

React

TypeScript

TailwindCSS

shadcn/ui

React Hook Form

Zod Validation

TanStack Query

Framer Motion

Rules

No inline business logic.

Components must be reusable.

Forms must validate.

Loading states are mandatory.

Error states are mandatory.

Empty states are mandatory.

Dark mode support required.

---

# 154. Backend Standards

Use

FastAPI

Pydantic

SQLAlchemy

Alembic (future)

Repository Pattern

Service Layer

Rules

Routes contain no business logic.

Services contain business logic.

Repositories handle database operations.

Validation handled by Pydantic.

---

# 155. API Standards

REST API

JSON Only

Versioned

/api/v1/

Every endpoint returns

{
    "success": true,
    "message": "",
    "data": {},
    "errors": []
}

Consistent responses are mandatory.

---

# 156. Error Handling

Never expose stack traces.

Always return user-friendly messages.

Log technical details internally.

Validation errors must explain the issue clearly.

---

# 157. Logging Standards

Application Logs

API Logs

Authentication Logs

Prediction Logs

Performance Logs

Error Logs

Log levels

DEBUG

INFO

WARNING

ERROR

CRITICAL

---

# 158. Environment Variables

Never hardcode secrets.

Store

DATABASE_URL

SECRET_KEY

JWT_SECRET

MODEL_DIRECTORY

API_VERSION

Environment files must never be committed.

---

# 159. Git Workflow

Branches

main

develop

feature/*

bugfix/*

hotfix/*

release/*

Never commit directly to main.

---

# 160. Commit Convention

Format

type(scope): description

Examples

feat(auth): add login endpoint

fix(api): validate salary input

docs(memory): update AI architecture

style(frontend): improve dashboard spacing

refactor(service): simplify recommendation engine

---

# 161. Pull Request Checklist

Before merging

✓ Code builds successfully

✓ Lint passes

✓ Tests pass

✓ Documentation updated

✓ No console errors

✓ No duplicate logic

✓ Reviewed

---

# 162. Code Quality Rules

Maximum function length

≈50 lines (guideline)

Maximum file length

≈400 lines (guideline)

Avoid deeply nested logic.

Extract reusable helpers.

Prefer clarity over cleverness.

---

# 163. Documentation Rules

Every module must contain

Purpose

Inputs

Outputs

Dependencies

Examples

Future Improvements

Public functions require docstrings.

---

# 164. Testing Strategy

Backend

pytest

Frontend

Vitest

Coverage Targets

Critical services

≥90%

Utilities

≥90%

UI Components

Meaningful interaction tests

The goal is reliable behavior rather than chasing 100% coverage.

---

# 165. Performance Standards

Frontend

Lazy loading

Memoization where appropriate

Optimized rendering

Backend

Cache ML models

Reuse database sessions

Avoid repeated calculations

Database

Indexes

Pagination

Efficient queries

---

# 166. Security Standards

Passwords

bcrypt hashing

Authentication

JWT

Input Validation

Pydantic

SQL Injection

ORM Protection

XSS

Input sanitization

CORS

Configured

Rate Limiting

Version 2

---

# 167. Accessibility Standards

Semantic HTML

Keyboard Navigation

ARIA Labels

Color Contrast

Responsive Design

Minimum touch targets for mobile

Accessibility should be considered from the beginning.

---

# 168. UI Standards

Design Language

Minimal

Professional

Modern

Dashboard Style

Analytics Focused

Cards

Rounded

Consistent spacing

Typography

Inter

Charts

Recharts

Animations

Subtle only

Never distract from data.

---

# 169. AI Standards

Predictions must include

Confidence

Reasoning

Top Factors

Suggested Actions

Recommendations must include

Importance

Difficulty

Learning Time

Expected Impact

Never output unexplained numbers.

---

# 170. Review Rules

Before accepting any implementation

Verify

Architecture consistency

Naming conventions

Folder placement

Business logic separation

Performance

Security

Documentation

Explainability

---

# 171. Definition of Done

A feature is complete only if

✓ Functionality works

✓ Code reviewed

✓ Tests pass

✓ Documentation updated

✓ API documented

✓ Responsive UI

✓ Error handling complete

✓ Logging added

✓ Explainability preserved

If any item is missing,

the feature is NOT done.

---

# 172. Long-Term Maintainability

Future contributors should be able to

Understand the architecture quickly.

Replace models independently.

Add new career domains.

Expand the Knowledge Base.

Deploy with minimal changes.

CareerPilot AI should remain modular and extensible throughout its lifecycle.

# ============================================================================
# PART 9
# DEVELOPMENT WORKFLOW & PROJECT Governance
# ============================================================================

# 173. Development Philosophy

CareerPilot AI follows an iterative development approach.

The objective is to deliver a stable, explainable and maintainable
application rather than implementing every possible feature.

Every development cycle must follow

Plan

↓

Design

↓

Implement

↓

Review

↓

Test

↓

Document

↓

Release

Never skip any stage.

---

# 174. Development Lifecycle

The complete lifecycle

Requirements

↓

Architecture

↓

Sprint Planning

↓

Implementation

↓

Code Review

↓

Testing

↓

Bug Fixing

↓

Documentation

↓

Deployment

↓

Release

---

# 175. Sprint Workflow

Every sprint follows the same template.

Sprint Planning

↓

Task Assignment

↓

Implementation

↓

Self Testing

↓

Architecture Review

↓

Merge

↓

Documentation

↓

Sprint Retrospective

---

# 176. Sprint Breakdown

Sprint 0

Project Initialization

Repository

Frontend

Backend

Configuration

-----------------------------------

Sprint 1

Database

Authentication

Profile

Knowledge Base

-----------------------------------

Sprint 2

Machine Learning

EDA

Salary Model

Job Match Model

-----------------------------------

Sprint 3

Recommendation Engine

Career Readiness

Skill Gap

Learning Roadmap

-----------------------------------

Sprint 4

Backend APIs

-----------------------------------

Sprint 5

Frontend Dashboard

-----------------------------------

Sprint 6

Testing

Bug Fixes

Optimization

-----------------------------------

Sprint 7

Deployment

Documentation

Presentation

---

# 177. Collaboration Rules

ChatGPT

Responsibilities

Architecture

AI Design

ML Strategy

Code Review

Optimization

Documentation

Product Decisions

-----------------------------------

Antigravity

Responsibilities

Implementation

Backend

Frontend

Database

Testing

Deployment

Build only what is requested.

Never redesign architecture without approval.

---

# 178. Prompt Engineering Rules

Every implementation prompt must include

Project Context

Current Sprint

Objectives

Constraints

Acceptance Criteria

Deliverables

Coding Standards

Out of Scope

Never send vague prompts.

Every prompt should implement only one sprint.

---

# 179. Review Checklist

Every completed sprint must answer

Does it follow PROJECT_MEMORY.md?

Does it follow architecture?

Does it follow coding standards?

Are APIs documented?

Are tests passing?

Is UI responsive?

Are recommendations explainable?

If any answer is No

Return to implementation.

---

# 180. Documentation Workflow

Every sprint updates

README.md

CHANGELOG.md

ROADMAP.md

PROJECT_MEMORY.md

API documentation

Architecture diagrams

Documentation evolves with the code.

---

# 181. Change Management

Changes are classified as

Minor

Bug Fix

Feature

Architecture

Breaking Change

Architecture changes require approval.

---

# 182. Architecture Decision Records (ADR)

Every major technical decision is documented.

Example

ADR-001

Why FastAPI?

ADR-002

Why Rule-Based Recommendation Engine?

ADR-003

Why SQLite in Development?

ADR-004

Why Explainable AI?

ADR-005

Why Modular Monolith?

Each ADR contains

Context

Decision

Alternatives

Consequences

---

# 183. Risk Register

Risk

Poor dataset quality

Mitigation

Validate and clean datasets.

-----------------------------------

Risk

Low prediction accuracy

Mitigation

Compare multiple models.

-----------------------------------

Risk

Scope creep

Mitigation

Freeze Version 1.

-----------------------------------

Risk

Deployment issues

Mitigation

Deploy after successful local integration.

---

# 184. Versioning Strategy

Version 0.1

Internal Prototype

-----------------------------------

Version 1.0

Course Submission

-----------------------------------

Version 1.5

Portfolio Edition

-----------------------------------

Version 2.0

Startup MVP

Semantic Versioning

MAJOR.MINOR.PATCH

---

# 185. Release Checklist

Before release

✓ Application builds

✓ Backend healthy

✓ Frontend healthy

✓ Models loaded

✓ Knowledge Base valid

✓ APIs tested

✓ Reports generated

✓ Documentation updated

✓ README updated

✓ Demo prepared

---

# 186. Bug Severity

Critical

Application unusable

-----------------------------------

High

Core feature broken

-----------------------------------

Medium

Feature partially affected

-----------------------------------

Low

UI or cosmetic issue

Fix priority follows severity.

---

# 187. Project Metrics

Track

Prediction Accuracy

Recommendation Confidence

API Response Time

Page Load Time

Code Coverage

Documentation Coverage

Bug Count

Sprint Completion

These metrics evaluate project health.

---

# 188. Deployment Workflow

Local Development

↓

Testing

↓

GitHub

↓

Build

↓

Frontend Deployment

↓

Backend Deployment

↓

Database Migration

↓

Smoke Testing

↓

Release

Never deploy untested code.

---

# 189. Final Deliverables

CareerPilot AI includes

Source Code

Documentation

Datasets

ML Models

Knowledge Base

Presentation

Project Report

Architecture Diagrams

API Documentation

Demo Video (optional)

---

# 190. Success Definition

CareerPilot AI is successful when

Users understand their current career position.

Users receive explainable recommendations.

Users obtain a realistic learning roadmap.

Predictions are supported by reasoning.

Architecture remains modular.

Documentation remains complete.

The platform is maintainable and extensible.

Success is measured by usefulness,
not by the number of implemented features.

# 191. Product Roadmap

Version 1.0

Career Profile

Career Readiness

Salary Prediction

Job Match

Skill Gap

Learning Roadmap

Goal Feasibility

Dashboard

Career Report

-----------------------------------

Version 1.5

Dark Mode Enhancements

Improved Analytics

PDF Export

Profile Comparison

Roadmap Tracking

-----------------------------------

Version 2.0

Resume Parser

LinkedIn Import

GitHub Analysis

Interview Coach

ATS Score

AI Mentor

Live Job Market

Skill Demand Forecast

-----------------------------------

Version 3.0

Multi-domain Careers

Cloud Careers

Cybersecurity

DevOps

Frontend

Backend

Product Management

UI/UX

Mobile Development

Global Salary Intelligence

---

# 192. Known Limitations

Version 1 uses curated datasets.

Version 1 focuses on AI/Data Science careers.

Predictions depend on available training data.

Recommendations are guidance, not guarantees.

Internet connectivity is not required.

Live job market integration is out of scope.

---

# 193. Decision Log

Decision 001

Use FastAPI for backend.

Reason

High performance and automatic API documentation.

-----------------------------------

Decision 002

Use React + TypeScript.

Reason

Modern frontend with strong typing.

-----------------------------------

Decision 003

Use Explainable AI.

Reason

Transparency and academic defensibility.

-----------------------------------

Decision 004

Separate ML and Knowledge Engine.

Reason

Better maintainability and explainability.

-----------------------------------

Decision 005

Use JSON Knowledge Base.

Reason

Easy editing and version control.

-----------------------------------

Decision 006

Develop with SQLite first.

Reason

Simple local development.

Production can migrate to PostgreSQL.

---

# 194. Guiding Principles

CareerPilot AI should always be

Transparent

Explainable

Maintainable

Scalable

Professional

Ethical

Evidence-Based

User-Centric

Every future enhancement must preserve these principles.

---

# 195. Final Statement

PROJECT_MEMORY.md is the single source of truth for CareerPilot AI.

Every implementation, review, refactor and enhancement must remain
consistent with this document.

Any change affecting architecture, AI design, workflows or project scope
must first update PROJECT_MEMORY.md before implementation.

End of Document.
