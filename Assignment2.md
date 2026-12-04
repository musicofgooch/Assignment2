# CSE 4600 — Individual Assignment 2 (25%)
## Memory, resource safety, page replacement and multi-client TCP

Release: November 22, 2026 (Pacific time). Due: Friday, December 4, 2026, 11:59 p.m. Pacific time.
Submit one ZIP through the Gradescope link on this Canvas assignment. This is individual work. Acknowledge collaborators and sources; submit your own calculations, code, explanations and execution evidence.

This assignment is graded out of 100 points. The course designation remains Assignment 2 (25%). All 100 points are automatically evaluated. The supporting report preserves the explanations and execution evidence required by the original assignment; its prose and screenshots do not carry a separate automatic score. The instructor may review it and follow up separately about academic integrity.

| Component | Points |
|---|---:|
| 1. Memory allocation | 23 |
| 2. Banker's algorithm | 23 |
| 3(a). Page-fault table | 23 |
| 3(b). FIFO execution and Belady anomaly | 13 |
| 4. Multi-client TCP server and client | 18 |
| Total | 100 |

## Submission files
Place these files at the ZIP's top level, without an enclosing folder:

- answers.json: fill the supplied template with your calculations. JSON uses true, false and null in lowercase. Replace every null and P? placeholder. Do not rename keys.
- fifo.cpp OR fifo.c: exactly one source file.
- tcpServer.cpp OR tcpServer.c: exactly one source file.
- tcpClient.cpp OR tcpClient.c: exactly one source file.
- report.pdf OR report.docx: your supporting report. A Markdown outline is supplied; export it to PDF or DOCX.
- Any local .h/.hpp helper headers used by your programs may also be included. Each program must compile from its named source file alone, with its headers; additional .c/.cpp translation units and precompiled binaries are not used.

Run python3 check_submission.py in the folder containing your files before zipping. This checks formatting and packaging, not correctness. In Gradescope, inspect the feedback after each upload. You may resubmit until the due date; the latest submission is used. Compilation failure in one program does not erase credit in the other components.

## 1. Memory allocation — 23 points
Initial free blocks, in address order, are numbered 1 through 9:

| Block | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Capacity (K) | 12 | 4 | 8 | 16 | 9 | 5 | 12 | 17 | 19 |

Requests arrive in this order: 13K, 10K, 5K, 9K.
Work through first fit, best fit and worst fit separately, restarting from the initial blocks for each algorithm. Split a selected block: subtract the request and leave its remaining free capacity at the same block index. Do not merge, reorder or remove block entries; keep zero capacities as zero. Break equal-size ties using the lowest block number. First fit restarts its search at block 1 for each request.

For each request, enter the selected block number and the full nine-element remaining-capacity array in answers.json under memory.first_fit, memory.best_fit and memory.worst_fit. The four rows follow request order. All requests in this problem can be allocated. Include your step-by-step reasoning in the report.

Scoring: first fit 8, best fit 8, worst fit 7. Each algorithm gives equal credit to its four selected-block answers and four complete remaining-capacity rows. Later rows are checked against the correct state at that step.

## 2. Banker's algorithm — 23 points
Resource columns are R1, R2, R3. Process order for matrix rows is P1 through P5.

| Process | Allocation R1 | R2 | R3 | Max R1 | R2 | R3 |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 1 | 4 | 5 | 7 | 5 | 7 |
| P2 | 3 | 0 | 1 | 5 | 3 | 5 |
| P3 | 4 | 2 | 5 | 9 | 2 | 6 |
| P4 | 2 | 3 | 3 | 2 | 5 | 5 |
| P5 | 4 | 0 | 2 | 4 | 0 | 4 |

Available = [1, 1, 6].

1. Calculate Need = Max - Allocation and fill banker.need, a 5 by 3 matrix (8 points; partial credit by entry).
2. Decide whether the snapshot is safe. Fill banker.safe with a boolean and banker.safe_sequence with one safe ordering of all five process names, such as the strings P1 through P5 in your chosen order. Any valid safe sequence is accepted (6 points: decision 1, valid complete sequence 5).
3. Start Work at Available. After each process in your chosen sequence completes, add that process's Allocation to Work. Enter the resulting three-element Work vector in the corresponding row of banker.work_after (5 points; one per correct row). Work rows must follow your submitted feasible sequence; rows after an infeasible step cannot receive credit.
4. In the original snapshot, before any process completes, P2 requests [3, 1, 3]. Should this request be granted? Fill banker.request_p2.grant and select every applicable reason code below in banker.request_p2.reasons. Use each applicable code once and no others. Explain the resource comparisons in the report (4 points: grant decision 1, complete reason selection 3).

Reason codes:

- exceeds_need: at least one requested resource exceeds that process's remaining declared Need.
- insufficient_available: at least one requested resource exceeds Available.
- unsafe_after_tentative_allocation: a request that passes the Need and Available checks would leave an unsafe state after tentative allocation.
- safe_to_grant: the request passes both checks and leaves a safe state.

## 3(a). Page replacement calculations — 23 points
Use this reference string exactly:

3 2 4 2 1 6 4 7 8 2 4 3 1 6 8 4 2 3 1 5

Calculate page faults for FIFO, LRU and Optimal with 3, 4, 5 and 7 frames. Start with empty frames for each of the twelve runs. Every first load is a fault. A FIFO hit does not change queue order; an LRU hit updates recency. Optimal evicts a page whose next use is farthest in the future (or never used again).

Fill page_faults.fifo, page_faults.lru and page_faults.optimal in answers.json. Frame-count keys are strings: "3", "4", "5", "7". The 12 correct cells share 23 points equally; the component score is rounded to two decimals. Include your calculation work in the report.

## 3(b). FIFO execution and Belady anomaly — 13 points
The supplied fifo.cpp adapts the queue implementation from the original assignment. Study it, compile it and run it. You may use this supplied implementation or your own C/C++ version. You are assessed on execution and your observations; this part does not require rewriting the supplied FIFO algorithm from scratch.

The automatic interface is:

    ./fifo FRAMES

Read whitespace-separated nonnegative integer page numbers from standard input, stopping at EOF or -99. The -99 sentinel is not a page. Valid tests use 1 to 8 frames, page numbers from 0 to 20 and at most 100 references. Print exactly one result line in the form:

    FAULTS number

For example, with 3 frames and input 2 3 2 -99, the result is FAULTS 2. Extra diagnostics may go to stderr; stdout should contain the result line only.

Run the supplied Part 3(a) reference string with each frame count. Then run this Belady example with 3 and 4 frames:

1 2 3 4 1 2 5 1 2 3 4 5

Enter both counts and a boolean anomaly conclusion in answers.json under belady. Leave the supplied belady.reference array unchanged. Include both command/output transcripts and explain the result in your report.

Scoring: Belady answer fields 3; program on the supplied reference string 3; hits/initial frames/EOF 3; additional sequences and frame counts 4. A case group earns its points when every case in that group passes.

## 4. Multi-client TCP server and client — 18 points
Extend the single-client TCP socket/chat design to support at least two simultaneous clients. Use C or C++ with POSIX TCP sockets. You may use threads, processes, select/poll, or another appropriate concurrency design. Explain the design in your report and show two clients connected at the same time, each able to exchange messages while the other remains connected.

For repeatable automatic grading, the server responds automatically with an echo of each client's message. A person does not type server replies. This replaces the original example's shared server-keyboard input while preserving the multiple-client socket/concurrency task.

Required server interface:

    ./tcpServer PORT

Listen on the supplied IPv4 TCP port on 127.0.0.1 or INADDR_ANY. Keep accepting clients until the server process is stopped. For each client, receive newline-terminated messages and echo each complete line to that same client, including its final newline, with no prefix. Preserve order and keep client streams separate. A connected client may remain idle; it must not stop another client from receiving replies. When a client disconnects, release its resources and continue serving existing/new clients. No server stdin is supplied.

Required client interface:

    ./tcpClient HOST PORT

HOST is an IPv4 address; automatic tests use 127.0.0.1. Connect to that host and supplied port. Read newline-terminated lines from stdin, send each complete line, receive its complete echo, and print it to stdout. Exit cleanly on stdin EOF. Stdout must contain only echoed lines in order; prompts/logging belong on stderr.

Protocol details for both programs:

- Messages contain zero to 4096 printable ASCII characters followed by one newline. An empty line is a valid message. Test stdin ends after a newline.
- TCP is a byte stream: one recv may contain part of a line or several lines. Buffer until complete lines are available. Loop as needed for partial send/receive operations.
- All messages, including the word exit if sent, are ordinary echoed data. Connection EOF ends that client's session.
- Ports vary between runs; do not hardcode the example port. Do not depend on the working directory or interactive server input.

Scoring: server port/repeated messages 3; two concurrent independent clients 5; fragmented/combined/long messages 2; disconnect/reconnect 2; client host/port/lines/EOF 3; client receive loop/long messages 3. Server and client are tested independently against trusted counterparts, so a working server can earn credit even if your client fails. Each named test group is all-or-nothing.

## Build and run
The grader uses Linux, GCC C11 or G++ C++17, with -O2 -pthread and POSIX APIs. Use Linux, macOS with compatible POSIX APIs, or WSL on Windows to develop/test the socket programs. Windows-only Winsock/Visual Studio socket code is not compatible with this grader.

    g++ -std=c++17 -O2 -pthread fifo.cpp -o fifo
    g++ -std=c++17 -O2 -pthread tcpServer.cpp -o tcpServer
    g++ -std=c++17 -O2 -pthread tcpClient.cpp -o tcpClient
    printf '2 3 2 -99\n' | ./fifo 3

For .c sources, use gcc -std=c11 -D_POSIX_C_SOURCE=200809L -O2 -pthread instead. Run the TCP server in one terminal and two clients in two other terminals, all using the same chosen port (for example 54550). Only submit source, answers and the report, not compiled executables.

## Supporting report and final check
Use report-template.md as an outline. Include calculations, reasoning, FIFO command/output evidence, your TCP design and evidence of two simultaneous clients. Acknowledge any permitted assistance and sources. Do not copy someone else's answers, programs or screenshots. Upload the ZIP, open the Gradescope feedback, and confirm the intended files were received before the deadline.
