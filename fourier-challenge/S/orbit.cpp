// C++17. Enumerate necklaces of positive gaps of total prime length p.
// t stores floor( 2^56 (sqrt(p)+1)/2 ); input roots.py output with this extra field.
#include <iostream>
#include <vector>
#include <cassert>
#include <cmath>
using namespace std;
using i64=int64_t;
using i128=__int128;
constexpr int M=48;
int p,k,g[M]={1},a[M];i64 t,R[M][M],I[M][M]; i64 count_all,count_ties,count_weak;
int qt[M]={},nt[M]={};
void check(){
    ++count_all;
    int x=0;
    for(int j=0;j<k;++j){a[j]=x;x+=g[j+1];}
    assert(x==p);
    for(int u=1;u<=k;++u){
        i64 r=0,s=0;
        for(int j=0;j<k;++j){r+=R[u][a[j]];s+=I[u][a[j]];}
        i64 top=t+2*k+1;
        if(i128(r)*r+i128(s)*s>i128(top)*top)return;
    }
    int v[M]={};
    for(int j=0;j<k;++j)for(int l=0;l<k;++l)++v[(a[j]+p-a[l])%p];
    if(equal(qt,qt+p,v)||equal(nt,nt+p,v)){++count_ties;return;}
    ++count_weak;
    if(count_weak<=10){
        cout<<"ambiguous or smaller:";
        for(int j=0;j<k;++j)cout<<" "<<a[j];
        cout<<endl;
    }
}
void gen(int j,int d,int sum){
    if(j>k){if(sum==p&&d==k)check();return;}
    int low=g[j-d];
    int hi=p-sum-(k-j)*g[1];
    if(j==k){low=max(low,p-sum);}
    for(int b=low;b<=hi&&b+sum+(k-j)*(j==1?b:g[1])<=p;++b){
        g[j]=b;gen(j+1,b==g[j-d]?d:j,sum+b);
    }
}
int main(){
    while(cin>>p>>t){
        assert(p<M&&p%4==1);k=(p-1)/2;
        for(int i=0;i<p;++i)cin>>R[1][i]>>I[1][i];
        for(int u=2;u<=k;++u)for(int i=0;i<p;++i){R[u][i]=R[1][i*u%p];I[u][i]=I[1][i*u%p];}
        bool square[M]={};
        for(int i=1;i<p;++i)square[i*i%p]=true;
        for(int i=0;i<p;++i){qt[i]=0;nt[i]=0;}
        for(int i=1;i<p;++i)for(int j=1;j<p;++j){
            if(square[i]&&square[j])++qt[(i+p-j)%p];
            if(!square[i]&&!square[j])++nt[(i+p-j)%p];
        }
        g[0]=1;g[1]=1;count_all=count_ties=count_weak=0;
        gen(1,1,0);
        i64 total=1;for(int j=1;j<=k;++j)total=total*(p+1-j)/j;
        cout<<"p="<<p<<" necklaces="<<count_all<<" expected="<<total/p<<" ties="<<count_ties<<" unresolved="<<count_weak<<endl;
        assert(count_all==total/p);
    }
}
