"""
Builds data/tickets.csv.

The assignment says "you'll receive a small labeled dataset" but none was
attached, so this generates a synthetic-but-realistic one instead: 4
categories (Billing, Technical, HR, General), ~50 tickets each, assembled
from phrase banks + random slot-filling (names, amounts, order ids, dates)
so entries aren't identical templates repeated verbatim.

Run once: python generate_dataset.py
"""

import random
import csv

random.seed(42)

FIRST_NAMES = ["Alex", "Priya", "Daniel", "Sara", "Ravi", "Emma", "Wei",
               "Fatima", "Tom", "Nina", "Carlos", "Meera", "Jake", "Lucia"]

PRODUCTS = ["the dashboard", "the mobile app", "your platform", "the desktop client",
            "the API", "the web portal", "the billing portal", "the admin console"]

ORDER_ID = lambda: f"#{random.randint(10000, 99999)}"
AMOUNT = lambda: f"${random.randint(9, 499)}.{random.randint(0,99):02d}"
DATE = lambda: f"{random.choice(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])} {random.randint(1,28)}"

# ---------------------------------------------------------------------------
# BILLING
# ---------------------------------------------------------------------------
billing_subjects = [
    "Overcharged on my last invoice",
    "Refund not received yet",
    "Card declined during renewal",
    "Question about proration on upgrade",
    "Duplicate charge on my account",
    "Billing cycle date is wrong",
    "Need a copy of invoice {oid}",
    "Cancel auto-renewal",
    "Tax amount looks incorrect",
    "Downgrade plan and get refund",
    "Payment method update failing",
    "Late fee applied by mistake",
    "Subscription charged twice this month",
    "Where is my receipt for {oid}",
    "Credit not applied to invoice",
]
billing_bodies = [
    "Hi, I was charged {amt} on {date} but my plan is only supposed to cost less than that. Can someone check my account and explain the difference?",
    "I cancelled my subscription last month but I still see a charge of {amt} on {date}. I'd like a refund processed as soon as possible.",
    "My card was declined when the system tried to auto-renew on {date}, even though there's enough balance on it. Can you look into why the transaction failed?",
    "I upgraded from the basic to the pro plan mid-cycle and I'm not sure if I was billed correctly for the remaining days. Could someone walk me through the proration?",
    "There are two identical charges of {amt} on my statement, both dated {date}, order {oid}. This looks like a duplicate transaction, please refund one of them.",
    "My billing cycle used to renew on the 1st but it now shows {date} instead. I didn't change any settings, so I'm confused about why the date moved.",
    "Could you send me a PDF copy of the invoice for order {oid}? I need it for our accounting records.",
    "Please cancel auto-renewal on my account effective immediately, I do not want to be charged again next cycle.",
    "The tax line on invoice {oid} shows an amount that doesn't match our usual rate. Can someone confirm this is correct or issue a corrected invoice?",
    "I want to downgrade from the enterprise plan to the standard one and get a partial refund for the unused days this month.",
    "I keep getting an error when I try to update my payment method on {product}, it just says 'transaction failed' with no other detail.",
    "I was charged a late fee of {amt} even though I paid on time on {date}. Please reverse this charge.",
    "My statement shows my subscription was charged twice this month, once on the 1st and once on {date}. Only one charge should have gone through.",
    "I never received a receipt for order {oid}, could you resend it to my email on file?",
    "I had store credit on my account that should have covered part of invoice {oid}, but it looks like the full amount was charged instead.",
]

# ---------------------------------------------------------------------------
# TECHNICAL
# ---------------------------------------------------------------------------
tech_subjects = [
    "{product} keeps crashing on startup",
    "Can't log in, getting error 500",
    "Sync between devices is broken",
    "App is down for our whole team",
    "Password reset link not working",
    "Data isn't saving after I submit the form",
    "Integration with Slack stopped working",
    "Page won't load, stuck on spinner",
    "API returning 403 for valid requests",
    "Mobile app crashes when opening reports",
    "Export to CSV is failing silently",
    "Two-factor code never arrives",
    "Dashboard showing blank white screen",
    "Uploads stuck at 0% forever",
    "Search feature returns no results at all",
]
tech_bodies = [
    "Every time I open {product} on my laptop it crashes within a few seconds of loading. I've tried reinstalling twice, same result. Running Windows 11.",
    "I've been trying to log in for the last hour and keep getting a 500 internal server error. My teammates say they can log in fine.",
    "Changes I make on desktop aren't showing up on mobile and vice versa. The sync indicator says 'up to date' but the data is clearly different.",
    "{product} is completely down for our entire team right now, nobody can access it, this is blocking our whole workday.",
    "I requested a password reset and clicked the link in the email but it just says the link has expired, even though I clicked it within a minute.",
    "I fill out the intake form, hit submit, and it looks successful, but when I refresh the page none of my entries are there.",
    "Our Slack integration used to post updates automatically and it just stopped working sometime after {date}, no error message anywhere.",
    "The page is stuck on a loading spinner and never finishes loading, I've tried clearing cache and a different browser with the same result.",
    "I'm calling the reports endpoint with the same API key I always use and now getting a 403 forbidden even though nothing changed on our side.",
    "The mobile app crashes every single time I try to open the reports tab, works fine everywhere else in the app.",
    "When I try to export my data to CSV, the button spins for a bit and then nothing happens, no file downloads and no error shows up.",
    "I never receive the two-factor authentication code by SMS, I've tried resending it five times over the last 20 minutes.",
    "The dashboard just shows a blank white screen after I log in, console shows a JavaScript error but I don't know what it means.",
    "My file upload has been stuck at 0% for over ten minutes now, tried a smaller file and it still won't move past 0%.",
    "The search bar returns zero results for terms I know exist in my data, this started happening today out of nowhere.",
]

# ---------------------------------------------------------------------------
# HR
# ---------------------------------------------------------------------------
hr_subjects = [
    "Question about my leave balance",
    "Payroll discrepancy this month",
    "Need help with benefits enrollment",
    "Requesting work from home approval",
    "Performance review scheduling",
    "Onboarding checklist for new hire",
    "Resignation letter submission",
    "Missing reimbursement in payslip",
    "Question about parental leave policy",
    "Need updated offer letter",
    "Background verification pending",
    "Promotion discussion follow up",
    "Employee ID card not issued yet",
    "PF withdrawal process query",
    "Complaint about a coworker's conduct",
]
hr_bodies = [
    "Hi HR team, could you confirm how many paid leave days I have left for this year? My portal shows a number that doesn't match my own tracking.",
    "My payslip for {date} shows a lower amount than expected, it looks like a deduction was applied that I don't recognize. Could someone review this?",
    "I'm trying to enroll in the health benefits plan before the deadline but the portal keeps throwing an error when I submit my selections.",
    "I'd like to request approval to work from home for the next two weeks starting {date} due to a family situation.",
    "Can someone help me schedule my annual performance review with my manager? I haven't heard back about a date yet.",
    "Could you send over the onboarding checklist for our new hire starting {date}? I want to make sure IT and payroll are looped in on time.",
    "I'm writing to formally submit my resignation, my last working day will be {date}. Please let me know the next steps for offboarding.",
    "I submitted a travel reimbursement request last month for {amt} and it's not showing up on my latest payslip, could you check the status?",
    "I have a question about the parental leave policy, specifically how much notice I need to give before the leave starts.",
    "I recently accepted a new role internally and need an updated offer letter reflecting the new title and compensation.",
    "My background verification has been pending for over two weeks now and it's blocking my final onboarding steps, can you check on the status?",
    "Following up on the promotion discussion from last quarter, I wanted to check what the next steps are and when a decision might be made.",
    "I started three weeks ago and still haven't received my employee ID card, is there something I need to do to get it issued?",
    "I'd like to understand the process for a partial PF withdrawal, what documents do I need to submit and how long does it usually take?",
    "I want to raise a concern about a coworker's behavior in our last team meeting, I'd like to discuss this privately with someone from HR.",
]

# ---------------------------------------------------------------------------
# GENERAL
# ---------------------------------------------------------------------------
general_subjects = [
    "General question about your product",
    "Interested in a partnership",
    "Feedback on recent update",
    "Press inquiry for an article",
    "Where can I find your documentation",
    "Just wanted to say thanks",
    "Event sponsorship inquiry",
    "Unsubscribe from marketing emails",
    "Requesting a product demo",
    "Question before signing up",
    "Do you have a referral program",
    "Media kit request",
    "Feature suggestion for the roadmap",
    "How do I contact your sales team",
    "Inquiry about enterprise pricing tiers",
]
general_bodies = [
    "Hi, I'm just exploring {product} and had a general question about what it's best suited for before I commit to anything. Not urgent at all.",
    "We run a small startup and would love to explore a potential partnership or integration with your product, who's the best person to talk to?",
    "Wanted to share some quick feedback after using the latest update, overall it feels smoother but I have a couple of small suggestions.",
    "I'm writing an article about tools in this space and would love a quick quote or some background info from your team, happy to work around your schedule.",
    "Could you point me to your developer documentation? I couldn't find a direct link on the website.",
    "No issue to report, just wanted to say the support team has been great and {product} has made our workflow a lot easier.",
    "We're organizing an industry meetup next quarter and wondered if your company would be interested in sponsoring or having a booth.",
    "Please remove me from your marketing email list, I'd still like to keep my account but stop receiving newsletters.",
    "Could someone set up a product demo for our team? We're evaluating a few tools and want to see {product} in action.",
    "Before I sign up, I wanted to ask a couple of quick questions about how {product} handles data across regions.",
    "Do you currently have a referral program for existing customers? I'd like to recommend a few colleagues.",
    "Could you send over a media kit or brand assets, we're featuring your company in a roundup piece.",
    "I have a small feature suggestion, it would be great if {product} supported dark mode across all views, not just the dashboard.",
    "I couldn't find a direct line to your sales team on the website, could someone point me in the right direction?",
    "Could you share more detail on what's included in the enterprise pricing tier compared to the standard one?",
]

CATEGORY_BANK = {
    "Billing": (billing_subjects, billing_bodies),
    "Technical": (tech_subjects, tech_bodies),
    "HR": (hr_subjects, hr_bodies),
    "General": (general_subjects, general_bodies),
}

def fill(text):
    return text.format(
        product=random.choice(PRODUCTS),
        oid=ORDER_ID(),
        amt=AMOUNT(),
        date=DATE(),
    )

def build_rows(per_category=50):
    rows = []
    ticket_id = 1000
    for category, (subjects, bodies) in CATEGORY_BANK.items():
        # cycle through subject/body combos with slot-filling so we get
        # `per_category` distinct-ish rows out of ~15 templates each
        for i in range(per_category):
            subj = random.choice(subjects)
            body = random.choice(bodies)
            name = random.choice(FIRST_NAMES)
            row = {
                "ticket_id": ticket_id,
                "subject": fill(subj),
                "body": f"{fill(body)} Thanks, {name}",
                "category": category,
            }
            rows.append(row)
            ticket_id += 1
    random.shuffle(rows)
    return rows

# A handful of hand-written, deliberately ambiguous tickets that share
# vocabulary across categories (payment errors that are really bugs,
# pricing questions that aren't quite billing issues, etc). Without these
# the synthetic set is too clean, every category has its own vocabulary
# island and any model hits ~100% accuracy, which isn't a useful evaluation.
HARD_EXAMPLES = [
    ("Card update keeps failing", "Every time I try to update my card on the billing portal it throws a generic error and won't save the new details.", "Technical"),
    ("Payment page is broken", "The payment page just spins forever after I click pay, never actually completes the transaction.", "Technical"),
    ("Error when viewing my invoice", "I get a blank screen with a console error whenever I try to open my latest invoice online.", "Technical"),
    ("Charged for a feature that's broken", "I'm paying for the pro tier specifically for the export feature and it hasn't worked in two weeks, I want a partial refund.", "Billing"),
    ("Subscription still active after cancelling", "I cancelled weeks ago through the app but I'm still being billed every month, can someone actually cancel this on your end.", "Billing"),
    ("Question about team pricing", "Curious how billing works if we add more seats mid-cycle, would love a quick breakdown before we commit.", "General"),
    ("How does your pricing compare to competitors", "Doing some research before we sign up, could you share how your plans compare price-wise to similar tools.", "General"),
    ("Salary revision timeline", "Following up on when salary revisions typically get processed after a promotion is approved.", "HR"),
    ("Payslip access issue", "I can't access last month's payslip on the HR portal, it just shows a loading icon indefinitely.", "Technical"),
    ("Reimbursement portal not loading", "The expense reimbursement portal has been down for me since yesterday, just a blank page.", "Technical"),
    ("New hire laptop request", "Could someone in HR coordinate with IT to get a laptop ready for our new hire starting next week.", "HR"),
    ("Question about referral bonus payout", "When does the employee referral bonus actually get paid out, is it with the next payroll cycle.", "HR"),
    ("General question about data retention", "How long do you retain ticket and account data after someone closes their account, just curious for our own records.", "General"),
    ("Feature works but billing is confusing", "The product itself works fine but I genuinely can't tell what I'm being charged for each month, the invoice breakdown is unclear.", "Billing"),
    ("Can't tell if this is a bug or expected", "Not sure if this is intentional or a bug, but my usage numbers reset randomly and I lose my history.", "Technical"),
    ("Interested in switching plans", "We're thinking about moving from monthly to annual billing, what would that change about our current rate.", "Billing"),
    ("Team offsite sponsorship ask", "We're a customer running an internal hackathon and wondered if you'd sponsor some swag, not an HR or billing thing, just a fun ask.", "General"),
    ("Manager access request", "Could someone grant my manager admin access on the account, not sure if that's a support or HR request.", "General"),
    ("Delayed final settlement", "It's been three weeks since my last working day and I still haven't received my final settlement amount.", "HR"),
    ("Random logouts all day", "I keep getting logged out of the platform randomly every 10-15 minutes, having to sign back in constantly.", "Technical"),
]

if __name__ == "__main__":
    rows = build_rows(per_category=50)
    ticket_id = max(r["ticket_id"] for r in rows) + 1
    for subj, body, cat in HARD_EXAMPLES:
        rows.append({"ticket_id": ticket_id, "subject": subj, "body": body, "category": cat})
        ticket_id += 1
    random.shuffle(rows)
    with open("data/tickets.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["ticket_id", "subject", "body", "category"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to data/tickets.csv")
