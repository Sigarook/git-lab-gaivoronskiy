#include <iostream>
using namespace std;

int main() {
    int N, A[100];
    int count = 0;

    cout << "Enter N: ";
    cin >> N;

    for (int i = 0; i < N; i++) {
        cin >> A[i];

        if (A[i] > 0) {
            count++;
        }
    }

    cout << "Positive elements = " << count << endl;

    return 0;
}