#include <iostream>
using namespace std;

int main() {
    int N, A[100];

    cout << "Enter N: ";
    cin >> N;

    for (int i = 0; i < N; i++) {
        cin >> A[i];
    }

    int max = A[0];

    for (int i = 1; i < N; i++) {
        if (A[i] > max) {
            max = A[i];
        }
    }

    cout << "Maximum = " << max << endl;

    return 0;
}