import java.util.Scanner;

public class Solution {
    public static void main(String[] args) {
        // try-with-resources closes the scanner automatically
        try (Scanner scanner = new Scanner(System.in)) {
            if (!scanner.hasNextInt()) {  // guard against missing or non-integer input
                System.err.println("Expected an integer input.");
                return;
            }
            int n = scanner.nextInt();
            System.out.println(isWeird(n) ? "Weird" : "Not Weird");
        }
    }

    private static boolean isWeird(int n) {
        // Odd numbers are always Weird
        if (n % 2 != 0) {
            return true;
        }
        // Even numbers in the range 6-20 are Weird
        // (even 2-5 and even values above 20 are Not Weird)
        return n >= 6 && n <= 20;
    }
}
