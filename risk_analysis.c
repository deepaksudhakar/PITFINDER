#include <stdio.h>

int calculateRisk(float length, float width, float depth)
{
    float area = length * width;

    if(depth >= 10 || area >= 1000)
    {
        return 3;
    }
    else if(depth >= 5 || area >= 400)
    {
        return 2;
    }
    else
    {
        return 1;
    }
}