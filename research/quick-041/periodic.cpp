#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
using namespace std;

// Vertices i and m+i are matched. The first layer is a cycle, and
// the second joins m+i to m+g(i), where g commutes with i -> i+d.
struct Search {
    int m, d, h;
    int g[32], adj[64][3], sigma[32], shift[32];
    int64_t total = 0, invalid = 0, pure = 0, c8 = 0, c16 = 0, c32 = 0;
    bool extends(int u, int start, uint64_t seen, int len, int limit) {
        for (int v : adj[u]) {
            if (v == start) {
                if (len >= 4 && (len & (len-1)) == 0) return true;
            } else if (len < limit && !(seen & (1ULL << v))) {
                if (extends(v, start, seen | (1ULL << v), len+1, limit)) return true;
            }
        }
        return false;
    }
    bool mixed(int limit) {
        // A mixed cycle crosses a matching edge. Translate and orient
        // it to start with r -> m+r for 0 <= r < d.
        for (int r = 0; r < d; ++r)
            if (extends(m+r, r, (1ULL << r) | (1ULL << (m+r)), 2, limit)) return true;
        return false;
    }
    void test() {
        ++total;
        int bits = 0;
        bool power = !(m & (m-1));
        for (int r=0; r<d; ++r) if (!(bits & (1<<r))) {
            int l=0, sum=0;
            for (int j=r; !(bits & (1<<j)); j=sigma[j]) {
                bits |= 1<<j;
                ++l;
                sum += shift[j];
            }
            int size = l * (h / gcd(h, sum));
            if (size < 3) { ++invalid; return; }
            if (!(size & (size-1))) power=true;
        }
        if (power) { ++pure; return; }
        for (int i=0; i<m; ++i) {
            int j = sigma[i%d] + d*((i/d + shift[i%d])%h);
            g[i] = j;
            adj[m+i][0] = m+j;
            adj[m+j][1] = m+i;
        }
        if (mixed(8)) { ++c8; return; }
        if (mixed(16)) { ++c16; return; }
        if (mixed(32)) { ++c32; return; }
        cerr << "Candidate m=" << m << " d=" << d << " g =";
        for (int i=0; i<m; ++i) cerr << ' ' << g[i];
        cerr << endl;
    }
    void enumerate(int r) {
        if (r == d) { test(); return; }
        for (shift[r]=0; shift[r]<h; ++shift[r]) enumerate(r+1);
    }
    void run(int size, int period) {
        m=size; d=period; h=m/d;
        for (int i=0; i<m; ++i) {
            adj[i][0]=(i+1)%m;
            adj[i][1]=(i+m-1)%m;
            adj[i][2]=i+m;
            adj[i+m][2]=i;
        }
        iota(sigma,sigma+d,0);
        do { enumerate(0); } while (next_permutation(sigma,sigma+d));
        cout << m << ' ' << d << ' ' << total << ' ' << invalid << ' ' << pure
             << ' ' << c8 << ' ' << c16 << ' ' << c32 << ' '
             << total-invalid-pure-c8-c16-c32 << endl;
    }
};
int main() {
    cout << "m d total invalid pure mixed4or8 mixed16 mixed32 survivors" << endl;
    for (int m=25; m<=31; ++m)
        for (int d=1; d<=6; ++d)
            if (m%d == 0) Search{}.run(m,d);
}
