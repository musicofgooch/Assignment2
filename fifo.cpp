// Adapted from the FIFO queue example supplied in the original Assignment 2.
// Compile: g++ -std=c++17 -O2 fifo.cpp -o fifo
// Usage: ./fifo FRAMES   (page numbers on stdin, terminated by EOF or -99)
#include <iostream>
#include <deque>
#include <cstdlib>

int main(int argc, char **argv) {
    if (argc != 2) return 1;
    int frames = std::atoi(argv[1]);
    if (frames < 1) return 1;
    std::deque<int> pages;
    int page, faults = 0;
    while (std::cin >> page && page != -99) {
        bool hit = false;
        for (int resident : pages) if (resident == page) hit = true;
        if (hit) continue; // FIFO order does not change on a hit.
        ++faults;
        if (static_cast<int>(pages.size()) == frames) pages.pop_front();
        pages.push_back(page);
    }
    std::cout << "FAULTS " << faults << '\n';
}
