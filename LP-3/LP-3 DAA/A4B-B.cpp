// // Assignment 4 : Write a program to solve a 0-1 Knapsack problem using Branch and bound

#include <iostream>
#include <queue>
#include <vector>
#include <algorithm>
using namespace std;

// Structure for an item
struct Item {
    int weight, value;
};

// Node for Branch and Bound tree
struct Node {
    int level;     // current item index
    int profit;    // current profit
    int weight;    // current weight
    float bound;   // upper bound of max profit possible
};

// Comparison for max-heap (priority queue)
struct Compare {
    bool operator()(Node a, Node b) {
        return a.bound < b.bound;
    }
};

// Function to calculate upper bound (maximum possible profit)
float bound(Node u, int n, int W, vector<Item> &arr) {
    if (u.weight >= W)
        return 0;

    float profit_bound = u.profit;
    int j = u.level + 1;
    int totweight = u.weight;

    // Add next items fully while possible
    while (j < n && totweight + arr[j].weight <= W) {
        totweight += arr[j].weight;
        profit_bound += arr[j].value;
        j++;
    }

    // If not possible to add fully, add fractionally
    if (j < n)
        profit_bound += (W - totweight) * ((float)arr[j].value / arr[j].weight);

    return profit_bound;
}

// Branch and Bound Knapsack
int knapsack(int W, vector<Item> &arr, int n) {
    // Sort items by value/weight ratio in descending order
    sort(arr.begin(), arr.end(), [](Item a, Item b) {
        return (float)a.value / a.weight > (float)b.value / b.weight;
    });

    queue<Node> Q;
    Node u, v;
    v.level = -1;
    v.profit = 0;
    v.weight = 0;
    v.bound = bound(v, n, W, arr);
    Q.push(v);

    int maxProfit = 0;

    while (!Q.empty()) {
        v = Q.front();
        Q.pop();

        if (v.level == n - 1)
            continue;

        // Next item (include case)
        u.level = v.level + 1;
        u.weight = v.weight + arr[u.level].weight;
        u.profit = v.profit + arr[u.level].value;

        if (u.weight <= W && u.profit > maxProfit)
            maxProfit = u.profit;

        u.bound = bound(u, n, W, arr);
        if (u.bound > maxProfit)
            Q.push(u);

        // Exclude case
        u.weight = v.weight;
        u.profit = v.profit;
        u.bound = bound(u, n, W, arr);
        if (u.bound > maxProfit)
            Q.push(u);
    }

    return maxProfit;
}

int main() {
    int n, W;
    cout << "Enter number of items: ";
    cin >> n;

    vector<Item> arr(n);
    cout << "Enter weight and value of each item:\n";
    for (int i = 0; i < n; i++)
        cin >> arr[i].weight >> arr[i].value;

    cout << "Enter knapsack capacity: ";
    cin >> W;

    int result = knapsack(W, arr, n);
    cout << "\nMaximum Profit = " << result << endl;

    return 0;
}
