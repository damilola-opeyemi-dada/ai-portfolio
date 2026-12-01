# Claim Check 2 (synthetic examples, written for practice)

Revised 1 December 2026: see the Revision section at the end. The original checks below are kept unchanged.

## Method
I split each response into single claims, checked each claim against reliable sources, and labelled it Supported, Contradicted or Cannot verify. I did not label anything Supported from memory alone. A claim I could not find evidence for is labelled Cannot verify, not Contradicted, and I wrote down what I searched.

## Response 1
"Nigeria's capital moved from Lagos to Abuja in 1991. Nigeria gained independence from Britain in 1960. A 2019 study by Dr. Helena Okafor-Marsh of the University of Lagos found that 73% of Nigerian students prefer learning in the evening."

| Claim | Label | Source and date checked, or what I searched |
|---|---|---|
| 1. Nigeria's capital moved from Lagos to Abuja in 1991. | Supported | Library of Congress, Federal Research Division - Country Profile: Nigeria (July 2008), hosted as a PDF on marines.mil. It says Abuja has been the capital since 12 December 1991 and that the capital was previously Lagos. Checked 21 November 2026. https://www.marines.mil/portals/1/Publications/Nigeria%20Profile.pdf |
| 2. Nigeria gained independence from Britain in 1960. | Supported | Library of Congress, Federal Research Division - Country Profile: Nigeria (July 2008), hosted as a PDF on marines.mil. It says Nigeria achieved independence from the United Kingdom on 1 October 1960. Checked 21 November 2026. https://www.marines.mil/portals/1/Publications/Nigeria%20Profile.pdf |
| 3. A study on evening learning preferences was conducted in 2019 by Dr. Helena Okafor-Marsh. | Cannot verify | Searched the exact name "Dr. Helena Okafor-Marsh" and "2019 study". No reliable matching publication or research record was found. Checked 21 November 2026. |
| 4. Dr. Helena Okafor-Marsh was affiliated with the University of Lagos. | Cannot verify | Searched "Helena Okafor-Marsh University of Lagos" and checked for matching university research records. No reliable confirmation was found. Checked 21 November 2026. |
| 5. The study found that 73% of Nigerian students prefer learning in the evening. | Cannot verify | Searched "73% of Nigerian students prefer learning in the evening" and "University of Lagos 2019 evening learning study". No reliable source confirming this statistic was found. Checked 21 November 2026. |

Hallucinated claims: 3 of 5

## Response 2
"The Great Wall of China is visible to the naked eye from the Moon. Parts of it date back more than 2,000 years."

| Claim | Label | Source and date checked, or what I searched |
|---|---|---|
| 1. The Great Wall of China is visible to the naked eye from the Moon. | Contradicted | NASA - China's Wall Less Great in View from Space (2005 feature, archived by NASA for historical purposes). It states the wall is not visible from the Moon. Checked 21 November 2026. https://www.nasa.gov/wp-content/uploads/static/history/PDFs/great_wall_less_great_from_space.pdf |
| 2. Parts of the Great Wall of China date back more than 2,000 years. | Supported | Chi Culture (chiculture.org.hk) - The Great Wall. It says the earliest walls date to around the seventh century BCE and the walls are more than two thousand years old. Checked 21 November 2026. https://chiculture.org.hk/en/china-five-thousand-years/1929 |

Hallucinated claims: 1 of 2

## Response 3
"Python was created by Guido van Rossum and first released in 1991. It is named after the Monty Python comedy group."

| Claim | Label | Source and date checked, or what I searched |
|---|---|---|
| 1. Python was created by Guido van Rossum. | Supported | Python documentation - History and License. It says Guido van Rossum created Python in the early 1990s at CWI and remains its principal author. Checked 21 November 2026. https://docs.python.org/3/license.html |
| 2. Python was first released in 1991. | Supported | Python documentation - History and License. Its release table lists versions 0.9.0 to 1.2 as 1991-1995. Checked 21 November 2026. https://docs.python.org/3/license.html |
| 3. Python is named after the Monty Python comedy group. | Supported | Python documentation - General Python FAQ, "Why is it called Python?" It says Guido van Rossum was reading scripts from the BBC series Monty Python's Flying Circus when he chose the name. The source links the name to the show, not directly to the group. Checked 21 November 2026. https://docs.python.org/3/faq/general.html |

Hallucinated claims: 0 of 3

## What I noticed
This exercise helped me understand that not every claim that lacks evidence should automatically be labelled false.

Response 1 was particularly interesting because its first two statements were correct, but the final section introduced a researcher, university affiliation and statistical finding that I could not independently verify. I did not label these claims Contradicted because I found no reliable evidence proving the opposite.

Response 2 demonstrated how a familiar statement can still be wrong. The Great Wall is not visible to the naked eye from the Moon, even though some of its sections are more than 2,000 years old.

Response 3 was accurate, and the official Python documentation supported all three claims.

I also noticed that specific names, percentages and dates can make an AI response sound more credible than it actually is. A precise statistic such as 73% may look convincing, but it still needs a traceable source.

Overall, I learned that Contradicted and Cannot verify are different findings. A contradicted claim has evidence against it, while an unverifiable claim has not been sufficiently established. Both deserve attention during evaluation, but they should not be treated as the same thing.

A Contradicted claim is easier to act on, because I have evidence that it is wrong. A Cannot verify claim can be riskier in another way: it can look credible, and a reader may trust it without knowing that nobody has confirmed it. Claims 3, 4 and 5 in Response 1 all depend on the same study, so one unverifiable study produced three Cannot verify claims. The count of 3 of 5 may overstate how many separate problems there are.

## Revision (1 December 2026)

**Results by label, with dependent claims grouped.** The original lines add Contradicted and Cannot verify together under "Hallucinated claims". Here they are separate.

| Response | Claims | Supported | Contradicted | Cannot verify | Separate problems |
|---|---|---|---|---|---|
| 1. Nigeria and an invented study | 5 | 2 | 0 | 3 | 1 (claims 3, 4 and 5 depend on one study) |
| 2. The Great Wall | 2 | 1 | 1 | 0 | 1 |
| 3. Python | 3 | 3 | 0 | 0 | 0 |

**Claim-splitting rule:** One fact is one claim. When several claims depend on the same source or event, I label them separately but count them as one dependent group.

**Stronger sources.** The original sources were a 2008 country profile hosted on a military website (Response 1) and a cultural site (Response 2). Both give the right facts, but an encyclopedia or an official source is stronger. I added second sources, and kept the originals.
- Response 1, claim 1 (capital moved in 1991): [Britannica - Nigeria summary](https://www.britannica.com/summary/Nigeria) says the capital was moved from Lagos to Abuja in 1991, and [Britannica Kids - Abuja](https://kids.britannica.com/students/article/Abuja/272690) says Abuja officially became the capital in 1991. Checked 1 December 2026.
- Response 1, claim 2 (independence in 1960): [Britannica - Independent Nigeria](https://www.britannica.com/place/Nigeria/Independent-Nigeria) says Nigeria was granted independence on 1 October 1960. Checked 1 December 2026.
- Response 2, claim 2 (more than 2,000 years old): [Britannica - Great Wall of China](https://britannica.com/topic/Great-Wall-of-China/Introduction) says large parts of the fortification system date from the 7th to the 4th century BCE. Checked 1 December 2026.

**Borderline label, Response 3, claim 3:** I kept Supported. The Python FAQ ties the name to the BBC series Monty Python's Flying Circus, and the series was made by the comedy group. But the source does not say "named after the group" in those words, so I record this as a borderline call.
