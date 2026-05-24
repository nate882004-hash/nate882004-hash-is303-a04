"""
Nathan Ball
IS 303 - A04

Study Timer

This program logs study sessions with a subject, duration, and date,
then displays statistics including total time, busiest subject, and a full report.

Inputs:
- Subject name (string)
- Duration in minutes (float)
- Date of session (defaults to today if left blank)

Processes:
- get_valid_float(prompt): keeps asking until the user enters a valid positive float (try/except)
- get_valid_string(prompt): keeps asking until the user enters a non-empty string
- log_session(sessions, subject, duration, date): adds a session dict to the sessions list, returns updated list
- calculate_totals(sessions): sums up total minutes and returns a dict of per-subject totals
- find_busiest_subject(totals): returns the subject with the most minutes logged
- display_report(sessions, totals): prints a formatted summary of all sessions and statistics

Outputs:
- Full session log with subject, duration, and date
- Total study time (hours and minutes)
- Busiest subject
- Per-subject breakdown
"""

from datetime import date

# --- Functions ---

def get_valid_float(prompt):
    """Keep asking until the user enters a valid positive float."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Nice try, but studying for 0 minutes doesn't count. Enter a positive number.")
            else:
                return value
        except ValueError:
            print("That's not a number. Please enter something your calculator would recognize.")


def get_valid_string(prompt):
    """Keep asking until the user enters a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Subject can't be blank. 'Napping' is technically a valid answer.")


def log_session(sessions, subject, duration, session_date):
    """Add a new study session to the list and return the updated list."""
    session = {
        "subject": subject,
        "duration": duration,
        "date": session_date
    }
    sessions.append(session)
    return sessions


def calculate_totals(sessions):
    """Sum minutes per subject. Returns a dict of {subject: total_minutes}."""
    totals = {}
    for session in sessions:
        subject = session["subject"]
        if subject in totals:
            totals[subject] += session["duration"]
        else:
            totals[subject] = session["duration"]
    return totals


def find_busiest_subject(totals):
    """Return the subject with the highest total minutes."""
    return max(totals, key=totals.get)


def display_report(sessions, totals):
    """Print a formatted report of all sessions and overall statistics."""
    total_minutes = sum(totals.values())
    hours = int(total_minutes // 60)
    minutes = int(total_minutes % 60)
    busiest = find_busiest_subject(totals)

    print("\n" + "=" * 45)
    print("           STUDY SESSION REPORT")
    print("=" * 45)

    for i, session in enumerate(sessions, 1):
        print(f"  {i}. {session['subject']:<20} {session['duration']:>5.0f} min   ({session['date']})")

    print("-" * 45)
    print(f"  Total study time: {hours}h {minutes}m")
    print(f"  Sessions logged:  {len(sessions)}")
    print(f"\n  Subject breakdown:")
    for subject, mins in totals.items():
        print(f"    • {subject}: {mins:.0f} min")
    print(f"\n  Most-studied subject: {busiest} 🏆")
    print("=" * 45)
    print("  Great work! Now go touch some grass.")
    print("=" * 45 + "\n")


# --- Main Flow ---

sessions = []

print("=== Study Session Tracker ===")
print("Log your sessions below. Type 'done' when finished.\n")

while True:
    subject_input = input("Enter subject (or 'done' to finish): ").strip()
    if subject_input.lower() == "done":
        break
    if not subject_input:
        print("Subject can't be blank. Try again.")
        continue

    duration = get_valid_float("  Minutes studied: ")

    date_input = input("  Date (YYYY-MM-DD) or press Enter for today: ").strip()
    if not date_input:
        session_date = date.today().isoformat()
    else:
        session_date = date_input

    sessions = log_session(sessions, subject_input, duration, session_date)
    print(f"  ✓ Logged {duration:.0f} min of {subject_input} on {session_date}\n")

if not sessions:
    print("No sessions logged. Nothing to report — just like a typical Sunday.")
else:
    totals = calculate_totals(sessions)
    display_report(sessions, totals)
