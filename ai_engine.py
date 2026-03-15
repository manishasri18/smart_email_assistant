"""
Smart Email Assistant - AI Engine
Core AI logic for email classification, summarization, priority scoring, and auto-reply generation.
Uses rule-based NLP with keyword analysis and pattern matching for instant, reliable results.
"""

import re
from datetime import datetime


# ═══════════════════════════════════════════════════════════════
# CLASSIFICATION ENGINE
# ═══════════════════════════════════════════════════════════════

CATEGORY_KEYWORDS = {
    "🔴 Urgent": {
        "keywords": [
            "urgent", "critical", "emergency", "immediately", "asap", "right now",
            "right away", "time sensitive", "deadline today", "drop everything",
            "highest priority", "production down", "server down", "outage",
            "security alert", "phishing", "breach", "data loss", "compliance",
            "legal notice", "gdpr", "deal-breaker", "war room", "incident",
            "failover", "data integrity", "not a drill", "final reminder"
        ],
        "subject_patterns": [
            r"(?i)urgent", r"(?i)critical", r"(?i)emergency", r"🚨", r"⚠️", r"🔴",
            r"(?i)immediate", r"(?i)action required"
        ],
        "weight": 1.0
    },
    "📅 Meeting Request": {
        "keywords": [
            "meeting", "schedule", "calendar", "invite", "rsvp", "attend",
            "conference room", "zoom", "teams", "google meet", "agenda",
            "1:1", "one-on-one", "standup", "sync", "catch-up", "discuss",
            "lunch meeting", "webinar", "presentation", "demo", "review session",
            "check-in", "kickoff", "all-hands", "town hall", "workshop"
        ],
        "subject_patterns": [
            r"(?i)meeting", r"(?i)schedule", r"(?i)rsvp", r"📅",
            r"(?i)invite", r"(?i)1:1", r"(?i)check-in"
        ],
        "weight": 0.9
    },
    "✅ Task Assignment": {
        "keywords": [
            "task", "assign", "deadline", "deliverable", "action item",
            "due date", "responsible", "complete by", "submit", "implement",
            "fix", "build", "create", "prepare", "update", "migrate",
            "phase", "sprint", "milestone", "jira", "ticket", "bug fix",
            "acceptance criteria", "requirements", "specification"
        ],
        "subject_patterns": [
            r"(?i)task:", r"(?i)action required", r"(?i)assignment",
            r"(?i)due\s", r"(?i)deliverable", r"✅", r"(?i)bug fix"
        ],
        "weight": 0.85
    },
    "💬 General Info": {
        "keywords": [
            "fyi", "announcement", "newsletter", "digest", "update",
            "information", "highlights", "recap", "summary", "share",
            "welcome", "congratulations", "reminder", "notice",
            "enrollment", "wellness", "social", "event", "raffle"
        ],
        "subject_patterns": [
            r"(?i)fyi", r"(?i)newsletter", r"(?i)digest", r"📰",
            r"(?i)welcome", r"(?i)recap", r"(?i)update"
        ],
        "weight": 0.7
    }
}


def classify_email(subject: str, body: str) -> dict:
    """Classify an email into categories with confidence scores."""
    text = f"{subject} {body}".lower()
    scores = {}

    for category, config in CATEGORY_KEYWORDS.items():
        score = 0.0

        # Keyword matching
        keyword_hits = sum(1 for kw in config["keywords"] if kw in text)
        score += keyword_hits * 0.15

        # Subject pattern matching (weighted higher)
        subject_hits = sum(1 for pat in config["subject_patterns"] if re.search(pat, subject))
        score += subject_hits * 0.3

        # Apply category weight
        score *= config["weight"]

        scores[category] = min(score, 1.0)

    # Normalize scores
    total = sum(scores.values())
    if total > 0:
        scores = {k: round(v / total, 3) for k, v in scores.items()}

    # Get top category
    top_category = max(scores, key=scores.get)
    confidence = scores[top_category]

    return {
        "category": top_category,
        "confidence": confidence,
        "all_scores": scores
    }


# ═══════════════════════════════════════════════════════════════
# PRIORITY SCORING ENGINE
# ═══════════════════════════════════════════════════════════════

def calculate_priority(subject: str, body: str, category: str, date_str: str) -> dict:
    """Calculate a priority score (1-10) based on multiple signals."""
    text = f"{subject} {body}".lower()
    score = 5.0  # Base score

    # Category-based priority
    category_weights = {
        "🔴 Urgent": 3.0,
        "✅ Task Assignment": 1.5,
        "📅 Meeting Request": 1.0,
        "💬 General Info": -1.0
    }
    score += category_weights.get(category, 0)

    # Urgency language signals
    high_urgency_words = ["immediately", "asap", "critical", "emergency", "now",
                          "drop everything", "war room", "not a drill", "deadline today"]
    urgency_hits = sum(1 for w in high_urgency_words if w in text)
    score += urgency_hits * 0.5

    # Financial/legal signals
    if any(w in text for w in ["revenue", "fine", "legal", "compliance", "gdpr", "lawsuit", "$"]):
        score += 1.5

    # Deadline proximity
    if any(w in text for w in ["today", "2 hours", "1 hour", "48 hours", "tonight", "eod"]):
        score += 1.5
    elif any(w in text for w in ["this week", "tomorrow", "next day"]):
        score += 0.5

    # Actionability signals
    if any(w in text for w in ["action required", "please", "need you to", "must", "required"]):
        score += 0.5

    # Clamp to 1-10 range
    final_score = max(1, min(10, round(score)))

    # Priority label
    if final_score >= 8:
        label = "🔴 Critical"
    elif final_score >= 6:
        label = "🟡 High"
    elif final_score >= 4:
        label = "🟢 Medium"
    else:
        label = "⚪ Low"

    return {
        "score": final_score,
        "label": label,
        "raw_score": round(score, 2)
    }


# ═══════════════════════════════════════════════════════════════
# SUMMARIZATION ENGINE
# ═══════════════════════════════════════════════════════════════

def summarize_email(subject: str, body: str, max_sentences: int = 3) -> str:
    """Generate a concise summary of the email content."""
    # Clean the body text
    lines = body.strip().split('\n')
    content_lines = []
    for line in lines:
        line = line.strip()
        # Skip empty lines, signatures, links, and decorative lines
        if not line:
            continue
        if line.startswith(('—', '━', '═', '-' * 5, 'http', 'https', 'www')):
            continue
        if re.match(r'^(best|regards|thanks|cheers|sincerely),?$', line, re.IGNORECASE):
            continue
        if re.match(r'^[\W\s]*$', line):
            continue
        content_lines.append(line)

    if not content_lines:
        return subject

    # Extract key sentences
    text = ' '.join(content_lines)

    # Split into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 15]

    if not sentences:
        return text[:200] + "..." if len(text) > 200 else text

    # Score sentences by importance
    importance_words = [
        "important", "critical", "urgent", "deadline", "required",
        "action", "need", "must", "please", "announce", "new",
        "issue", "problem", "solution", "schedule", "meeting",
        "task", "assign", "complete", "deliver", "update"
    ]

    scored_sentences = []
    for i, sent in enumerate(sentences):
        score = 0
        sent_lower = sent.lower()
        # Position bonus (first sentences are usually most important)
        score += max(0, 3 - i) * 0.5
        # Keyword bonus
        score += sum(0.3 for w in importance_words if w in sent_lower)
        # Length penalty for very long sentences
        if len(sent) > 200:
            score -= 0.5
        scored_sentences.append((score, sent))

    # Sort by score and take top sentences
    scored_sentences.sort(key=lambda x: x[0], reverse=True)
    top_sentences = [s for _, s in scored_sentences[:max_sentences]]

    summary = ' '.join(top_sentences)
    if len(summary) > 300:
        summary = summary[:297] + "..."

    return summary


# ═══════════════════════════════════════════════════════════════
# AUTO-REPLY GENERATOR
# ═══════════════════════════════════════════════════════════════

REPLY_TEMPLATES = {
    "🔴 Urgent": [
        {
            "tone": "Immediate Action",
            "template": """Hi {sender_name},

Thank you for flagging this. I acknowledge the urgency and am treating this as our top priority.

I have noted the key points:
{key_points}

I'm on it right now and will provide an update within the next 30 minutes.

Best regards"""
        },
        {
            "tone": "Escalation Acknowledgment",
            "template": """Hi {sender_name},

Received and understood. I'm immediately escalating this within my team and will coordinate the response.

Key actions I'm taking:
{key_points}

I'll keep you posted on progress. Please call me directly if the situation escalates further.

Regards"""
        },
        {
            "tone": "Status Update Request",
            "template": """Hi {sender_name},

I've received this alert and I'm currently assessing the impact on our end.

Could you please provide:
1. The current status of the issue
2. Any additional context or logs
3. The expected resolution timeline

I'll align our team's response accordingly.

Thank you"""
        }
    ],
    "📅 Meeting Request": [
        {
            "tone": "Accept",
            "template": """Hi {sender_name},

Thank you for the invitation. I'd be happy to attend the meeting.

I've noted the details:
{key_points}

I'll come prepared and will review any pre-read materials beforehand.

Looking forward to it!

Best regards"""
        },
        {
            "tone": "Propose Reschedule",
            "template": """Hi {sender_name},

Thank you for organizing this. Unfortunately, I have a conflict at the proposed time.

Could we consider one of these alternative slots?
• [Alternative Time 1]
• [Alternative Time 2]

I'm keen to participate and will adjust my schedule to make it work if needed.

Best regards"""
        },
        {
            "tone": "Decline Politely",
            "template": """Hi {sender_name},

Thank you for including me. Unfortunately, I won't be able to attend due to a prior commitment.

However, I'd appreciate:
- Being included on any meeting notes or recording
- A brief summary of key decisions and action items

If there's anything you'd like my input on beforehand, please feel free to send it over.

Best regards"""
        }
    ],
    "✅ Task Assignment": [
        {
            "tone": "Accept & Confirm",
            "template": """Hi {sender_name},

Thank you for the assignment. I've reviewed the requirements and confirm I can deliver on this.

My understanding:
{key_points}

I'll start working on this right away and will provide daily progress updates.

Expected completion: [Estimated Date]

Best regards"""
        },
        {
            "tone": "Clarification Needed",
            "template": """Hi {sender_name},

Thank you for the detailed task description. I have a few questions before I proceed:

1. [Clarification question about scope]
2. [Question about priority relative to other work]
3. [Technical clarification]

I want to ensure we're aligned before diving in. Could we do a quick 10-minute sync?

Best regards"""
        },
        {
            "tone": "Timeline Concern",
            "template": """Hi {sender_name},

I've reviewed the task requirements. While I understand the importance, I'd like to flag a potential timeline concern.

The task involves:
{key_points}

Given the scope, the proposed deadline may be tight. I can either:
a) Deliver a smaller scope by the deadline
b) Deliver the full scope with an extended deadline of [Proposed Date]

What would you prefer? I want to set realistic expectations.

Best regards"""
        }
    ],
    "💬 General Info": [
        {
            "tone": "Acknowledgment",
            "template": """Hi {sender_name},

Thank you for sharing this update. I've noted the key information.

{key_points}

Appreciate keeping us informed!

Best regards"""
        },
        {
            "tone": "Follow-up Question",
            "template": """Hi {sender_name},

Thanks for this update. I found it very informative.

I had a quick question:
- [Your question here]

No urgency on the response — whenever you get a chance.

Thanks!"""
        },
        {
            "tone": "Share with Team",
            "template": """Hi {sender_name},

Great information — thank you for sharing. I've forwarded this to my team as well so everyone is in the loop.

Best regards"""
        }
    ]
}


def extract_key_points(body: str, max_points: int = 3) -> list:
    """Extract key action items or points from email body."""
    lines = body.strip().split('\n')
    key_points = []

    for line in lines:
        line = line.strip()
        # Look for numbered items, bullet points, or action-oriented lines
        if re.match(r'^(\d+[\.\):]|[-•▪▸✅🔹🔴🟡🟢□☐])\s+', line):
            clean = re.sub(r'^(\d+[\.\):]|[-•▪▸✅🔹🔴🟡🟢□☐])\s+', '', line).strip()
            if len(clean) > 10:
                key_points.append(clean)
        elif any(kw in line.lower() for kw in ["deadline:", "due:", "date:", "time:", "location:"]):
            key_points.append(line)

    return key_points[:max_points] if key_points else ["Acknowledged the content of your message"]


def generate_replies(email: dict, category: str) -> list:
    """Generate multiple reply suggestions for a given email."""
    sender_name = email.get("from_name", email["from"]).split("(")[0].strip()
    key_points = extract_key_points(email["body"])
    key_points_formatted = "\n".join(f"• {point}" for point in key_points)

    templates = REPLY_TEMPLATES.get(category, REPLY_TEMPLATES["💬 General Info"])
    replies = []

    for template_info in templates:
        reply_text = template_info["template"].format(
            sender_name=sender_name,
            key_points=key_points_formatted
        )
        replies.append({
            "tone": template_info["tone"],
            "text": reply_text.strip()
        })

    return replies


# ═══════════════════════════════════════════════════════════════
# FULL ANALYSIS PIPELINE
# ═══════════════════════════════════════════════════════════════

def analyze_email(email: dict) -> dict:
    """Run the complete AI analysis pipeline on a single email."""
    subject = email.get("subject", "")
    body = email.get("body", "")
    date_str = email.get("date", "")

    # 1. Classification
    classification = classify_email(subject, body)

    # 2. Priority scoring
    priority = calculate_priority(subject, body, classification["category"], date_str)

    # 3. Summarization
    summary = summarize_email(subject, body)

    # 4. Auto-reply generation
    replies = generate_replies(email, classification["category"])

    return {
        "email_id": email.get("id"),
        "classification": classification,
        "priority": priority,
        "summary": summary,
        "suggested_replies": replies
    }


def analyze_all_emails(emails: list) -> list:
    """Analyze all emails and return sorted by priority."""
    results = []
    for email in emails:
        analysis = analyze_email(email)
        results.append({**email, "analysis": analysis})

    # Sort by priority score (highest first)
    results.sort(key=lambda x: x["analysis"]["priority"]["score"], reverse=True)
    return results
