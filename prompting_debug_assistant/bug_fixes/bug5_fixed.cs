using System;

class Program
{
    static int CalculateTotal(string price, int quantity)
    {
        int numericPrice = int.Parse(price);
        int total = numericPrice * quantity;

        return total;
    }

    static void Main()
    {
        string price = "20";
        int quantity = 3;

        int result = CalculateTotal(price, quantity);

        if (result != 60)
        {
            throw new Exception("Test failed!");
        }

        Console.WriteLine("Total: " + result);
        Console.WriteLine("Bug 5 tests passed!");
    }
}