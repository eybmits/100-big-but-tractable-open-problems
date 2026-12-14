// Explore strict q-speed covers by exact exchanges. Any reducible cover yields a
// q-1-speed counterexample. Test reduced fractions using only integer arithmetic.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <vector>
#include <numeric>
#include <random>
#include <string>
#include <unordered_set>
using namespace std;
using Z=int64_t;
struct Key {
    size_t operator()(vector<int>const&v) const {
        size_t h=19338513;
        for(int x:v)h= (h^x)*1099511628211ULL;
        return h;
    }
};
struct Row { vector<int> v; int index; };
struct Walk{
    int q,M,sz,cap,depth,displaced=0,minproj=100000;
    vector<vector<int>> rows;
    vector<vector<int>> cand;
    vector<Z> work;
    vector<int> rank,selected,vis;
    vector<vector<int>> uniq;
    vector<vector<vector<int>>> both;
    vector<vector<int>> queue;
    unordered_set<vector<int>,Key> seen;
    mt19937 gen;
    bool found=false; int processed=0;
    void print(string mode,vector<int> const&V){
        cout<<q<<" "<<M<<" "<<mode<<" "<<seen.size()<<" "<<processed<<" V";
        for(int v:V)cout<<" "<<v;
        cout<<endl;
    }
    void prepare(){
        vector<vector<int>> raw;
        for(int b=2;b<=2*M;++b){
            for(int a=1;a<=b/2;++a){
                if(gcd(a,b)>1) continue;
                vector<int> L;
                for(int v=1;v<=M;++v){
                    int r=Z(a)*v%b;
                    if(min(r,b-r)*q<b)L.push_back(v);
                }
                raw.push_back(std::move(L));
                if(b<=q)break;
            }
        }
        sort(raw.begin(),raw.end(),[](auto const&a,auto const&b){return a.size()!=b.size()?a.size()<b.size():a<b;});
        raw.erase(unique(raw.begin(),raw.end()),raw.end());
        vector<vector<int>> anchor(M+1);
        vector<char> in(M+1);
        for(auto &L:raw){
            if(L.empty())abort();
            for(auto v:L)in[v]=1;
            bool dominated=false;
            for(int v:L){
                for(int i:anchor[v]){
                    bool equal=true;
                    for(int w:rows[i])if(!in[w]){equal=false;break;}
                    if(equal){dominated=true; break;}
                }
                if(dominated)break;
            }
            if(!dominated){
                int j=*min_element(L.begin(),L.end(),[&](int a,int b){return anchor[a].size()<anchor[b].size();});
                anchor[j].push_back(rows.size());rows.push_back(std::move(L));
                for(int v:rows.back())in[v]=0;
            } else for(auto v:L)in[v]=0;
        }
        selected.assign(M+1,-1); vis.assign(M+1,0);
        uniq.resize(sz);
        both.resize(sz);for(auto &row:both)row.resize(sz);
        rank.assign(M+1,0);
    }
    void check(vector<int> V){
        if(found)return;
        sort(V.begin(),V.end());
        if(int(V.size())<q){
            found=true;print("COVER",V);return;
        }
        if(int(seen.size())>=cap||!seen.insert(V).second)return;
        int g=0; for(int v:V)g=gcd(g,v);
        int d=q;for(int v:V)d-=v/g<=q;
        int f=0;for(int v:V)if(v/g<=q)++f;
        int best=f;
        for(int r=2;r<=M/q+1;++r){
            int a=0;
            for(int v:V)if(gcd(v,r)==r&&v/r<=q)++a;
            best=max(best,a);
        }
        if(d>displaced){displaced=d;print("displace",V);}
        if(best<minproj){minproj=best;print("new",V);}
        queue.push_back(std::move(V));
    }
    bool has(int t,int w)const{return binary_search(rows[t].begin(),rows[t].end(),w);}
    void replace(vector<int>const &V,int i,int j,int a,int b){
        if(a&&selected[a]>=0&&selected[a]!=i&&selected[a]!=j)return;
        if(b&&selected[b]>=0&&selected[b]!=i&&selected[b]!=j)return;
        vector<int> W;
        for(int k=0;k<sz;++k)if(k!=i&&k!=j)W.push_back(V[k]);
        if(a)W.push_back(a);
        if(b&&b!=a)W.push_back(b);
        check(std::move(W));
    }
    void visit(vector<int> const &V){
        fill(selected.begin(),selected.end(),-1);
        for(int i=0;i<sz;++i){
            selected[V[i]]=i;uniq[i].clear();
            if(depth>1)for(int j=0;j<i;++j)both[j][i].clear();
        }
        for(int t=0;t<int(rows.size());++t){
            int i=-1,j=-1;
            for(int v:rows[t])if(selected[v]>=0){
                if(i<0)i=selected[v];else if(j<0)j=selected[v];else{j=-2;break;}
            }
            if(i<0)abort();
            if(j==-1)uniq[i].push_back(t);
            if(j>=0&&depth>1)both[i][j].push_back(t);
        }
        for(int i=0;i<sz;++i){
            if(uniq[i].empty()){
                replace(V,i,-1,0,0);if(found)return;
                continue;
            }
            for(int w:rows[uniq[i][0]])if(V[i]!=w){
                bool ok=true;
                for(int t:uniq[i])if(!has(t,w)){ok=false;break;}
                if(ok)replace(V,i,-1,w,0);
            }
        }
        if(depth<2)return;
        vector<pair<int,int>> pairs;
        for(int i=0;i<sz;++i)for(int j=i+1;j<sz;++j)pairs.push_back({i,j});
        shuffle(pairs.begin(),pairs.end(),gen);
        for(auto [i,j]:pairs){
            if(uniq[i].empty()||uniq[j].empty())continue;
            int t0=uniq[i].front();
            if(uniq[j].front()<t0)t0=uniq[j].front();
            if(!both[i][j].empty()&&both[i][j].front()<t0)t0=both[i][j].front();
            const vector<int> *collections[]={&uniq[i],&uniq[j],&both[i][j]};
            for(int a:rows[t0])if(selected[a]<0){
                vector<int> choices;
                bool first=true;
                for(auto C:collections){
                    for(int t:*C){
                        if(has(t,a))continue;
                        if(first){
                            first=false;
                            for(int b:rows[t])if(selected[b]<0)choices.push_back(b);
                        } else {
                            choices.erase(remove_if(choices.begin(),choices.end(),[&](int b){return !has(t,b);}),choices.end());
                        }
                        if(choices.empty())break;
                    }
                    if(!first&&choices.empty())break;
                }
                if(first){replace(V,i,j,a,0);if(found)return;continue;}
                for(int b:choices)replace(V,i,j,a,b);
            }
        }
    }
    bool solve(int mult){
        sz=q;prepare();gen.seed(12331*q);
        for(int g=1;g<=mult&&g*q<=M;++g){
            vector<int> init(sz);
            for(int i=1;i<=sz;++i)init[i-1]=i*g;
            check(init);
        }
        while(!queue.empty()&&!found&&int(seen.size())<cap){
            int id=gen()%queue.size();
            vector<int> V=std::move(queue[id]);
            if(id+1<int(queue.size()))queue[id]=std::move(queue.back());
            queue.pop_back();
            ++processed;visit(V);
        }
        cout<<q<<" "<<M<<" depth "<<depth<<" rows "<<rows.size()<<" seen "<<seen.size()<<" processed "<<processed<<" displacement "<<displaced<<" robust "<<q-minproj;
        cout<<(found?" COVER":queue.empty()?" exhausted":" limited")<<endl;
        return found;
    }
};
int main(int argc,char**argv){
    if(argc!=7)return 2;
    int L=atoi(argv[1]),H=atoi(argv[2]),C=atoi(argv[3]),depth=atoi(argv[4]),cap=atoi(argv[5]),mul=atoi(argv[6]);
    if(L<3||L>H||C<1||C*H>1400||depth<1||depth>2||cap<1||mul<1)return 2;
    for(int q=L;q<=H;++q){
        Walk w;w.q=q;w.M=q*C;w.cap=cap;w.depth=depth;
        if(w.solve(mul))break;
    }
}
