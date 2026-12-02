"""Chhota sample dataset banata hai (data/emails.csv) taaki project turant chal sake.
Real project ke liye Kaggle ka 'spam.csv' / 'spam_ham_dataset.csv' use karo (README dekho)."""
import csv
import random

random.seed(42)

spam_templates = [
    "Congratulations! You have won a {prize}. Click here to claim now: http://{url}",
    "URGENT: Your {acct} account is suspended. Verify your details immediately at http://{url}",
    "Get {pct}% off on {item}!!! Limited time offer. Buy now",
    "You are selected for a free {prize}. Reply YES to claim your reward",
    "Earn ${amt} per day working from home. No experience needed. Sign up today",
    "Dear customer, your {acct} password expires today. Login here http://{url} to avoid closure",
    "Cheap {item} available. Lowest price guaranteed. Order now and get free shipping",
    "Lottery winner!!! You won ${amt}. Send your bank details to receive the money",
    "Final notice: pay the pending amount now or legal action will be taken. Click http://{url}",
    "Hot singles in your area are waiting. Click here free registration",
    "Increase your income fast with this secret trick. 100% guaranteed money back",
    "Your {acct} gift card of ${amt} is ready. Claim before it expires http://{url}",
]
ham_templates = [
    "Hi {name}, can we move tomorrow's {mtg} to {time}? Let me know if that works.",
    "Please find attached the {doc} for this week. Let me know if you have any questions.",
    "Hey {name}, are you coming to the {event} on Saturday? We are planning dinner after.",
    "Reminder: {mtg} is scheduled for {time} in the conference room.",
    "Thanks for your help with the {doc}. I have reviewed it and made a few comments.",
    "Hi team, the {doc} deadline has been extended to Friday. Please plan accordingly.",
    "{name}, I will send the notes from today's {mtg} by evening.",
    "Can you share the code for the {doc}? I want to test it on my system.",
    "Good morning {name}, hope you are doing well. Just checking in about the project status.",
    "The {event} went really well. Thanks everyone for the effort and support.",
    "Assignment submission for {doc} is due next Monday. Please upload it on the portal.",
    "Lunch at {time}? We can discuss the {doc} over food.",
]
fill = {
    "prize": ["iPhone 15", "$1000 cash prize", "free vacation", "brand new laptop", "gift voucher"],
    "acct": ["bank", "PayPal", "Amazon", "Netflix", "credit card"],
    "pct": ["50", "70", "90", "80"],
    "item": ["watches", "medicines", "sneakers", "software", "handbags"],
    "amt": ["500", "1000", "2500", "10000", "50000"],
    "url": ["bit.ly/win-now", "secure-login-verify.com", "free-prize-claim.net", "get-rich-quick.biz"],
    "name": ["Rahul", "Priya", "Amit", "Sneha", "John", "Neha", "Karan"],
    "mtg": ["meeting", "standup", "review call", "client call", "class"],
    "time": ["3 PM", "10 AM", "noon", "4:30 PM", "tomorrow morning"],
    "doc": ["project report", "presentation", "budget sheet", "lab file", "design document"],
    "event": ["college fest", "team outing", "workshop", "birthday party", "hackathon"],
}

def render(t):
    out = t
    for k, v in fill.items():
        out = out.replace("{" + k + "}", random.choice(v))
    return out

rows = []
for _ in range(300):
    rows.append(("spam", render(random.choice(spam_templates))))
    rows.append(("ham", render(random.choice(ham_templates))))
random.shuffle(rows)

with open("data/emails.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["label", "text"])
    w.writerows(rows)
print(f"data/emails.csv ban gaya ({len(rows)} rows)")
