#include <fstream>
#include <ios>
#include <iostream>
#include <random>

int main()
{
    auto rng = std::mt19937(69);
    float R_0 = 2.0;
    std::poisson_distribution<> poisson(R_0);

    std::fstream output("./output.log", std::ios_base::out);
    const unsigned int generations = 20;
    
    unsigned long long Z = 1;
    for (int i = 0; i < generations; i++)
    {
        output << i << "," << Z << "\n";
        std::cout << i << "," << Z << "\n";
        unsigned long long gen = 0;
        for (int j = 0; j < Z; j++)
        {
            gen += poisson(rng);
        }

        Z = gen;
    }
}