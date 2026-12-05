#include<iostream>
#include <chrono>

int main(int argc,char* argv[]){
    auto start = std::chrono::steady_clock::now();

    // --- Code to measure goes here ---
    for (int i = 0; i < 100000000; ++i)
        ;

    auto end = std::chrono::steady_clock::now();

    // Calculate duration in milliseconds
    auto elapsed = std::chrono::duration_cast<std::chrono::milliseconds>(end - start);
    std::cout << "Elapsed time: " << elapsed.count() << " ms\n";

    return 0;
}