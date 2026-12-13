// Optional discovery search. For k=0,3,7,...,31 the intended prime forms
// are (a + k + M t) / gcd(a + k, M). Print t with no divisor up to 8000.
#include <cstdint>
#include <numeric>
#include <vector>
#include <array>
#include <algorithm>
#include <iostream>
#include <cstdlib>
using i64 = int64_t;
struct Strike {int q, j;};
int main(int argc,char **argv){
 if(argc!=3)return 1;
 const i64 a=118429949021669LL, M=144403552893600LL;
 i64 L=std::atoll(argv[1]),U=std::atoll(argv[2]);
 std::vector<Strike> strikes;
 const int Q=8000,B=65536;
 std::vector<bool> composite(Q+1);
 for(int q=2;q<=Q;++q)if(!composite[q]){
  for(int j=q*q;j<=Q;j+=q)composite[j]=true;
  for(int c:{0,3,7,11,15,19,23,27,31}){
   i64 h=std::gcd(a+c,M), v=(a+c)/h%q, w=M/h%q;
   if(!w)continue;
   i64 e=q-2,k=w, z=(v+w*(L%q))%q;
   while(e){if(e&1)z=z*k%q;k=k*k%q; e>>=1;}
   strikes.push_back({q,int((q-z)%q)});
  }
 }
 std::array<unsigned char,B> ban;
 for(i64 t=L;t<U;t+=B){
  ban.fill(0);
  for(auto &s:strikes){
   int j=s.j;
   for(;j<B;j+=s.q)ban[j]=1;
   s.j=j-B;
  }
  for(int i=0;i<B&&t+i<U;++i)if(!ban[i])std::cout<<t+i<<'\n';
 }
}
