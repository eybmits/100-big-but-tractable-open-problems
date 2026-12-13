// Find primes for which all allowed shifts up to an explicit cutoff fail.
// C++17. Compile with -O3. All pruning uses sufficient conditions only.
#include <algorithm>
#include <array>
#include <unordered_map>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using std::gcd;
using std::vector;
using u64 = std::uint64_t;
using u128 = __uint128_t;

#ifndef WHEEL
#define WHEEL 1
#endif
static_assert(WHEEL == 1 || WHEEL == 19 || WHEEL == 19*23);
constexpr int W = 24 * 5 * 7 * 11 * 13 * 17 * WHEEL;
constexpr int MAX_C = 255;
constexpr int BLOCK = 65536;
vector<int> primes;

void sieve_primes(int n) {
    vector<bool> seen(n + 1);
    for (int i = 2; i <= n; ++i) {
        if (seen[i]) continue;
        primes.push_back(i);
        if (i <= n / i)
            for (int j = i * i; j <= n; j += i) seen[j] = true;
    }
}

int inverse(int a, int modulus) {
    int b = modulus, x = 1, y = 0;
    while (b) {
        int q = a / b;
        a -= b * q; std::swap(a, b);
        x -= y * q; std::swap(x, y);
    }
    if (a != 1) throw std::logic_error("nonunit");
    return (x % modulus + modulus) % modulus;
}

// For m | x, the set of residues of divisors of m^2. The factors added
// here need not be prime. A partial factorization always gives a subset.
struct Products {
    int c, n = 1, m = 1;
    int values[MAX_C + 1]{};
    bool seen[MAX_C + 1]{};
    explicit Products(int shift) : c(shift) { seen[1] = true; values[0] = 1; }
    void add(int v) {
        m = m * v % c;
        int old = n;
        for (int i = 0; i < old; ++i) {
            int r = values[i];
            for (int j = 0; j < 2; ++j) {
                r = r * v % c;
                if (!seen[r]) { seen[r] = true; values[n++] = r; }
            }
        }
    }
    // A divisor d of m^2 with 4d = -1 mod c gives Type I.
    // If d = -m mod c, then d(x/m) = -x mod c gives Type II.
    bool works() const { return seen[(3*c-1)/4] || seen[c-m]; }
    // If we know the residue of x, add x/m as one more factor.
    bool with_x(int x) const {
        int b = x * inverse(m, c) % c;
        int target = (3*c-1)/4;
        for (int i = 0; i < n; ++i) {
            int v = values[i];
            for (int j = 0; j <= 2; ++j) {
                if (v == target || v == c-x) return true;
                v = v * b % c;
            }
        }
        return false;
    }
};

// For P = R mod W and shift c, x=(P+c)/4 is a multiple of
// gcd((R+c)/4, W/4). If c|W, x mod c is fixed as well.
struct Rule {
    int c;
    bool possible[MAX_C + 1]{};
    Rule(int R, int shift) : c(shift) {
        int x = (R + c) / 4;
        int h = gcd(x, W/4);
        if (gcd(h,c) != 1) throw std::logic_error("invalid base");
        Products base(c);
        for (int r : {2,3,5,7,11,13,17,19,23})
            while (h % r == 0) { base.add(r % c); h /= r; }
        auto succeeds = [&](const Products& d) {
            return d.works() || (W % c == 0 && d.with_x(x % c));
        };
        possible[1] = succeeds(base);
        if (possible[1]) return;
        // A further prime r outside W divides x if P = -c mod r.
        for (int u = 2; u < c; ++u) if (gcd(u,c) == 1) {
            Products d = base; d.add(u);
            possible[u] = succeeds(d);
        }
    }
};

// Composite filtering only. Passing base 2 never suffices for primality.
bool fermat(u64 p) {
    u64 y = 1, x = 2;
    for (u64 k = p-1; k; k >>= 1) {
        if (k & 1) y = u128(y) * x % p;
        x = u128(x) * x % p;
    }
    return y == 1;
}

bool prime_by_division(u64 p) {
    for (int r : primes) {
        if (u64(r)*r > p) return true;
        if (p % r == 0) return false;
    }
    throw std::logic_error("short prime table");
}

// Try all factors up to limit and the unfactored cofactor. All calculations
// are in residue rings, even when x^2 would overflow a machine word.
bool solves(u64 p, int c, int limit) {
    if (p % c == 0 || gcd(p, u64(c)) != 1) return false;
    u64 x = (p+c)/4;
    Products d(c);
    for (int r : primes) {
        if (r > limit || u64(r)*r > x) break;
        if (x % r == 0) {
            do { x /= r; d.add(r % c); } while (x % r == 0);
            if (d.works()) return true;
        }
    }
    if (x > 1) d.add(x % c);
    return d.works();
}

struct Strike { int r, first; };

// The rule uses only c, the known divisor h of x, and, when c|W,
// x mod c. Cache by these data. Map references remain valid on rehash.
const Rule* rule_for(int R, int c) {
    static std::unordered_map<u64, Rule> cache;
    int x = (R + c) / 4;
    int h = gcd(x, W/4);
    int known = W % c == 0 ? x % c : 0;
    u64 key = (u64(h) << 16) | (u64(c) << 8) | known;
    return &cache.try_emplace(key, R, c).first->second;
}

int main(int argc, char **argv) {
    if (argc != 5) {
        std::cerr << "usage: scan LOWER UPPER LAST_SHIFT SIEVE_LIMIT (inclusive bounds)\n";
        return 2;
    }
    u64 lo = std::stoull(argv[1]), hi = std::stoull(argv[2]);
    int cut = std::stoi(argv[3]), limit = std::stoi(argv[4]);
    if (lo <= u64(W) || hi < lo || hi > 20000000000000000ULL || cut < 7 ||
        cut > MAX_C || cut%4 != 3 || limit < 19 || limit > 100000)
        throw std::invalid_argument("out of range");
    int bound = std::max(limit+10,100);
    while (u64(bound)*bound <= hi) bound *= 2;
    sieve_primes(bound + 1024);
    if (u64(primes.back()) * primes.back() <= hi)
        throw std::logic_error("short prime table");
    auto start = std::chrono::steady_clock::now();
    std::array<unsigned char, BLOCK> free{};
    u64 bases = 0, after_sieve = 0, probables = 0, exact = 0, hits = 0;
    vector<const Rule*> rules;
    for (int R = 1; R < W; R += 24) {
        if (gcd(R,W) != 1) continue;
        rules.clear();
        bool skip = false;
        for (int c = 3; c <= cut; c += 4) {
            rules.push_back(rule_for(R,c));
            if (rules.back()->possible[1]) { skip = true; break; }
        }
        if (skip) continue;
        ++bases;
        const u64 low = (lo-R+W-1)/W, high = (hi-R)/W;
        if (high < low) continue;
        u64 first = low*W+R;
        vector<Strike> strikes;
        for (int r : primes) {
            if (r > limit) break;
            if (W%r == 0) continue;
            const int inv = inverse(W % r, r), rem = first % r;
            auto add = [&](int c) {
                int neg = (r - (rem + c) % r) % r;
                strikes.push_back({r,int(u64(neg) * inv % r)});
            };
            add(0);
            for (const Rule *rule : rules)
                if (rule->possible[r % rule->c]) add(rule->c);
        }
        for (u64 b = low; b <= high; b += BLOCK) {
            int len = std::min<u64>(BLOCK, high-b+1);
            std::fill_n(free.begin(),len,1);
            for (auto &st : strikes) {
                int k = st.first;
                for (; k < len; k += st.r) free[k] = 0;
                st.first = k - len;
            }
            auto it = free.data(), end = it+len;
            while ((it = static_cast<unsigned char*>(std::memchr(it,1,end-it))) != nullptr) {
                u64 p = (b + (it-free.data()))*W + R;
                ++it; ++after_sieve;
                if (!fermat(p)) continue;
                ++probables;
                bool success = false;
                for (int c = 3; c <= cut; c += 4)
                    if (solves(p,c,83)) { success = true; break; }
                if (success) continue;
                ++exact;
                for (int c = 3; c <= cut; c += 4)
                    if (solves(p,c,bound)) { success = true; break; }
                if (success || !prime_by_division(p)) continue;
                ++hits;
                int c = cut+4;
                while (c <= MAX_C && !solves(p,c,bound)) c += 4;
                std::cout << "p " << p << " first "
                          << (c > MAX_C ? ">255" : std::to_string(c)) << std::endl;
            }
        }
    }
    std::cout << "wheel " << W << "\ninterval " << lo << " " << hi << " cutoff " << cut
              << " sieve " << limit << "\nbases " << bases << " after_sieve " << after_sieve
              << " probable " << probables << " exact " << exact << " hits " << hits
              << "\nelapsed " << std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()
              << " seconds\n";
}
