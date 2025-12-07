// 5: Function to generate Binomial Coefficients using Dynamic Programming
#include <iostream>
using namespace std;

void printBinomialCoefficients(int n) {
    int C[n + 1][n + 1];

    for (int i = 0; i <= n; i++) {
        for (int j = 0; j <= i; j++) {
            // Base cases
            if (j == 0 || j == i)
                C[i][j] = 1;
            else
                C[i][j] = C[i - 1][j - 1] + C[i - 1][j];
        }
    }

    // Display Pascal’s Triangle
    for (int i = 0; i <= n; i++) {
        for (int j = 0; j <= i; j++)
            cout << C[i][j] << " ";
        cout << endl;
    }
}

int main() {
    int n;
    cout << "Enter number of rows: ";
    cin >> n;
    printBinomialCoefficients(n);
    return 0;
}
