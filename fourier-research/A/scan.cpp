// g++ -std=c++17 -O3 -mpopcnt scan.cpp -o scan
// Normalization translates minima to zero. Fresh domains have at least one diameter above the pilot cutoff.
#include <algorithm>
#include <iostream>
#include <map>
#include <vector>
#include <cstdint>
using namespace std;
using mask_t=uint64_t;
struct Obs{int e=0,m=0;};
Obs overlap(mask_t a,mask_t b,int N){
    Obs o;
    a<<=N;
    for(int s=0;s<=2*N;s++){
        int t=__builtin_popcountll(a & (b<<s));
        o.m=max(o.m,t); o.e+=t*t*t;
    }
    return o;
}
struct Record{
    long long total=0,equal=0,fail=0; int margin=1<<30; mask_t a=0,b=0;
    void add(int z,mask_t x,mask_t y){
        total++; equal+=z==0; fail+=z<0;
        if(z<margin){margin=z; a=x; b=y;}
    }
};
int main(){
    cout<<"mode,d,count,equality,negative,min_margin,a_bits,b_bits\n";
    for(int ref=0;ref<=1;ref++){
        map<int,Record> stats;
        int N=ref?24:14; int pilot=ref?16:10;
        vector<pair<mask_t,int>> cache[26];
        for(mask_t a=1;a<(1ULL<<(N+1));a+=2){
            if(ref && (a>>(pilot+1))==0) continue;
            int n=__builtin_popcountll(a);
            int e=overlap(a,a,N).e;
            if(ref){
                mask_t b=0;
                for(auto c=a;c;c>>=1) b=b*2+(c&1);
                if(b>a) continue; // unordered pair
                auto res=overlap(a,b,N);
                int d=n-res.m;
                stats[d].add(2*e-2*res.e-12*d*d,a,b);
            }else{
                if(a>>(pilot+1)) for(auto [b,f]:cache[n]){
                    auto res=overlap(a,b,N);
                    int d=n-res.m;
                    stats[d].add(e+f-2*res.e-12*d*d,a,b);
                }
                cache[n].push_back({a,e});
            }
        }
        for(auto [d,x]:stats) cout<<(ref?"reflection":"pairs")<<','<<d<<','<<x.total<<','<<x.equal<<','<<x.fail<<','<<x.margin<<','<<x.a<<','<<x.b<<'\n';
    }
}
