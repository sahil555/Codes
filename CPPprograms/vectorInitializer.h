#include <iostream>
#include <vector>

class vectorInitializer
{
public:
    std::vector<int> getNumbers(int length)
    {
        std::cout << "*******************************************************" << std::endl;

        std::vector<int> number_array;
        for (int i = 0; i < length; ++i)
        {
            std::cout << "Enter number " << (i + 1) << " : ";
            int num;
            std::cin >> num;
            number_array.push_back(num);
        }
        return number_array;
    }

public:
    void execute(int length)
    {
        std::cout << "Enter the length of the array: ";
        std::cin >> length;
        std::vector<int> numbers = getNumbers(length);
        for (const auto &n : numbers)
        {
            std::cout << n << " \n";
        }
    }
};