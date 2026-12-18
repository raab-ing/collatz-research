#include <cstdio>
#include <fstream>
#include <string>
using namespace std;
int main(){
    printf("t5 start\n");fflush(stdout);
    ifstream in("data/cst-harmonic-cesaro-table.csv");
    if(!in){printf("no file\n");return 1;}
    string line;int n=0;long long bytes=0;
    while(getline(in,line)){n++;bytes+=line.size();}
    printf("read %d lines %lld bytes\n",n,bytes);fflush(stdout);
    return 0;
}
