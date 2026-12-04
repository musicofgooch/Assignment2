// Implement the multi-client TCP server described in Assignment2.md.
// Compile: g++ -std=c++17 -O2 -pthread tcpServer.cpp -o tcpServer
// Usage: ./tcpServer PORT
// Include the POSIX socket headers and your chosen concurrency mechanism.
// TODO: parse PORT, socket/bind/listen, repeatedly accept clients.
// TODO: handle at least two simultaneous clients independently.
// TODO: buffer bytes into newline-terminated messages and echo each line.
// TODO: handle partial sends, client EOF, and clean up each client.
int main(int argc, char **argv) {
    (void)argc; (void)argv;
    return 1; // Replace this scaffold with your implementation.
}
