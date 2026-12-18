#include <cstdio>
#include <fstream>
#include <string>
#include <map>
using namespace std;
int main(){
    printf("t3 start\n");fflush(stdout);
    ifstream in("data/cst-harmonic-cesaro-table.csv");
    if(!in){printf("no file\n");return 1;}
    string line;
    int n=0;
    while(getline(in,line))n++;
    printf("read %d lines ok\n",n);fflush(stdout);
    map<pair<int,int>,double> mp;
    for(int i=0;i<69026;i++)mp[{i,i}]=i*1.5;
    printf("map fill ok %zu\n",mp.size());fflush(stdout);
    return 0;
}
