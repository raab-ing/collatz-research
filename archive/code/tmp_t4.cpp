#include <cstdio>
#include <map>
using namespace std;
int main(){
    printf("t4 start\n");fflush(stdout);
    map<pair<int,int>,double> mp;
    for(int i=0;i<69026;i++)mp[{i,i}]=i*1.5;
    printf("map ok %zu\n",mp.size());fflush(stdout);
    return 0;
}
