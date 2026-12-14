// Test whether a pair can keep n ||n x|| ||n y|| >= 1/D on every scale.
// c++ -std=c++17 -O3 boxes.cpp -o boxes && ./boxes 20 43 60000000
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>

using U = unsigned long long;
using Wide = __uint128_t;
U D, depth, budget, visits, leaves, peak, maxw, counts[48], live[48], deepestX, deepestY;
bool paused;
U bound(U a, U n, U M) {
    U r = (n*(2*a+1)) & (2*M-1);
    return std::min(M, n + std::min(r, 2*M-r));
}
// Test the whole closed square. Both coordinates are symmetric about 1/2.
U cut(U x, U y, U M) {
    Wide right = Wide(4)*M*M;
    // The test below needs D*n^3 < 4*M^2. The estimate only selects trials.
    U nmax = 1+U(std::cbrt(double(right)/D));
    for (U n=1; n<=nmax; ++n) {
        U a = bound(x,n,M);
        U b = bound(y,n,M);
        if (Wide(D*n)*a*b < right) return n;
    }
    return 0;
}
void visit(U k, U x, U y) {
    if (paused || x>y) return;
    if (visits==budget) {paused=true; return;}
    visits++; counts[k]++;
    U n = cut(x, y, U(1)<<k);
    if (n) {maxw=std::max(n,maxw); return;}
    live[k]++;
    if(k>peak){peak=k;deepestX=x;deepestY=y;}
    if(k==depth){leaves++;return;}
    for(U i=0;i<2;i++) for(U j=0;j<2;j++) visit(k+1, 2*x+i, 2*y+j);
}
int main(int argc,char **argv){
    if(argc!=4) return 1;
    D=std::strtoull(argv[1],nullptr,10); depth=std::strtoull(argv[2],nullptr,10);
    budget=std::strtoull(argv[3],nullptr,10);
    // D*n*a*b fits in 128 bits. The low bits of n*(2*a+1) are exact modulo 2*M.
    if(!D || D>512 || !depth || depth>43 || !budget) return 2;
    visit(1,0,0);
    printf("D=%llu status=%s nodes=%llu peak=%llu location=(%llu,%llu) leaves=%llu max_witness=%llu\n",
           D,paused?"budget":leaves?"depth":"covered",visits,peak,deepestX,deepestY,leaves,maxw);
    for(U k=1;k<=depth && counts[k];++k) printf("%llu %llu %llu\n",k,counts[k],live[k]);
}
