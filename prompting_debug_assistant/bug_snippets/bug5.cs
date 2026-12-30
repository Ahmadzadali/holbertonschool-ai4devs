using System;

class Program
{
    static int CalculateTotal(string price, int quantity)
    {
        int total = price * quantity;
        return total;
    }

    static void Main()
    {
        string price = "20";
        int quantity = 3;

        int result = CalculateTotal(price, quantity);

        Console.WriteLine("Total: " + result);
    }
}