#include <cstdio>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>
#include <map>
using namespace std;
int main(){
    printf("start\n");fflush(stdout);
    ifstream in("data/cst-harmonic-cesaro-table.csv");
    if(!in){printf("file missing\n");return 1;}
    string line;getline(in,line);
    int n=0;
    map<pair<int,int>,pair<double,double>> tab;
    while(getline(in,line)){
        stringstream ss(line);string cell;vector<string> c;
        while(getline(ss,cell,','))c.push_back(cell);
        if(c.size()<6)continue;
        int u=stoi(c[0]),d=stoi(c[1]);
        tab[{u,d}]={stod(c[3]),stod(c[4])};
        n++;
    }
    printf("loaded %d\n",n);fflush(stdout);
    return 0;
}
