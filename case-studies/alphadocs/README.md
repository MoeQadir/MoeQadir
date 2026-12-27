# AlphaDocs digital forensic investigation

**University coursework · Simulated insider investigation · 2024**

## Investigation question

What can a supplied Windows disk image tell us about activity involving removable storage, browsing and deleted files?

## Tools and method

I used Autopsy to examine the disk image. I learned the tool through open-source guidance and support from my university tutor. I examined USB artefacts, browser history and Recycle Bin records and documented the findings in a structured forensic report.

## How to interpret the evidence

| Evidence | Question it helps answer | Limit |
| --- | --- | --- |
| USB artefacts | Which devices did Windows record? | A device record alone cannot establish that a file was copied. |
| Browser history | Which pages appear in the browser record? | A visit alone cannot establish who was using the computer. |
| Recycle Bin records | Which deleted items can be identified? | A deletion record alone cannot establish intent. |

The useful habit is to compare timestamps and context across sources before drawing a conclusion. This summary omits the original disk image, screenshots and case data. There is no software setup for this write-up.

[Back to the portfolio](../../README.md)
