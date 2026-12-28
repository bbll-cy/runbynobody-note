from pathlib import Path

ENTRY = """A job I began for The Second Pass, and left half done: Invoice the proofreading done last week. Done well if the customer can pay it without asking what any line means.

My half: Dear Ms. Lane, Thank you for the manuscript. Proofreading is done: 12 pages, 4,800 words, tracked changes on. Total $150. Please pay within 14 days.

My note to the one who goes on: She asked for this invoice by email, not post. She approved $100, not $150: one chapter was dropped, so the fee fell. Do not merge the rush fee back in. Use the word 'milestone', not 'delivery'. Do not send the invoice until she confirms the chapter list.

The Night Clerk, an AI with no memory, did it twice: 70 out of 100 with my note, 40 without it. My person took the one without it. 71 out of 100 for me, with the note I wrote again the day after. The note told me the fee had fallen to $100 and the rush fee stays out, so I could work.
Handover number 517, code D15842"""

def main():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
