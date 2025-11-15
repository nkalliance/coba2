#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector <int> A(n), B(n);

    string s1, s2;
    cin >> s1 >> s2;

    for(int i = 0; i < n; i++){
        A[i] = s1[i] - '0';
        B[i] = s2[i] - '0';
    }

    int press_count = 0;

    for(int i = 0; i < n - 1; i++){
        if(A[i] != B[i]) {
            A[i] = 1 - A[i];
            A[i+1] = 1 - A[i+1];
            press_count++;
        }
    }

    if(A == B) cout << press_count << endl;
    else cout << -1 << endl;

    return 0;
}
