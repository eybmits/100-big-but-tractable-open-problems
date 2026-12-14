// Strict-cover search in pools of initial segments, e.g. the odd coefficients
// of each power of two, or the (b,6)=1 coefficients of each 2^a 3^b.
// c++ -O3 -std=c++17 tower.cpp -o tower
// tower qlo qhi multiplier primes node_limit [modulus] [order] [budget_slack]
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <cmath>
#include <iostream>
#include <map>
#include <vector>
#include <set>
#include <random>
#include <string>
#include <numeric>
using namespace std;
using Z=int64_t;
struct Term {int j,r; bool operator<(const Term &o)const{return j!=o.j?j<o.j:r<o.r;}};
using Clause=vector<Term>;
struct Instance {
    int q,M,budget,P,m,order,n;
    Z limit,nodes=0,probes=0;
    vector<vector<int>> group;
    vector<Term> term;
    vector<int> lo,hi,prices;
    vector<Clause> rows;
    set<Clause> seen;
    mt19937 gen;
    Instance(int Q,int C,int p,int mod,int ord,Z cap,int extra):q(Q),M(Q*C),budget(Q+extra),P(p),m(mod),order(ord),limit(cap),gen(Q){
        // P=1 leaves only residue classes. For P>1 strip the P-smooth part.
        map<pair<int,int>,vector<int>> by;
        for(int i=1;i<=M;++i){
            int b=i;while(gcd(b,P)>1)b/=gcd(b,P);
            by[{i/b,b%m}].push_back(i);
        }
        term.resize(M+1);
        for(auto &[key,G]:by){
            if(order>0){
                auto score=[&](int i){ return abs(i-order*q); };
                stable_sort(G.begin(),G.end(),[&](int a,int b){return score(a)<score(b);});
            } else if(order==-1) reverse(G.begin(),G.end());
            else if(order==-2) shuffle(G.begin(),G.end(),gen);
            int k=int(group.size());
            if((int)G.size()>budget)G.resize(budget);
            for(int i=0;i<int(G.size());++i)term[G[i]]={k,i+1};
            hi.push_back(int(G.size()));
            group.push_back(std::move(G));
        }
        n=int(group.size()); lo.assign(n,0);prices.assign(n,0);
    }
    bool bad(Z a,Z b,Z v)const{
        Z x=a*v%b;
        return min(x,b-x)*q<b;
    }
    Clause constraint(Z a,Z b) const {
        Clause row;
        for(int j=0;j<n;++j) for(int r=0;r<int(group[j].size());++r)
            if(bad(a,b,group[j][r])){row.push_back({j,r+1});break;}
        return row;
    }
    void add(Clause &&c){
        if(!seen.insert(c).second)return;
        rows.push_back(std::move(c));
    }
    void prepare(){
        for(int b=q;b>=2;--b)add(constraint(1,b));
        for(int v:{q,2*q,q/2,max(q-1,1)})
            for(int a=0;a<v;++a)if(gcd(v,a)==1)
                add(constraint(Z(q)*a+1,Z(q)*v));
        stable_sort(rows.begin(),rows.end(),[](auto const &a,auto const &b){return a.size()<b.size();});
    }
    // A separating point is a right endpoint of an arc covered by the chosen speeds.
    // Test by skipping straight from one active arc's interior to its right endpoint.
    bool separate(){
        ++probes;
        vector<int> V;
        for(int j=0;j<n;++j)V.insert(V.end(),group[j].begin(),group[j].begin()+lo[j]);
        if(V.empty()){add(constraint(1,q));return false;}
        sort(V.begin(),V.end());
        Z a=0,b=1;
        while(2*a<=b){
            bool hit=false;
            for(Z u:V){
                Z r=a*u%b;
                if(min(r,b-r)*q>=b)continue;
                a=((a*u+b/2)/b)*q+1;b=q*u;hit=true;break;
            }
            if(!hit){
                add(constraint(a,b));
                return false;
            }
        }
        return true;
    }
    bool dfs(int amount){
        if(nodes>=limit)return false;
        ++nodes;
        while(true){
            prices=lo;
            int dual=0; double top=1e50;
            Clause best;
            for(auto &c:rows){
                bool ok=false;
                int available=0,mincost=budget+1,charge=budget+1;
                double key=0;
                for(auto [j,r]:c){
                    if(r<=lo[j]){ok=true;break;}
                    if(r>hi[j]||r-lo[j]>amount)continue;
                    ++available;
                    mincost=min(mincost,r-lo[j]);
                    charge=min(charge,r-prices[j]);
                    key+=1./(1.+r-lo[j]);
                }
                if(ok)continue;
                if(!available)return false;
                if(charge>0){
                    dual+=charge;if(dual>amount)return false;
                    for(auto [j,r]:c)if(r<=hi[j]&&r-lo[j]<=amount) prices[j]+=charge;
                }
                double weight=available==1?-1e6-mincost:key*(available+1);
                if(weight<top){
                    top=weight; best.clear();
                    for(auto z:c)if(z.r<=hi[z.j]&&z.r-lo[z.j]<=amount)best.push_back(z);
                }
            }
            if(best.empty()){
                if(separate())return true;
                continue;
            }
            sort(best.begin(),best.end(),[&](auto x,auto y){return x.r-lo[x.j]<y.r-lo[y.j];});
            Clause old;
            for(auto [j,r]:best){
                int before=lo[j];lo[j]=r;
                if(dfs(amount-r+before))return true;
                lo[j]=before;
                if(nodes>=limit)break;
                old.push_back({j,hi[j]});hi[j]=r-1;
            }
            for(auto [j,r]:old)hi[j]=r;
            return false;
        }
    }
    bool run(){
        prepare();
        bool found=dfs(budget);
        cout<<q<<" "<<M<<" "<<P<<" "<<m<<" "<<order<<" "<<budget<<" levels "<<n<<" rows "<<rows.size()<<" probes "<<probes<<" nodes "<<nodes;
        if(found){
            cout<<" COVER";for(int j=0;j<n;++j)for(int r=0;r<lo[j];++r)cout<<" "<<group[j][r];
        } else cout<<(nodes>=limit?" limited":" exhausted");
        cout<<endl;
        return found;
    }
};
int main(int argc,char **argv){
    if(argc<6||argc>9)return 2;
    int L=atoi(argv[1]),H=atoi(argv[2]),C=atoi(argv[3]),P=atoi(argv[4]);
    Z cap=stoll(argv[5]);int m=argc>=7?atoi(argv[6]):1;
    int order=argc>=8?atoi(argv[7]):0,extra=argc>=9?atoi(argv[8]):-1;
    if(L<3||L>H||C<=0||Z(C)*H>300000||P<=0||m<=0||cap<=0||L+extra<1||order>100)return 2;
    for(int q=L;q<=H;++q)if(Instance(q,C,P,m,order,cap,extra).run()&&extra<0)break;
}
