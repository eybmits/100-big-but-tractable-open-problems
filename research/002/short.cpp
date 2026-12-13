#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
using ll=long long;
int main(int argc,char**argv){
 ll B=(argc==2)?atoll(argv[1]):100000000;
 vector<unsigned char> mark(B/4+1);
 for(ll r=1; 2*r*(r-1)<=B; r++){
   for(ll n=max(r,2ll);n*(2*r-1)-r<=B;n++){
     ll s=n+r, m=n*r;
     for(ll d=2;d<=5;d++){
       ll p=m*d-s;
       if (p>B)break;
       if ((p&3)!=1)continue;
       unsigned char bit=(d%4==0?1:0) | (n%4==0||r%4==0?2:0) | (d%4==3&&(n%4==3||r%4==3)?4:0);
       if (!bit)continue;
       for(ll i=p/4;i<=B/4;i+=m)mark[i]|=bit;
     }
   }
 }
 int cnt[8]{}, squares=0;
 for(ll i=1;i<=(B-1)/4;i++){
    ll p=4*i+1;
    ll y=ll(sqrt(p));
    if(y*y==p){if(mark[i])printf("wrong square %lld\n",p);squares++;continue;}
    cnt[mark[i]]++;
    if(mark[i]!=7&&mark[i]!=5&&mark[i]!=6)printf("only %d %lld\n",mark[i],p);
 }
 printf("B=%lld squares=%d\n",B,squares);
 for(int j=0;j<8;j++)printf("%d %d\n",j,cnt[j]);
}
