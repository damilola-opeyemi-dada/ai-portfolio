# Paste everything below the line into a NEW Claude chat

---

I am doing a data annotation exercise. Please act as an annotator.

Use ONLY the guidelines below. Do not use any other knowledge about this project.

Label each of the 24 messages with exactly one label: Complaint, Question, Praise or Other. For each message, write a short note if you are unsure which label fits, or if you used one of the numbered rules.

Reply with a CSV only, inside a code block, with this header and with every field in double quotes:
"#","message","label","note"

GUIDELINES

# Annotation Guidelines (version 2)

## Task
Each item is a short message that a customer sent to an online shop. Give each message exactly one label.

All messages in this project are synthetic examples written for practice. They are not real customer data.

## Labels

### Complaint
The customer says something went wrong or they are unhappy with the product or service.
- Example: "My parcel arrived two weeks late and the box was crushed."
- Example: "The app keeps logging me out and nobody has replied to my emails."

### Question
The customer asks for information and does not report a problem.
- Example: "Do you deliver to Port Harcourt?"
- Example: "What time does your support team open?"

### Praise
The customer says something positive about the product or service.
- Example: "The shoes fit perfectly and arrived early. Thank you!"
- Example: "Your support agent was kind and solved my issue in minutes."

### Other
The message is none of the above, or it is too unclear to label.
- Example: "Hello"
- Example: "Please send me the invoice for order 4471."

## Rules for hard cases
1. **One label only.** Choose the label that matches what the customer mainly wants or feels.
2. **Complaint and question in one message.** If the customer reports a problem and also asks a question about it, label it Complaint.
3. **Praise and a problem in one message (changed in version 2).** If the message reports something that went wrong (a late delivery, a double charge, a broken item), label it Complaint. This is true even if the problem has already been fixed, even if the praise comes last, and even if the customer says it is minor. Label it Praise only when nothing went wrong.
4. **Sarcasm.** Label what the customer really means. "Great, another late delivery" is a Complaint.
5. **Requests for action** (refund, invoice, change of address) with no complaint or praise are Other.
6. **Not sure.** Choose Other and write a short note saying why. Do not guess.
7. **Praise and a question in one message (new in version 2).** If the question needs a reply from the shop (about stock, prices, delivery or the status of a refund), label it Question. If the question needs no reply, label it Praise.
8. **A thank-you with nothing positive in it (new in version 2).** A thank-you or an acknowledgement that says nothing positive about the product or service is Other. Adding a positive word such as "fast" or "excellent" makes it Praise.

If a message fits more than one rule, a reported problem comes first (rules 2 and 3), then a question (rule 7), then praise.

MESSAGES

1. The dress is beautiful, but the zip broke on the first day.
2. The delivery went wrong at first, but your agent fixed it quickly. Thank you.
3. I was charged twice, but the refund came the same day. Great service.
4. Everything arrived on time and the quality is great. Thank you!
5. The speaker is great, but the box was damaged.
6. Thank you for the quick reply! Do you ship to Kano?
7. Love the shoes! Do they come in black?
8. Great app. Is there a way to export my receipts?
9. Your agent was kind. Has my refund been approved yet?
10. Best shop ever! Why did I not find you sooner?
11. Thanks.
12. Okay, thank you.
13. Thanks for the refund.
14. Thank you for the fast delivery.
15. Received, thank you. The packaging was excellent.
16. Please resend my invoice for order 2210.
17. Kindly change my delivery address to 12 Allen Avenue, Ikeja.
18. Wow, my phone arrived with a cracked screen. Love that for me.
19. Una don try! Delivery fast well well.
20. Abeg, my refund never reach me since last week.
21. How much is the black jacket?
22. Any update on my order? It has been two weeks.
23. Good morning team.
24. The agent was polite but could not solve my problem.
