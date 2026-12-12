// C++17. fast orbit search 4x4, skips only the ordered interval pair.
// The exact sign test uses 24-term Leibniz sum of fixed-point roots.
#include <vector>
#include <tuple>
#include <array>
#include <iostream>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cassert>
using namespace std;
using i64=int64_t;
using i128=__int128;
using A=array<int,4>;
vector<A> reps(int p,bool first){
    vector<A> v;vector<int> inv(p);
    for(int x=1;x<p;++x) for(int y=1;y<p;++y) if(x*y%p==1)inv[x]=y;
    for(int a=1;a<=(first?1:p-3);++a) for(int b=a+1;b<p-1;++b) for(int c=b+1;c<p;++c){
        A vals={0,a,b,c};
        bool good=true;
        for(int y:vals)for(int z:vals)if(y!=z){
            int u=inv[(p+z-y)%p];
            if(!first) continue;
            A r=vals;for(int &x:r)x=(x+p-y)*u%p;
            sort(r.begin(),r.end()); if(r<vals)good=false;
        }
        if(!first)for(int y:vals)for(int u:{1,p-1}){
            A r=vals;for(int &x:r)x=(x+p-y)*u%p;
            sort(r.begin(),r.end());if(r<vals)good=false;
        }
        if(good)v.push_back(vals);
    }
    return v;
}
int main(){
    int p;
    while(cin>>p){
        vector<i64> re(3*p),im(3*p);
        for(int i=0;i<p;++i){
            cin>>re[i]>>im[i];
            re[i+p]=re[i+p+p]=re[i];im[i+p]=im[i+p+p]=im[i];
        }
        vector<A> R=reps(p,true),C=reps(p,false);
        i128 best=i128(1)<<124,base=0;A aBest{},bBest{};
        vector<int> x(p),y(p),z(p);
        for(auto a:R){
            for(int b=0;b<p;++b){x[b]=a[1]*b%p;y[b]=a[2]*b%p;z[b]=a[3]*b%p;}
            for(auto b:C){
                int u=b[1],v=b[2],w=b[3];
                int r=x[u],s=x[v],t=x[w],m=y[u],n=y[v],o=y[w],i=z[u],j=z[v],k=z[w];
                // det(ζ^{a_i b_j} - 1)_{1<=i,j<=3}; expand the 6 triple products, cancel common singletons
                #define COMPONENT(f) f[r+n+k]+f[s+o+i]+f[t+m+j]-f[t+n+i]-f[s+m+k]-f[r+o+j] \
                -f[r+n]-f[r+k]-f[n+k]-f[s+o]-f[s+i]-f[o+i]-f[t+m]-f[t+j]-f[m+j] \
                +f[t+n]+f[t+i]+f[n+i]+f[s+m]+f[s+k]+f[m+k]+f[r+o]+f[r+j]+f[o+j]
                i64 h=COMPONENT(re),l=COMPONENT(im);
                i128 q=i128(h)*h+i128(l)*l;
                if(a[3]==3&&b[3]==3){base=q; continue;}
                if(q<best){best=q;aBest=a;bBest=b;}
            }
        }
        // each det vector error <48 units, each rounded component <=24*2^56
        bool cert=(best-base>i128(2)*2*24*24*((i128(1)<<57)+1));
        cout<<p<<" "<<R.size()<<" "<<C.size()<<" "<<sqrt((double)best/(double)base);
        for(int x:aBest)cout<<" "<<x;
        for(int x:bBest)cout<<" "<<x;
        cout<<" "<<cert<<endl;
    }
}
