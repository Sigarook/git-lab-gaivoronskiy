#include <iostream>
using namespace std;

int main() {
    int N, A[100];
    int sum = 0;

    cout << "Enter N: ";
    cin >> N;

    for (int i = 0; i < N; i++) {
        cin >> A[i];
        sum += A[i];
    }

    cout << "Sum = " << sum << endl;

    return 0;
}