#include<iostream>
#include "arthematic.h"

int main(int argc,char* argv[]){

std::cout << "Hello World !\n";

arthematic calc;
int result = calc.mul(5, 3);
std::cout << "Result: " << result << std::endl;

return 0;
}
