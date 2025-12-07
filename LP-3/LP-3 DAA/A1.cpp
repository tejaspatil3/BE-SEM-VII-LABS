// 1: Write a program to calculate Fibonacci numbers and find its step count.

#include <iostream>
#include <vector>
using namespace std;

// Iterative Fibonacci
int ItStepFibonacci(int n, int &steps) {
    if (n == 0) {
        steps = 1;
        return 0;
    }
    if (n == 1) {
        steps = 1;
        return 1;
    }

    vector<int> v(n + 1);
    v[0] = 0;
    v[1] = 1;
    steps = 2;

    for (int i = 2; i <= n; i++) {
        v[i] = v[i - 1] + v[i - 2];
        steps++;
    }
    return v[n];
}

int recSteps = 0;

// Recursive Fibonacci
int RecStepFibonacci(int n) {
    recSteps++;
    if (n == 0) return 0;
    if (n == 1) return 1;
    return RecStepFibonacci(n - 1) + RecStepFibonacci(n - 2);
}

int main() {
    int n;
    cin >> n;

    int itSteps = 0;
    int fibIter = ItStepFibonacci(n, itSteps);
    int fibRec = RecStepFibonacci(n);

    cout << "Fibonacci Value (Iterative): " << fibIter << endl;
    cout << "Fibonacci Value (Recursive): " << fibRec << endl;
    cout << "Steps required using Iteration: " << itSteps << endl;
    cout << "Steps required using Recursion: " << recSteps << endl;

    return 0;
}

/*
Recursive Fibonacci:
Time Complexity: O(2^n)
Auxiliary Space: O(n) due to recursion stack

Iterative Fibonacci:
Time Complexity: O(n)
Auxiliary Space: O(n) (can be reduced to O(1))
*/
