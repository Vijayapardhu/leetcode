# Java If-Else

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

In this challenge, we test your knowledge of using *if-else* conditional statements to automate decision-making processes. An if-else statement has the following logical flow:

![Wikipedia if-else flow chart](https://s3.amazonaws.com/hr-challenge-images/13689/1446563087-4ec019a919-332px-If-Then-Else-diagram.svg.png)

<sub>Source: [Wikipedia](https://en.wikipedia.org/wiki/Conditional_(computer_programming))</sub>

**Task**		
Given an integer, $n$, perform the following conditional actions:

* If $n$ is odd, print `Weird`
* If $n$ is even and in the inclusive range of $2$ to $5$, print `Not Weird`
* If $n$ is even and in the inclusive range of $6$ to $20$, print `Weird`
* If $n$ is even and greater than $20$, print `Not Weird`

Complete the stub code provided in your editor to print whether or not $n$ is weird.

**Input Format**

A single line containing a positive integer, $n$.

**Constraints**

- $ 1 \le n \le 100$

**Output Format**

Print `Weird` if the number is weird; otherwise, print `Not Weird`.

**Sample Input 0**
	
    3
    
**Sample Output 0**
	
    Weird

**Sample Input 1**
	
    24
    
**Sample Output 1**
	
    Not Weird

## Solution

**Language:** Java  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-10T13:34:36.770Z  

```java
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

```

---

[View on HackerRank](https://www.hackerrank.com/challenges/java-if-else/problem)