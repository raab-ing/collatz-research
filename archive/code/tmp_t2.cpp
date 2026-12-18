#include <cstdio>
#include <sstream>
#include <string>
using namespace std;
int main(){
    printf("start\n");fflush(stdout);
    string line="2,0,1.1699250014,1.31131732,0.44705753,0.01354528";
    stringstream ss(line);
    string cell;
    int n=0;
    while(getline(ss,cell,','))n++;
    printf("cells %d\n",n);fflush(stdout);
    double x=stod(string("1.31131732"));
    printf("stod ok %.5f\n",x);fflush(stdout);
    return 0;
}
