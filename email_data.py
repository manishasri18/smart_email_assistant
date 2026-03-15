"""
Smart Email Assistant - Sample Email Dataset
A rich, realistic dataset of workplace emails across all categories.
"""

SAMPLE_EMAILS = [
    # ═══════════════════════════════════════════
    # 🔴 URGENT EMAILS
    # ═══════════════════════════════════════════
    {
        "id": 1,
        "from": "ceo@techcorp.com",
        "from_name": "David Chen (CEO)",
        "to": "team@techcorp.com",
        "subject": "🚨 CRITICAL: Production Server Down - Immediate Action Required",
        "body": """Team,

Our main production server went down at 3:45 AM. All customer-facing services are offline. We are losing approximately $50,000 per hour in revenue.

I need ALL hands on deck immediately. DevOps team: start the incident response protocol. Engineering leads: join the war room on Zoom link below.

This is our highest priority. Drop everything else until this is resolved.

War Room Zoom: https://zoom.us/j/emergency
Incident Slack: #prod-incident-march13

David Chen
CEO, TechCorp""",
        "date": "2026-03-13 03:50:00",
        "read": False,
        "attachments": [],
    },
    {
        "id": 2,
        "from": "security@techcorp.com",
        "from_name": "Security Operations Center",
        "to": "all-staff@techcorp.com",
        "subject": "⚠️ URGENT: Phishing Attack Detected - Change Passwords Now",
        "body": """SECURITY ALERT

We have detected a sophisticated phishing campaign targeting TechCorp employees. Several employees have already been compromised.

IMMEDIATE ACTIONS REQUIRED:
1. Change your password NOW at https://identity.techcorp.com/reset
2. Enable 2FA if you haven't already
3. Do NOT click any links in emails from "IT Support" sent in the last 24 hours
4. Report any suspicious emails to security@techcorp.com

If you have already clicked a suspicious link, disconnect from the network immediately and call the security hotline at x7777.

This is not a drill.

Security Operations Center
TechCorp""",
        "date": "2026-03-13 07:15:00",
        "read": False,
        "attachments": ["security_advisory.pdf"],
    },
    {
        "id": 3,
        "from": "sarah.johnson@techcorp.com",
        "from_name": "Sarah Johnson (VP Sales)",
        "to": "product-team@techcorp.com",
        "subject": "URGENT: Client Demo in 2 Hours - Critical Bug Found",
        "body": """Hi Product Team,

We have a demo with our biggest potential client, Nexus Industries ($2.5M deal), in exactly 2 hours. I just discovered that the reporting dashboard is showing incorrect data - charts are displaying last month's figures instead of current ones.

This is a deal-breaker. Can someone from engineering please look into this IMMEDIATELY? The demo is at 11:00 AM EST.

I need this fixed or I need a workaround in the next 90 minutes. Please reply ASAP.

Thanks,
Sarah Johnson
VP of Sales""",
        "date": "2026-03-13 08:30:00",
        "read": False,
        "attachments": ["demo_screenshots.png"],
    },
    {
        "id": 4,
        "from": "hr@techcorp.com",
        "from_name": "HR Department",
        "to": "managers@techcorp.com",
        "subject": "URGENT: Compliance Training Deadline - TODAY",
        "body": """Dear Managers,

This is a final reminder that the mandatory annual compliance training must be completed by end of business TODAY (March 13, 2026).

As of this morning, 34% of employees in your departments have NOT completed the training. Failure to complete this training will result in:
- Automatic suspension of system access
- A compliance violation report to the board

Please ensure all your team members complete the training at: https://learning.techcorp.com/compliance2026

This is a regulatory requirement and cannot be extended.

Human Resources
TechCorp""",
        "date": "2026-03-13 08:00:00",
        "read": True,
        "attachments": ["incomplete_list.xlsx"],
    },
    {
        "id": 5,
        "from": "ops@techcorp.com",
        "from_name": "Operations Center",
        "to": "engineering@techcorp.com",
        "subject": "🔴 CRITICAL: Database Failover Triggered - Data Integrity at Risk",
        "body": """AUTOMATED ALERT - CRITICAL

Event: Database primary node failover triggered
Time: 2026-03-13 02:17:34 UTC
Affected Systems: User database, Transaction logs, Analytics pipeline

The primary database node experienced a hardware failure and automatic failover was triggered. However, we detected potential data inconsistencies during the switchover.

Actions needed IMMEDIATELY:
1. Verify data integrity across all tables
2. Check replication lag metrics
3. Validate transaction log consistency
4. Confirm backup status

Current replication lag: 847ms (threshold: 100ms)
Data inconsistencies detected: 23 records

This requires immediate DBA attention.

- Operations Center""",
        "date": "2026-03-13 02:20:00",
        "read": False,
        "attachments": ["failover_log.txt", "metrics_snapshot.json"],
    },

    # ═══════════════════════════════════════════
    # 📅 MEETING REQUEST EMAILS
    # ═══════════════════════════════════════════
    {
        "id": 6,
        "from": "michael.park@techcorp.com",
        "from_name": "Michael Park (Engineering Manager)",
        "to": "engineering-team@techcorp.com",
        "subject": "📅 Sprint Planning Meeting - Monday March 16",
        "body": """Hi Team,

I'd like to schedule our Sprint 24 planning meeting for Monday, March 16 at 10:00 AM EST.

Agenda:
1. Sprint 23 retrospective (15 min)
2. Velocity review and capacity planning (10 min)
3. Backlog grooming and story point estimation (30 min)
4. Sprint 24 goal setting (15 min)
5. Action items and blockers (10 min)

Please come prepared with:
- Your completed/incomplete stories from Sprint 23
- Any blockers or dependencies for upcoming work
- Suggestions for process improvements

Meeting Room: Conference Room B (3rd Floor)
Duration: 1.5 hours
Video: https://meet.google.com/abc-defg-hij

Please confirm your attendance by replying to this email.

Best,
Michael Park
Engineering Manager""",
        "date": "2026-03-12 16:30:00",
        "read": True,
        "attachments": ["sprint23_report.pdf"],
    },
    {
        "id": 7,
        "from": "lisa.wong@techcorp.com",
        "from_name": "Lisa Wong (Product Director)",
        "to": "stakeholders@techcorp.com",
        "subject": "Quarterly Business Review - March 20 | Please RSVP",
        "body": """Dear Stakeholders,

You are invited to our Q1 2026 Quarterly Business Review.

📅 Date: Friday, March 20, 2026
🕐 Time: 2:00 PM - 4:00 PM EST
📍 Location: Executive Boardroom (5th Floor) + Virtual

Agenda:
• Q1 Revenue & Growth Metrics - CFO
• Product Roadmap Update - Product Team
• Customer Success Highlights - CS Team
• Engineering Milestones - CTO
• Q2 Strategic Priorities - CEO

Dinner reception to follow at 6:00 PM at The Capital Grille.

Please RSVP by March 17 to confirm your attendance (in-person or virtual).

Regards,
Lisa Wong
Director of Product Management""",
        "date": "2026-03-12 14:00:00",
        "read": True,
        "attachments": ["qbr_deck_draft.pptx"],
    },
    {
        "id": 8,
        "from": "alex.rivera@techcorp.com",
        "from_name": "Alex Rivera (Design Lead)",
        "to": "product-design@techcorp.com",
        "subject": "Design Review Session - New Dashboard UI",
        "body": """Hey design team!

I've completed the initial mockups for the new analytics dashboard redesign. I'd love to get everyone's feedback before we present to stakeholders.

Can we schedule a design review session this Thursday (March 15) at 3:00 PM?

What I'll be presenting:
- New information architecture
- Updated color system and component library
- Interactive prototype (Figma)
- Accessibility improvements
- Mobile responsive layouts

I'll share the Figma link before the meeting so you can explore the designs beforehand.

Let me know if this time works or suggest alternatives!

Cheers,
Alex""",
        "date": "2026-03-12 11:45:00",
        "read": False,
        "attachments": ["dashboard_preview.png"],
    },
    {
        "id": 9,
        "from": "jennifer.kim@techcorp.com",
        "from_name": "Jennifer Kim (HR Director)",
        "to": "leadership@techcorp.com",
        "subject": "1:1 Check-in Scheduling for Annual Performance Reviews",
        "body": """Hello Leaders,

It's that time of year again! Annual performance reviews are coming up and I need to schedule 1:1 check-in meetings with each department head.

These meetings will cover:
- Review of team performance metrics
- Discussion of promotion candidates
- Compensation adjustment recommendations
- Development plans for high-potential employees
- Headcount planning for Q2-Q4

Each session will be approximately 45 minutes. I have availability on:
- March 17 (Monday): 9 AM - 12 PM
- March 18 (Tuesday): 1 PM - 5 PM
- March 19 (Wednesday): 10 AM - 3 PM

Please reply with your preferred slot and I'll send calendar invites.

Thank you,
Jennifer Kim
HR Director""",
        "date": "2026-03-12 09:00:00",
        "read": True,
        "attachments": [],
    },
    {
        "id": 10,
        "from": "tom.bradley@partner.com",
        "from_name": "Tom Bradley (Nexus Industries)",
        "to": "partnerships@techcorp.com",
        "subject": "Partnership Discussion - Lunch Meeting Next Week?",
        "body": """Hi Team,

Following up on our conversation at the Tech Summit last week. I'm very interested in exploring a strategic partnership between Nexus Industries and TechCorp.

Would anyone be available for a lunch meeting next week to discuss potential synergies? I'll be in your area Tuesday through Thursday.

Topics I'd like to cover:
- API integration opportunities
- Co-marketing initiatives
- Joint customer case studies
- Revenue sharing model

Happy to host at any restaurant of your choice. Just let me know what works!

Best regards,
Tom Bradley
VP Business Development
Nexus Industries""",
        "date": "2026-03-11 17:30:00",
        "read": True,
        "attachments": ["nexus_overview.pdf"],
    },

    # ═══════════════════════════════════════════
    # ✅ TASK ASSIGNMENT EMAILS
    # ═══════════════════════════════════════════
    {
        "id": 11,
        "from": "michael.park@techcorp.com",
        "from_name": "Michael Park (Engineering Manager)",
        "to": "dev-team@techcorp.com",
        "subject": "Task: Implement OAuth 2.0 Integration - Due March 20",
        "body": """Hi Team,

I'm assigning the OAuth 2.0 integration task for our new SSO feature. Here are the details:

📋 Task: Implement OAuth 2.0 / OpenID Connect integration
👤 Assignee: Backend Team
📅 Deadline: March 20, 2026
🔴 Priority: High

Requirements:
1. Implement authorization code flow with PKCE
2. Support Google, Microsoft, and GitHub identity providers
3. Handle token refresh and session management
4. Add rate limiting for auth endpoints
5. Write comprehensive unit and integration tests
6. Update API documentation

Technical Specs:
- Use the `authlib` Python library
- JWT tokens with RS256 signing
- Token expiry: 1 hour (access), 30 days (refresh)
- Store sessions in Redis

Acceptance Criteria:
- All 3 providers working in staging
- 95%+ test coverage on auth module
- Security review passed
- Documentation updated

Please update the Jira ticket (AUTH-1234) with your progress daily.

Thanks,
Michael""",
        "date": "2026-03-12 10:00:00",
        "read": False,
        "attachments": ["oauth_specs.pdf", "architecture_diagram.png"],
    },
    {
        "id": 12,
        "from": "lisa.wong@techcorp.com",
        "from_name": "Lisa Wong (Product Director)",
        "to": "content-team@techcorp.com",
        "subject": "Action Required: Prepare Q1 Customer Case Studies",
        "body": """Hi Content Team,

We need to prepare 3 customer case studies for the upcoming QBR and marketing campaign. Here's what I need:

📋 Deliverable: 3 Customer Case Studies
📅 Due Date: March 18, 2026
📊 Format: PDF + Web version

Case Study 1 - FinanceFlow Inc.
- Focus: 40% reduction in processing time
- Contact: James Miller (james@financeflow.com)
- Interview scheduled: March 14

Case Study 2 - HealthTech Solutions
- Focus: HIPAA compliance automation
- Contact: Dr. Sarah Chen (schen@healthtech.com)
- Interview scheduled: March 15

Case Study 3 - RetailMax
- Focus: Inventory optimization using our ML features
- Contact: Priya Patel (priya@retailmax.com)
- Interview scheduled: March 14

Each case study should include:
✅ Company overview
✅ Challenge faced
✅ Solution implemented
✅ Quantifiable results
✅ Customer testimonial quote

Please share drafts by March 17 for review.

Best,
Lisa""",
        "date": "2026-03-12 13:15:00",
        "read": True,
        "attachments": ["case_study_template.docx"],
    },
    {
        "id": 13,
        "from": "devops@techcorp.com",
        "from_name": "DevOps Team Lead",
        "to": "platform-team@techcorp.com",
        "subject": "Task: Kubernetes Cluster Migration - Phase 2 Assignments",
        "body": """Team,

Phase 2 of our Kubernetes migration is starting. Here are the task assignments:

🔹 Maria (Infrastructure):
- Set up new EKS cluster in us-west-2
- Configure node auto-scaling (min: 3, max: 20)
- Set up Istio service mesh
- Deadline: March 17

🔹 James (CI/CD):
- Update all Helm charts for new cluster
- Modify GitHub Actions pipelines
- Set up ArgoCD for GitOps deployment
- Deadline: March 18

🔹 Chen (Monitoring):
- Deploy Prometheus + Grafana stack
- Configure alerting rules
- Set up distributed tracing with Jaeger
- Deadline: March 19

🔹 All:
- Document runbooks for the new setup
- Participate in migration dry-run on March 20

Dependencies: Maria's infra work must be completed before James and Chen can begin their tasks.

Daily standup for migration: 9:30 AM EST

Please confirm receipt and flag any blockers.

- DevOps Lead""",
        "date": "2026-03-12 08:30:00",
        "read": False,
        "attachments": ["migration_plan_v2.pdf"],
    },
    {
        "id": 14,
        "from": "marketing@techcorp.com",
        "from_name": "Rachel Green (Marketing Director)",
        "to": "design-team@techcorp.com",
        "subject": "Design Assets Needed for Product Launch - March 25",
        "body": """Hi Design Team,

Our new product launch is scheduled for March 25 and we need the following design assets:

📋 Required Assets:
1. Landing page hero banner (1920x1080 + mobile)
2. Social media kit (LinkedIn, Twitter, Instagram - 10 posts each)
3. Email campaign templates (3 variants)
4. Product demo video thumbnail
5. Press kit media assets
6. Updated product screenshots (6 screens)

Brand Guidelines: Use the new brand refresh colors (see attached)
📅 First draft due: March 19
📅 Final assets due: March 22

Please prioritize the landing page banner and email templates as the web team needs those first.

Let me know if you need any additional context or have questions!

Rachel Green
Marketing Director""",
        "date": "2026-03-11 15:00:00",
        "read": True,
        "attachments": ["brand_guidelines_v3.pdf", "asset_specs.xlsx"],
    },
    {
        "id": 15,
        "from": "qa@techcorp.com",
        "from_name": "QA Team Lead",
        "to": "engineering@techcorp.com",
        "subject": "Bug Fix Assignment: 12 Critical Bugs Before Release",
        "body": """Engineering Team,

We've identified 12 critical bugs that must be fixed before the v3.2 release on March 21. I've assigned them based on module ownership:

🔴 Critical (Fix by March 15):
- BUG-4521: Payment processing fails for international cards (Payments Team)
- BUG-4523: User session expires prematurely on mobile (Auth Team)
- BUG-4525: Data export generates corrupted CSV files (Data Team)

🟡 High (Fix by March 18):
- BUG-4530: Search results pagination broken after page 5 (Search Team)
- BUG-4531: Dashboard widgets don't refresh in real-time (Frontend Team)
- BUG-4533: API rate limiter not respecting per-user limits (API Team)
- BUG-4534: Email notifications sent in wrong timezone (Notifications Team)

🟢 Medium (Fix by March 20):
- BUG-4540: Tooltip text truncated on small screens (UI Team)
- BUG-4541: Chart legend overlaps data points (Visualization Team)
- BUG-4542: Profile image upload fails for HEIC format (Upload Team)
- BUG-4543: Keyboard navigation broken in modal dialogs (A11y Team)
- BUG-4544: Dark mode color contrast insufficient (Design Team)

Please update the bug tracker as you work on these. QA will verify fixes within 24 hours of completion.

Thanks,
QA Lead""",
        "date": "2026-03-13 07:00:00",
        "read": False,
        "attachments": ["bug_report_detail.xlsx"],
    },

    # ═══════════════════════════════════════════
    # 💬 GENERAL / INFORMATIONAL EMAILS
    # ═══════════════════════════════════════════
    {
        "id": 16,
        "from": "hr@techcorp.com",
        "from_name": "HR Department",
        "to": "all-staff@techcorp.com",
        "subject": "🎉 Welcome Our New Team Members - March 2026",
        "body": """Dear TechCorp Family,

We're excited to welcome five new team members who joined us this month!

👋 Aisha Patel - Senior Data Scientist (AI Team)
   Previously at Google DeepMind, specializing in NLP and LLMs

👋 Marcus Johnson - DevOps Engineer (Platform Team)
   Coming from AWS with 8 years of cloud infrastructure experience

👋 Sophie Laurent - UX Researcher (Design Team)
   Formerly at Spotify, expert in user behavior analytics

👋 Raj Krishnamurthy - Security Analyst (InfoSec Team)
   Ex-NSA cybersecurity specialist with CISSP and CEH certifications

👋 Emma Chen - Customer Success Manager (CS Team)
   Previously at Salesforce, managing enterprise client portfolios

Please join us in welcoming them! A welcome lunch is scheduled for Friday, March 14 at 12:30 PM in the main cafeteria.

Best regards,
Human Resources""",
        "date": "2026-03-12 09:30:00",
        "read": True,
        "attachments": [],
    },
    {
        "id": 17,
        "from": "facilities@techcorp.com",
        "from_name": "Facilities Management",
        "to": "all-staff@techcorp.com",
        "subject": "Office Renovation Update - 4th Floor Closure",
        "body": """Hello Everyone,

Quick update on the office renovation project:

📅 Timeline: March 16-28, 2026
📍 Affected Area: Entire 4th floor

During this period:
- The 4th floor will be completely closed
- Teams currently on the 4th floor have been relocated to the 2nd floor (west wing)
- The main conference room (4th floor) is unavailable — use the 3rd floor rooms instead
- Elevator access to the 4th floor will be restricted

What's being renovated:
✨ New open-plan collaborative workspace
✨ Upgraded HVAC and lighting systems
✨ Two new phone booth pods for private calls
✨ Refreshed break area with new coffee machines

We apologize for any inconvenience. The end result will be worth it!

If you have items on the 4th floor, please retrieve them before end of day Friday, March 14.

Questions? Email facilities@techcorp.com or call x5555.

Facilities Management""",
        "date": "2026-03-11 14:00:00",
        "read": True,
        "attachments": ["renovation_floorplan.pdf"],
    },
    {
        "id": 18,
        "from": "newsletter@techcorp.com",
        "from_name": "TechCorp Newsletter",
        "to": "all-staff@techcorp.com",
        "subject": "📰 TechCorp Weekly Digest - March 9-13",
        "body": """TechCorp Weekly Digest
━━━━━━━━━━━━━━━━━━━━

📈 COMPANY HIGHLIGHTS
• Revenue grew 23% YoY in February
• We crossed 10,000 active enterprise customers!
• TechCorp named "Best Place to Work" by Forbes

🏆 EMPLOYEE SPOTLIGHT
Congratulations to the Platform Team for achieving 99.99% uptime in February! Special shoutout to Chen Wei for the innovative auto-scaling solution.

📚 LEARNING & DEVELOPMENT
• New course available: "Advanced Machine Learning with PyTorch"
• Tech Talk this Friday: "Building Resilient Microservices" by James Rodriguez
• Reminder: $2,000 annual learning budget — use it or lose it!

🎾 SOCIAL & EVENTS
• Company basketball tournament starts March 20
• Board game night this Thursday at 6 PM
• Spring volunteering event at City Food Bank — sign up now!

💡 INNOVATION CORNER
The AI team published a paper on "Efficient Fine-tuning of Large Language Models" that was accepted at ICML 2026. Congratulations!

Have something for next week's digest? Email newsletter@techcorp.com

— The Communications Team""",
        "date": "2026-03-13 06:00:00",
        "read": False,
        "attachments": [],
    },
    {
        "id": 19,
        "from": "benefits@techcorp.com",
        "from_name": "Benefits Administration",
        "to": "all-staff@techcorp.com",
        "subject": "Open Enrollment Period - Health Insurance Updates for 2026-27",
        "body": """Dear Employees,

The annual open enrollment period for health insurance is now active.

📅 Enrollment Period: March 15 - April 15, 2026
🔗 Portal: https://benefits.techcorp.com

What's New for 2026-27:
• Added mental health coverage (unlimited therapy sessions)
• New dental plan option with orthodontics coverage
• Increased HSA employer contribution to $1,500/year
• Added fertility treatment coverage
• Telemedicine copay reduced to $0

Key Dates:
- March 15: Portal opens
- March 20: Webinar — "Understanding Your Benefits" (12 PM EST)
- April 1: Last day for questions/changes
- April 15: Enrollment closes
- May 1: New coverage begins

If you don't make any changes, your current plan will auto-renew.

For questions, contact benefits@techcorp.com or visit HR during office hours (9 AM - 4 PM).

Benefits Administration""",
        "date": "2026-03-11 10:00:00",
        "read": True,
        "attachments": ["benefits_comparison_2026.pdf", "enrollment_guide.pdf"],
    },
    {
        "id": 20,
        "from": "cto@techcorp.com",
        "from_name": "Robert Kim (CTO)",
        "to": "engineering@techcorp.com",
        "subject": "Engineering All-Hands Recap + Recording",
        "body": """Hi Engineering,

Thank you to everyone who attended yesterday's All-Hands. For those who missed it, here's a recap and the recording link.

📹 Recording: https://internal.techcorp.com/recordings/allhands-march

Key Announcements:
1. We're migrating to Python 3.12 across all services by Q2
2. New CI/CD pipeline will reduce deploy times by 60%
3. Hiring plan: 15 new engineers in Q2 (3 senior, 7 mid, 5 junior)
4. Tech debt sprint scheduled for April 7-18
5. Hackathon 2026 dates: May 4-6 (theme: "AI for Good")

Architecture Decisions:
- Moving from monolithic to event-driven architecture
- Adopting Protocol Buffers for internal service communication
- Standardizing on PostgreSQL 16 for all new services

Q&A Highlights:
- Remote work policy remains hybrid (3 days in office)
- New on-call rotation starts April 1 (max 1 week per quarter)
- Engineering blog launching next month — volunteers welcome!

Please review the updated tech radar (attached) and discuss with your teams.

Best,
Robert Kim
CTO""",
        "date": "2026-03-12 18:00:00",
        "read": True,
        "attachments": ["tech_radar_q1_2026.pdf", "allhands_slides.pptx"],
    },

    # ═══════════════════════════════════════════
    # ADDITIONAL VARIETY
    # ═══════════════════════════════════════════
    {
        "id": 21,
        "from": "legal@techcorp.com",
        "from_name": "Legal Department",
        "to": "engineering-leads@techcorp.com",
        "subject": "URGENT: GDPR Data Deletion Request - 48hr Deadline",
        "body": """LEGAL NOTICE — TIME SENSITIVE

We have received a GDPR Article 17 (Right to Erasure) request from a EU customer that must be completed within 48 hours.

Customer: Hans Mueller (Account #EU-78234)
Request: Complete deletion of all personal data
Deadline: March 15, 2026 at 11:59 PM CET

Required actions:
1. Delete all user data from production databases
2. Remove data from analytics systems
3. Clear data from backup systems (or flag for deletion)
4. Remove from email marketing lists
5. Delete from any ML training datasets
6. Provide confirmation log of all deletions

Please coordinate with your teams and confirm completion to legal@techcorp.com.

Failure to comply within the deadline exposes us to fines up to €20M or 4% of annual revenue.

Legal Department
TechCorp""",
        "date": "2026-03-13 08:15:00",
        "read": False,
        "attachments": ["gdpr_request_details.pdf"],
    },
    {
        "id": 22,
        "from": "vendor@cloudservices.com",
        "from_name": "CloudServices Inc.",
        "to": "procurement@techcorp.com",
        "subject": "Contract Renewal - Enterprise Cloud Plan",
        "body": """Dear TechCorp Procurement Team,

Your Enterprise Cloud Plan contract is up for renewal on April 1, 2026. We'd like to schedule a meeting to discuss renewal terms and any changes to your infrastructure needs.

Current Plan Summary:
- Plan: Enterprise Plus
- Monthly cost: $45,000
- Resources: 500 vCPUs, 2TB RAM, 50TB storage
- Current utilization: ~78%

We're offering the following incentives for early renewal:
✅ 15% discount on a 3-year commitment
✅ Free upgrade to next-tier storage (100TB)
✅ Dedicated solutions architect for 6 months
✅ Priority support SLA (15-min response time)

Could we schedule a call next week to discuss?

Best regards,
CloudServices Inc.""",
        "date": "2026-03-12 15:45:00",
        "read": True,
        "attachments": ["renewal_proposal.pdf"],
    },
    {
        "id": 23,
        "from": "intern.coordinator@techcorp.com",
        "from_name": "Intern Program Coordinator",
        "to": "mentors@techcorp.com",
        "subject": "Summer 2026 Intern Mentor Assignments",
        "body": """Hello Mentors,

Thank you for volunteering to mentor our summer interns! Here are the assignments:

🎓 Intern Assignments:
1. Jake Thompson (MIT → Backend Team) — Mentor: You
   Project: Build real-time notification microservice
   
2. Priya Sharma (Stanford → ML Team) — Mentor: Dr. Liu
   Project: Improve recommendation engine accuracy

3. Carlos Ruiz (Georgia Tech → Frontend Team) — Mentor: Alex Rivera
   Project: Component library migration to React 19

4. Nina Okafor (CMU → Data Team) — Mentor: Maria Santos
   Project: Data pipeline optimization

Program Dates: June 1 - August 22, 2026

Mentor Responsibilities:
- Weekly 1:1 meetings (30 min)
- Mid-program and final evaluations
- Help define project milestones
- Attend mentor kickoff on May 28

Let me know if you have any questions!

Intern Program Coordinator""",
        "date": "2026-03-11 11:00:00",
        "read": True,
        "attachments": ["mentor_guide_2026.pdf"],
    },
    {
        "id": 24,
        "from": "cfo@techcorp.com",
        "from_name": "Amanda Foster (CFO)",
        "to": "department-heads@techcorp.com",
        "subject": "Q2 Budget Submissions Due March 21",
        "body": """Department Heads,

It's time to submit your Q2 2026 budget proposals. Please use the attached template and submit by March 21.

Key guidelines:
- Overall budget increase cap: 8% over Q1
- Headcount requests must include justification
- Travel budgets should assume 50% reduction from pre-COVID levels
- Software/tool requests require vendor comparison (min 3 quotes)
- Training budgets: $2,000 per employee

I need:
1. Completed budget template (Excel)
2. One-page justification memo
3. Headcount plan with role descriptions
4. List of top 3 budget priorities

Submit to finance@techcorp.com by EOD March 21.

Individual review meetings will be scheduled for March 24-25.

Amanda Foster
CFO""",
        "date": "2026-03-11 16:00:00",
        "read": True,
        "attachments": ["q2_budget_template.xlsx"],
    },
    {
        "id": 25,
        "from": "tech.talks@techcorp.com",
        "from_name": "Tech Talks Committee",
        "to": "engineering@techcorp.com",
        "subject": "🎤 This Week's Tech Talk: Building AI Agents with LangChain",
        "body": """Hey Engineers!

This week's Tech Talk is going to be awesome!

🎤 Topic: Building Production-Ready AI Agents with LangChain
👤 Speaker: Dr. Aisha Patel (our new Senior Data Scientist!)
📅 Date: Friday, March 14, 2026
🕐 Time: 4:00 PM - 5:00 PM EST
📍 Location: Main Auditorium + Livestream

What you'll learn:
- Architecture patterns for AI agent systems
- Tool use and function calling best practices
- Memory management strategies for long conversations
- Evaluation and testing frameworks for AI agents
- Real-world case studies from her time at Google DeepMind

🍕 Pizza and drinks will be provided!

No RSVP needed — just show up! Recording will be available afterward.

See you there! 🚀

Tech Talks Committee""",
        "date": "2026-03-12 12:00:00",
        "read": False,
        "attachments": [],
    },
    {
        "id": 26,
        "from": "it-support@techcorp.com",
        "from_name": "IT Support",
        "to": "all-staff@techcorp.com",
        "subject": "Scheduled Maintenance Window - Saturday March 15",
        "body": """Hello Everyone,

Planned maintenance this weekend:

📅 Date: Saturday, March 15, 2026
🕐 Time: 2:00 AM - 6:00 AM EST
⏱ Expected Duration: 4 hours

Affected Services:
- Internal email (4-hour outage)
- VPN access (intermittent)
- Code repository (read-only mode)
- CI/CD pipelines (paused)

NOT affected:
- Customer-facing services
- Slack
- Video conferencing

What we're doing:
- Network switch firmware upgrades
- SSL certificate rotation
- Database index optimization
- Security patch deployment

No action required from your side. Services will be fully restored by 6:00 AM.

If you experience issues after the maintenance window, please open a ticket at https://help.techcorp.com.

IT Support Team""",
        "date": "2026-03-12 17:00:00",
        "read": True,
        "attachments": [],
    },
    {
        "id": 27,
        "from": "emily.zhang@techcorp.com",
        "from_name": "Emily Zhang (Team Lead)",
        "to": "frontend-team@techcorp.com",
        "subject": "Task: Migrate Component Library to React 19 - Sprint Assignment",
        "body": """Hi Frontend Team,

As discussed in our planning meeting, we need to migrate our component library to React 19. Here's the breakdown:

Phase 1 (This Sprint - March 13-20):
□ Audit all components for React 19 compatibility
□ Update build tooling and bundler config
□ Migrate core components (Button, Input, Select, Modal)
□ Update unit tests for migrated components

Phase 2 (Next Sprint - March 20-27):
□ Migrate complex components (DataTable, Charts, Forms)
□ Update Storybook documentation
□ Performance benchmarking
□ Cross-browser testing

Assignments:
- Tyler: Core component migration + build tooling
- Maya: Complex components (DataTable, Charts)
- Liam: Testing framework updates + Storybook
- All: Code review and cross-testing

⚠️ Important: Do NOT update any components used by the billing page until the payment team gives the green light.

Daily progress updates in #frontend-migration channel please.

Emily""",
        "date": "2026-03-13 08:00:00",
        "read": False,
        "attachments": ["react19_migration_guide.md"],
    },
    {
        "id": 28,
        "from": "customer-success@techcorp.com",
        "from_name": "Customer Success Team",
        "to": "engineering@techcorp.com",
        "subject": "FYI: Customer Feedback Summary - February 2026",
        "body": """Hi Engineering,

Here's the monthly customer feedback summary for February. Sharing for your awareness and to help prioritize our roadmap.

📊 Overall NPS: 72 (up from 68 in January)

Top Positive Feedback:
⭐ "The new search feature is incredibly fast" (mentioned 45 times)
⭐ "Dashboard redesign is beautiful and intuitive" (mentioned 38 times)
⭐ "Support team response time improved dramatically" (mentioned 31 times)

Top Feature Requests:
1. Dark mode for all pages (89 requests)
2. Bulk export to Excel/CSV (67 requests)
3. Custom dashboard widgets (54 requests)
4. Mobile app notifications (48 requests)
5. API webhook support (41 requests)

Top Complaints:
😟 Slow loading on Reports page (23 complaints)
😟 Search doesn't support Boolean operators (18 complaints)
😟 PDF export formatting issues (15 complaints)

Full report attached. Let me know if you'd like to discuss any items.

Customer Success Team""",
        "date": "2026-03-10 09:00:00",
        "read": True,
        "attachments": ["feb_feedback_report.pdf"],
    },
    {
        "id": 29,
        "from": "james.rodriguez@techcorp.com",
        "from_name": "James Rodriguez (Staff Engineer)",
        "to": "architecture@techcorp.com",
        "subject": "RFC: Event-Driven Architecture Migration - Review Requested",
        "body": """Hi Architecture Team,

I've drafted an RFC for our migration from the current monolithic architecture to an event-driven system. I'd appreciate your review and feedback.

RFC Summary:
- Replace synchronous REST calls between services with async event bus
- Adopt Apache Kafka as the event streaming platform
- Implement event sourcing for critical business workflows
- Use CQRS pattern for read-heavy services

Key Benefits:
- 10x improvement in system throughput
- Better fault isolation between services
- Easier horizontal scaling
- Audit trail through event logs

Risks & Mitigations:
- Complexity increase → Comprehensive documentation + training
- Eventual consistency → Clear SLA definitions per service
- Debugging difficulty → Distributed tracing with correlation IDs

Timeline: 6-month phased migration (April - September 2026)

Full RFC is in our docs repo: /rfcs/2026/event-driven-migration.md

Please review by March 19 and add comments inline. I'll schedule a review meeting for March 20.

Thanks,
James""",
        "date": "2026-03-12 14:30:00",
        "read": False,
        "attachments": ["rfc_event_driven.pdf", "architecture_comparison.png"],
    },
    {
        "id": 30,
        "from": "wellness@techcorp.com",
        "from_name": "Wellness Committee",
        "to": "all-staff@techcorp.com",
        "subject": "🧘 March Wellness Challenge + Free Gym Membership Raffle",
        "body": """Hello TechCorp!

Spring is here and so is our March Wellness Challenge! 🌸

🏃 March Steps Challenge:
- Goal: 10,000 steps daily for 30 days
- Track via Apple Health, Google Fit, or Fitbit
- Log your steps at: https://wellness.techcorp.com/steps
- Grand prize: $500 wellness credit

🧘 Free Activities This Month:
- Monday: Yoga (12 PM, Wellness Room)
- Wednesday: Meditation (8 AM, Garden Patio)
- Friday: Group Run Club (5:30 PM, Main Lobby)

🎰 Gym Membership Raffle:
Complete the wellness survey below for a chance to win a free 1-year gym membership (value: $1,200)
Survey: https://forms.techcorp.com/wellness2026

Remember: A healthy team is a productive team! 💪

Wellness Committee""",
        "date": "2026-03-10 08:00:00",
        "read": True,
        "attachments": [],
    },
]
