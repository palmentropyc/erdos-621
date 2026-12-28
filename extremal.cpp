// Input: graphs in graph6 format, one per line (n <= 9). Prints the graphs with alpha_1 + tau_B >= floor(n^2/4), and EXCEEDS if the sum is larger.
// alpha_1 = largest independent set in the graph whose vertices are the edges, two of them joined if they lie in a common triangle; tau_B from the maximum cut.
#include <iostream>
#include <vector>
#include <map>
#include <array>
#include <algorithm>
#include <string>
using namespace std; typedef unsigned long long U;
int n; vector<pair<int,int>> E; vector<U> C; int best;
void mis(U P,int s){ if(s+__builtin_popcountll(P)<=best) return; if(!P){best=s;return;} // pick max degree vertex
 int bv=-1,bd=-1; for(U q=P;q;q&=q-1){int v=__builtin_ctzll(q),d=__builtin_popcountll(C[v]&P); if(d==0){ mis(P&~(1ULL<<v),s+1); return;} if(d>bd)bd=d,bv=v;}
 if(bd<=2){} mis(P&~(1ULL<<bv)&~C[bv],s+1); mis(P&~(1ULL<<bv),s);}
int main(){ string s; map<int,long> hist; while(getline(cin,s)){ if(s.empty())continue; n=s[0]-63; vector<vector<int>> id(n,vector<int>(n,-1)); E.clear(); int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=((s[1+k/6]-63)>>(5-k%6))&1;k++; if(b){id[i][j]=id[j][i]=E.size();E.push_back({i,j});}}
 int m=E.size(); int mc=0; for(int c=0;c<(1<<(n-1));c++){int t=0;for(auto&e:E)t+=((c>>e.first)^(c>>e.second))&1;mc=max(mc,t);} int tb=m-mc; int target=n*n/4;
 C.assign(m,0); vector<array<int,3>> T; for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++) if(id[a][b]>=0&&id[a][c]>=0&&id[b][c]>=0){int x=id[a][b],y=id[a][c],z=id[b][c];T.push_back({x,y,z});C[x]|=1ULL<<y|1ULL<<z;C[y]|=1ULL<<x|1ULL<<z;C[z]|=1ULL<<x|1ULL<<y;}
 best=target-tb-1; if(best<0)best=-1; int b0=best; mis(m==64?~0ULL:(1ULL<<m)-1,0); if(best>b0){ // sum==target or more
   if(best+tb>target) cout<<"EXCEEDS "<<s<<"\n"; vector<int> deg(n); for(auto&e:E)deg[e.first]++,deg[e.second]++; sort(deg.begin(),deg.end()); cout<<s<<" m="<<m<<" a="<<best<<" tb="<<tb<<" deg"; for(int d:deg)cout<<" "<<d; cout<<"\n";}
 }}
