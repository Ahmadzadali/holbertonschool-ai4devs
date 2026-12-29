using System;

class Program
{
    static void Main()
    {
        string total = 0;
        int[] numbers = { 10, 20, 30 };

        foreach (int number in numbers)
        {
            total += number;
        }

        Console.WriteLine(total);
    }
}
