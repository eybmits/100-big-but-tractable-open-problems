// Search for a set of at most k speeds in [1,M] covering the circle by
// open arcs ||vt|| < 1/q. Compile with -O3 -std=c++17. Inputs: q M k nodes.
// Only "exhausted" reports a complete bounded exclusion. "limit" is inconclusive.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
#include <string>
using namespace std;
using Z=int64_t;
struct Solver {
    int q,M;
    Z nodes=0,limit;
    vector<vector<int>> edges,col;
    vector<int> degree,hit,freecount,blocked,path;
    int live=0;
    bool build(){
        vector<vector<int>> raw;
        for(int v=1;v<=M;++v)for(int a=1;a<q*v;a+=q){
            vector<int> row;
            int b=q*v;
            for(int w=1;w<=M;++w){
                Z r=Z(a)*w%b;
                if(min(r,b-r)<v)row.push_back(w);
            }
            if(row.empty())return false;
            raw.push_back(std::move(row));
        }
        sort(raw.begin(),raw.end(),[](auto const&a,auto const&b){
            return a.size()!=b.size()?a.size()<b.size():a<b;
        });
        raw.erase(unique(raw.begin(),raw.end()),raw.end());
        col.resize(M+1);
        vector<vector<int>> index(M+1);
        vector<int> in(M+1,0);
        for(auto &row:raw){
            for(int j:row)in[j]=1;
            bool redundant=false;
            for(int j:row){
                for(int k:index[j]){
                    bool subset=true;
                    for(int i:edges[k])if(!in[i]){subset=false;break;}
                    if(subset){redundant=true;break;}
                }
                if(redundant)break;
            }
            for(int j:row)in[j]=0;
            if(redundant)continue;
            int j=*min_element(row.begin(),row.end(),[&](int a,int b){
                return index[a].size()<index[b].size();});
            index[j].push_back(live);
            for(int i:row)col[i].push_back(live);
            freecount.push_back(int(row.size()));
            edges.push_back(std::move(row)); ++live;
        }
        hit.assign(live,0); blocked.assign(M+1,0);
        degree.resize(M+1);
        for(int j=1;j<=M;++j)degree[j]=int(col[j].size());
        return true;
    }
    void add(int v){
        path.push_back(v);
        for(int i:col[v])if(++hit[i]==1){
            --live;
            for(int w:edges[i])--degree[w];
        }
    }
    void remove(int v){
        for(int i:col[v])if(--hit[i]==0){
            ++live;
            for(int w:edges[i])++degree[w];
        }
        path.pop_back();
    }
    void forbid(int v,int d){
        blocked[v]+=d;
        for(int i:col[v])freecount[i]-=d;
    }
    bool search(int left){
        if(!live)return true;
        if(!left || nodes>=limit)return false;
        ++nodes;
        int mx=0;
        for(int v=1;v<=M;++v)if(!blocked[v])mx=max(mx,degree[v]);
        if(Z(mx)*left<live)return false;
        int edge=-1,best=M+1;
        vector<int> used(M+1);
        int pack=0;
        for(int i=0;i<int(edges.size());++i) if(!hit[i]){
            int k=freecount[i];
            if(k==0)return false;
            if(k<best){best=k;edge=i;}
            if(k==1)break;
            bool disjoint=true;
            for(int v:edges[i])if(used[v]&&!blocked[v]){disjoint=false;break;}
            if(disjoint){
                if(++pack>left)return false;
                for(int v:edges[i])used[v]=1;
            }
        }
        assert(edge>=0);
        vector<int> candidates;
        for(int v:edges[edge])if(!blocked[v])candidates.push_back(v);
        sort(candidates.begin(),candidates.end(),[&](int a,int b){
            return degree[a]!=degree[b]?degree[a]>degree[b]:a<b;});
        // Each solution belongs to the branch of its first chosen candidate.
        int done=0;
        for(int v:candidates){
            if(nodes>=limit)break;
            add(v);
            if(search(left-1))return true;
            remove(v);
            forbid(v,1);++done;
        }
        for(int i=0;i<done;++i)forbid(candidates[i],-1);
        return false;
    }
};
int main(int argc,char**argv){
    if(argc!=5)return 2;
    Solver s;
    s.q=stoi(argv[1]);s.M=stoi(argv[2]);int k=stoi(argv[3]);s.limit=stoll(argv[4]);
    if(s.q<3||s.q>1000||s.M<1||s.M>1200||s.limit<=0||k<1||k>s.M)return 2;
    cout<<"q "<<s.q<<" M "<<s.M<<" k "<<k<<" cap "<<s.limit;
    bool found=s.build() && s.search(k);
    cout<<" rows "<<s.edges.size()<<" nodes "<<s.nodes<<" ";
    if(found){
        cout<<"COVER";
        for(int v:s.path)cout<<" "<<v;
    }else if(s.nodes>=s.limit)cout<<"limit";
    else cout<<"exhausted";
    cout<<endl;
}
