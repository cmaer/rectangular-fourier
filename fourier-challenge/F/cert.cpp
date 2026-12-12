// Exact group-ring Faddeev-LeVerrier. Input is produced by inputs.py.
// Compile with g++ -std=c++17 -O3 -ftrapv cert.cpp -o cert
#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>
#include <array>
#include <cmath>
using namespace std;
using I=long long; using W=__int128_t;
constexpr int P=70,M=10;
struct Poly {I c[P];};
using Set=vector<int>;
using Vec=vector<Poly>;
int p,m,n;
Vec polys(const Set& a,const Set& b){
    Poly f[M][M]={},g[M][M]={};
    Vec res(m+1,Poly{});
    for(int i=0;i<m;i++)f[i][i].c[0]=1;
    for(int k=1;k<=m;k++){
        for(int i=0;i<m;i++)for(int j=0;j<m;j++){
            auto q=g[i][j].c;
            fill(q,q+p,0LL);
            for(int l=0;l<m;l++){
                auto u=f[l][j].c;
                if(i==l){for(int t=0;t<p;t++)q[t]+=n*u[t];continue;}
                for(int y:b){
                    int d=((a[i]-a[l]+p)*y)%p;
                    for(int t=0;t<p-d;t++)q[t+d]+=u[t];
                    for(int t=p-d;t<p;t++)q[t+d-p]+=u[t];
                }
            }
        }
        for(int t=0;t<p;t++){
            I v=0;
            for(int i=0;i<m;i++)v+=g[i][i].c[t];
            assert(v%k==0);
            res[k].c[t]=v/k;
            for(int i=0;i<m;i++)for(int j=0;j<m;j++)
                f[i][j].c[t]=(i==j?v/k:0)-g[i][j].c[t];
        }
    }
    return res;
}
int main(){
    int na,nb;
    cout<<"p,m,n,j,row_orbits,col_orbits,comparisons,identities,unresolved,negative,min_nonidentity_ratio,row,col,h\n";
    while(cin>>p>>m>>n>>na>>nb){
        assert(p<P && m<M && m<n && (p<=23 || m<=4) && (n<=19 || m<=4));
        vector<Set> aa(na,Set(m)), bb(nb,Set(n));
        I cosines[P];
        for(int i=0;i<p;i++)cin>>cosines[i];
        for(auto& a:aa)for(auto& x:a)cin>>x;
        for(auto& b:bb)for(auto& x:b)cin>>x;
        assert(cin);
        Vec ref=polys(aa[0],bb[0]);
        W base[M]={};
        for(int k=2;k<=m;k++)for(int t=0;t<p;t++)base[k]+=W(ref[k].c[t])*cosines[t];
        long double best[M];fill(best,best+M,1.e90L);
        I eq[M]={},bad[M]={},unc[M]={}; Set wa[M],wb[M]; int wh[M]={};
        for(const auto& a:aa)for(const auto& b:bb){
            Vec v=polys(a,b);
            for(int h=1;h<=p/2;h++)for(int k=2;k<=m;k++){
                W dot=0;I err=0;
                for(int t=0;t<p;t++){
                    I c=v[k].c[t]-ref[k].c[h*t%p];
                    dot+=W(c)*cosines[h*t%p];err+=abs(c);
                }
                if(!err){eq[k]++;continue;}
                if(dot< -err)bad[k]++;
                else if(dot<=err)unc[k]++;
                long double z=1.L+(long double)dot/(long double)base[k];
                if(z<best[k]){best[k]=z;wa[k]=a;wb[k]=b;wh[k]=h;}
            }
        }
        for(int k=2;k<=m;k++){
            cout<<p<<','<<m<<','<<n<<','<<k<<','<<na<<','<<nb<<','<<I(na)*nb*(p/2)<<','<<eq[k]<<','<<unc[k]<<','<<bad[k]<<',';
            cout.precision(14);if(wh[k])cout<<best[k];cout<<',';
            for(int x:wa[k])cout<<x<<' ';
            cout<<',';for(int x:wb[k])cout<<x<<' ';cout<<','<<wh[k]<<endl;
        }
    }
}
