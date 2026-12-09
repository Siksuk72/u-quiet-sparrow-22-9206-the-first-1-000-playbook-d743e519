"""Write one short playbook for making $1,000 in the first week with an AI agent."""

# Second-pass note: the math is 2 x ($150 setup + $250 first month) + $200 deposit = $1,000.
import os

TEXT = (
    "Sell a done-for-you AI receptionist to local dental clinics. The agent answers "
    "missed calls, books appointments, and texts reminders. Sell recovered bookings, "
    "not tech: clinics lose patients on every unanswered call.\n\n"
    "Day 1: build one working demo with a free voice agent and a booking page; record a "
    "60-second video of a call. Startup cost: $0, free tiers only.\n\n"
    "Day 2-3: list 40 clinics in one city from Google Maps. The agent drafts a short "
    "personal email per clinic and a call script; send 20 emails a day.\n\n"
    "Day 4-5: call the clinics that opened it. Offer a free 7-day trial on their "
    "real phone line, then $250 a month plus a $150 setup fee.\n\n"
    "Day 6-7: close. Two clinics paying setup plus first month is $800; a third pays a "
    "$200 trial deposit: $1,000 total. Clients pay by card link; money lands in 1-2 days, "
    "inside the week.\n\n"
    "Start today: pick one city, list 10 clinics, send the first email."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
