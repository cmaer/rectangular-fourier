#define main old_main
#include "scan.cpp"
#undef main
int main(){
 mt19937 rng(12888);
 cout<<"n tests best b1 b2 adjacency_bit_masks\n";
 for(int n=10;n<=15;n++){
  int peak=-1,t=0; G w={};
  for(int i=0;i<55;i++){
   G g={};
   for(int j=0;j<n;j++)for(int h=0;h<j;h++)if(rng()%2)edge(g,j,h);
   auto [x,y]=score(g,n); ++t; int z=x*y;
   for(int it=0;it<1100;it++){
    G h=g;
    int num=1+(rng()%5==0)+(rng()%12==0);
    while(num--){int j=rng()%n,k=rng()%(n-1);if(k>=j)++k;edge(h,k,j);}
    auto [a,b]=score(h,n);++t;
    if(a*b>peak){peak=a*b;w=h;}
    if(a*b>=z||rng()%40==0){g=h;z=a*b;}
   }
  }
  auto [a,b]=score(w,n);cout<<n<<" "<<t<<" "<<peak<<" "<<a<<" "<<b;
  for(int i=0;i<n;i++)cout<<" "<<w[i];cout<<endl;
 }
}
