# Annotation Guidelines (version 2)

Version 2 changes rules 3, 7 and 8 of version 1 (see annotation-guidelines.md). The changes come from the gaps found in rounds 1 and 2. They have not been tested before round 3.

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

## What the second labeller receives
Only this file and the list of messages. They do not see my labels.

## What changed from version 1
- Rule 3 used to say "label the part that comes last". It now says that a reported problem makes the message a Complaint.
- Rule 7 is new. Version 1 had no rule for praise plus a question.
- Rule 8 is new. Version 1 did not say whether a bare thank-you counts as Praise.
