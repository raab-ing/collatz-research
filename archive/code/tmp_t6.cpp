#include <cstdio>
#include <fstream>
#include <string>
using namespace std;
int main(int argc,char**argv){
    printf("t6 start\n");fflush(stdout);
    const char*fn=argc>1?argv[1]:"tmp_small.csv";
    ifstream in(fn);
    if(!in){printf("no file\n");return 1;}
    string line;int n=0;
    while(getline(in,line))n++;
    printf("read %d lines from %s\n",n,fn);fflush(stdout);
    return 0;
}
