# Assignment 2 — Supporting report
Name:Andrew Gooch
Student ID:009328807
Acknowledged collaborators and sources: GeeksforGeeks (Could not figure out implementation of last problem)

## Memory allocation
For first fit, I look for the the first available spot to fit each request. That ended up being blocks 4, 1, 3, and then 5.  For best fit, I look for the most optimal sized block to fit each request. They were 4, 1, 6, 5   For worst fit, I used the largest possible blocks, being 9, 8, 4, 1.  

## Banker's algorithm
To get the need for each section, I subtracted the max resources from the allocated resources. I then found a safe state by starting with process 5, moving to 3, then 1, then 2, and finally 4.  If Process 2 is as stated, both the need and available would immidiately fail, as the first 3 exceeds the remaing need and yet has insufficent available resources.  

## Page replacement and FIFO
For each of FIFO, LRU, and Optimal, I found the faults by working them out seperately.  FIFO was easy as the the oldest instance gets removed after the original frames are filled this left us with 18, 18, 15, and 8 respectively for  3, 4, 5, and 7
LRU was slightly more challenging as we took into account repeated numbers and made them hit instead of fault.  This lead to 19, 17, 16, and 8 respectively as well.
For optimal, we are able to look at the entire chain before finalizing our choices.  This allows for the least amount of faults possible, having 14, 12, 10, and 8
Include your replacement work, commands and output for the provided reference string, and your two Belady runs. Explain what demonstrates the anomaly.

## Multi-client TCP implementation
Explain your concurrency design, message framing, send/receive loops and disconnect handling. Include screenshots or transcripts showing two clients connected together and communicating independently.

Export this report as report.pdf or report.docx for your submission. Report prose and screenshots are supporting evidence; the 100-point automatic score comes from answers.json and executable behavior. The instructor may review the report for academic integrity and follow up separately.
