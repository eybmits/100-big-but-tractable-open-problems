// An adaptive hitting-set search for a *strict* Lonely Runner counterexample.
// Build with c++ -std=c++17 -O3 walk.cpp -o walk
// Run ./walk q budget seed moves pool.txt. Pool contains distinct positive integers.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <utility>
#include <vector>
using namespace std;
using Z = int64_t;
struct Time { Z a,b; };
struct Row {
    vector<int> variables;
    int hits=0, parity=0, index=-1, weight=1;
};
struct Search {
    int q, n, N;
    vector<Z> speed;
    mt19937_64 rng;
    vector<Row> rows;
    vector<vector<int>> column;
    vector<int> selected, missing;
    vector<Z> gain, cost;
    vector<int> last;
    int checks=0;
    Search(int q0,int n0,Z seed,vector<Z> v) : q(q0),n(n0),N(int(v.size())),speed(std::move(v)),rng(seed),
        column(N),selected(N),gain(N),cost(N),last(N,-100) {}
    bool bad(Z v,Time t) const {
        Z r=(t.a*v)%t.b;
        return min(r,t.b-r)*q < t.b;
    }
    void include(int id){
        auto &r=rows[id];
        r.index=int(missing.size());
        missing.push_back(id);
        for(int i:r.variables) gain[i]+=r.weight;
    }
    void exclude(int id){
        auto &r=rows[id];
        int j=missing.back(); rows[j].index=r.index;
        missing[r.index]=j; missing.pop_back(); r.index=-1;
        for(int i:r.variables) gain[i]-=r.weight;
    }
    bool constraint(Time t){
        Row r;
        for(int i=0;i<N;++i) if(bad(speed[i],t)){
            r.variables.push_back(i);
            if(selected[i]) { ++r.hits; r.parity^=i; }
        }
        if(r.variables.empty()){
            cout<<"pool ruled out at "<<t.a<<"/"<<t.b<<endl;
            return false;
        }
        int id=int(rows.size());
        for(int i:r.variables)column[i].push_back(id);
        if(r.hits==1)cost[r.parity]+=r.weight;
        rows.push_back(std::move(r));
        if(!rows.back().hits)include(id);
        return true;
    }
    void flip(int i,int iter){
        selected[i]^=1;
        last[i]=iter;
        for(int id:column[i]){
            auto &r=rows[id];
            if(r.hits==0)exclude(id);
            if(r.hits==1)cost[r.parity]-=r.weight;
            r.parity^=i;
            r.hits+=selected[i]?1:-1;
            if(r.hits==1)cost[r.parity]+=r.weight;
            if(r.hits==0)include(id);
        }
    }
    void show(int iter,const char* status){
        cout<<status<<" "<<iter<<" rows "<<rows.size()<<" checks "<<checks<<" violations "<<missing.size()<<" V";
        for(int i=0;i<N;++i) if(selected[i])cout<<" "<<speed[i];
        cout<<endl;
    }
    // Visit every open arc's right endpoint. A missed point certifies failure.
    // Return true only if all the right endpoints are strictly covered.
    bool separate(int iter){
        ++checks;
        vector<Z> V;
        for(int i=0;i<N;++i) if(selected[i]) V.push_back(speed[i]);
        assert(int(V.size())==n);
        int gaps=0;
        for(Z v:V) for(Z a=1;a<q*v;a+=q){
            Time t{a,q*v};
            bool hit=false;
            for(Z u:V) if(bad(u,t)){hit=true;break;}
            if(hit) continue;
            if(!constraint(t)) { show(iter,"pool-failure"); exit(0); }
            if(++gaps>=120) return false;
        }
        if(gaps==0) { show(iter,"COVER");return true; }
        return false;
    }
    void run(int moves){
        // A missing divisor or missing congruence class immediately blocks a cover.
        for(int b=2;b<=2*q;++b)
            for(int a=1; a<=b/2 && (a==1 || b>q);++a)
                if(gcd(a,b)==1 && !constraint({a,b}))return;
        vector<int> permutation(N);
        iota(permutation.begin(),permutation.end(),0);

        for(int iter=1;iter<=moves;++iter){
            if(iter==1 || iter%5000==0){
                for(int i=0;i<N;++i)if(selected[i])flip(i,-100);
                if(iter==1){
                    for(int i=0;i<n;++i)flip(i,-100);
                } else {
                    shuffle(permutation.begin(),permutation.end(),rng);
                    for(int j=0;j<n;++j){
                        int idx=-1; Z score=-1;
                        for(int i:permutation) if(!selected[i]){
                            Z s=gain[i];
                            if(s>score){idx=i;score=s;}
                        }
                        flip(idx,-100);
                    }
                }
            }
            if(missing.empty()){
                if(separate(iter))return;
            }
            if(iter%9==0){
                for(int id:missing){
                    auto &r=rows[id];
                    ++r.weight;
                    for(int i:r.variables) ++gain[i];
                }
            }
            int id=missing[rng()%missing.size()];
            auto &choices=rows[id].variables;
            int pick=-1; Z maxg=-1;
            uint64_t ties=0;
            for(int i:choices){
                Z s=gain[i];
                if(iter-last[i]<3)s/=3;
                if(s>maxg){maxg=s;pick=i;ties=1;}
                else if(s==maxg && rng()%(++ties)==0) pick=i;
            }
            if(rng()%10==0)pick=choices[rng()%choices.size()];
            assert(!selected[pick]);
            flip(pick,iter);
            int drop=-1; Z minc=INT64_MAX;
            ties=0;
            bool perturb=rng()%40==0;
            for(int i=0;i<N;++i)if(selected[i] && i!=pick){
                Z s=perturb?0:cost[i];
                if(iter-last[i]<4)s+=maxg;
                if(s<minc){minc=s;drop=i;ties=1;}
                else if(s==minc && rng()%(++ties)==0) drop=i;
            }
            flip(drop,iter);
        }
        if(missing.empty() && separate(moves))return;
        show(moves,"no-cover-found");
    }
};
int main(int argc,char**argv){
    if(argc!=6)return 2;
    int q=stoi(argv[1]), n=stoi(argv[2]), moves=stoi(argv[4]);
    Z seed=stoll(argv[3]);
    vector<Z> v;
    ifstream in(argv[5]); Z x;
    while(in>>x)v.push_back(x);
    sort(v.begin(),v.end());
    v.erase(unique(v.begin(),v.end()),v.end());
    if(n<1||q<3||q>2000||n>int(v.size())||moves<1||moves>2000000
       ||v.front()<1||v.back()>1000000)return 2;
    cout<<"q "<<q<<" budget "<<n<<" seed "<<seed<<" pool "<<v.size()<<" max "<<v.back()<<endl;
    Search(q,n,seed,std::move(v)).run(moves);
}
