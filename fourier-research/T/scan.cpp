#include <bits/stdc++.h>
using namespace std;
constexpr int N=18;
using G=array<int,N>;
int lb(int x){return x&-x;}
int cnt(int x){return __builtin_popcount(x);}
int ix(int x){return __builtin_ctz(x);}
vector<int> basis[1<<N], keys, work;
void visit(int s,int next,const G &g,int& val){
 if(s){
   ++val;
   vector<int> col;
   for(int z=s;z;z-=lb(z))col.push_back(s^lb(z));
   while(!col.empty()){
     int x=col.back();auto &v=basis[x];
     if(v.empty()){v.swap(col);keys.push_back(x);val-=2;break;}
     work.clear();
     set_symmetric_difference(v.begin(),v.end(),col.begin(),col.end(),back_inserter(work),greater<int>());
     col.swap(work);
   }
 }
 while(next){int x=lb(next);next^=x;visit(s|x,next&g[ix(x)],g,val);}
}
int beta(G g,int n){
 int z=1; visit(0,(1<<n)-1,g,z);
 for(int i:keys)basis[i].clear();
 keys.clear();return z;
}
pair<int,int> score(G g,int n){
 int a=beta(g,n); 
 for(int i=0;i<n;i++)g[i]^=((1<<n)-1)^(1<<i);
 return {a,beta(g,n)};
}
struct record{long long c=0,eq=0;int best=-1;G w;set<pair<int,int>> pairs;};
record stats[3][N+1];
int values[N+1],blocks[N+1];
void logg(G g,int n,int k,int a=-1,int b=-1){
 auto [u,v]=score(g,n);
 if(a>=0)assert(a==u&&b==v);
 if(u<v)swap(u,v);
 auto &r=stats[k][n];
 ++r.c;
 if(u*v>r.best){r.best=u*v;r.w=g;r.pairs.clear();r.eq=0;}
 if(u*v==r.best){++r.eq;r.pairs.emplace(u,v);}
 if(u*v>values[n]&&r.eq==1&&r.best==u*v){
   cerr<<"counterexample "<<n<<" "<<u<<" "<<v<<" graph "; for(int i=0;i<n;i++)cerr<<g[i]<<" ";cerr<<endl;
 }
}
void extend(G g,int n,int target){
 for(int mask=0;mask<(1<<n);mask++){
   int d=cnt(mask); bool valid=true;
   G h=g; h[n]=mask;
   for(int i=0;i<n;i++){
     h[i]|=((mask>>i)&1)<<n;
     if(cnt(h[i])<d){valid=false;break;}
   }
   if(valid){logg(h,n+1,0);if(n+1<target)extend(h,n+1,target);}
 }
}
void edge(G& g,int i,int j){g[i]^=1<<j;g[j]^=1<<i;}
int main(int argc,char**argv){
 int target=argc==1?9:stoi(argv[1]);assert(target<=N);
 for(int n=2;n<=N;n++)for(int k=1;k<=n/2;k++){
   int z=k-1; for(int i=0;i<k;i++)z*=n/k+(i<n%k)-1;
   if(z>=values[n]){values[n]=z;blocks[n]=k;}
 }
 int n,a,b;
 while(cin>>n>>a>>b){
  G g={};for(int i=0;i<n;i++)cin>>g[i];
  logg(g,n,0,a,b);if(n==7)extend(g,7,target);
 }
 mt19937 rng(38599);
 for(int n=10;n<=N;n++){
  for(int it=0;it<5000;it++){
   G g={};int k=blocks[n];
   for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(i%k==j%k)edge(g,i,j);
   int edits=1+rng()%n;
   for(int z=0;z<edits;z++){int i=rng()%n,j=rng()%n;if(i!=j)edge(g,i,j);}
   logg(g,n,1);
   g={};int pct=25+rng()%26;
   for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(int(rng()%100)<pct)edge(g,i,j);
   logg(g,n,2);
  }
 }
 cout<<"sample n tests max conjecture attaining_max sorted_betti_pairs adjacency_bit_masks_of_first_maximizer\n";
 for(int k=0;k<3;k++)for(int n=2;n<=N;n++)if(stats[k][n].c){
  auto &r=stats[k][n];
  cout<<array<string,3>{"cover","edits","random"}[k]<<" "<<n<<" "<<r.c<<" "<<r.best<<" "<<values[n]<<" "<<r.eq<<" ";
  for(auto [x,y]:r.pairs)cout<<x<<","<<y<<"/";cout<<" ";
  for(int i=0;i<n;i++)cout<<r.w[i]<<" ";
  cout<<endl;
 }
 return 0;
}
