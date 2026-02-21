#include<stdio.h>
typedef struct{
	char element[30] = 0 ;
	int length=0;
}set;

  void Delet(set *A,n){
  	for(int i=n;i< A.length;i++)
  		A.element[n]=A.element[n+1];
	   //n+1最后取到了 A.length 为空 
	  return 0;
  }

  int Check(char N, set A){
  	 
  	  for(int i=0;i<A.length ;i++){
  	  	if(N==A.element[i])  
  	  	 return i;  //去重复 
		}
		return 0;   //正常 
  }
   
  void Build (set *A) {
  	char N;printf("请输入")
  	while(scanf("%s",&N)!=EOF)
	  if(N>='a'&&N<='z'&&!Check(N,A)){
	  A.element[A.length++]=N;
	  }
	  
  	return 0;
  }//N作为中间值通过检查 
     
   set Union (set A,set B){
   	for (int i =0;i<B.length;i++){
   		if (!Check(B.element[i],set A))
   			 A.element[A.length++]=B.element[i];   
	   }
	   return A;
   	 } //并集 
   	
    
    set difference (set *A,set *B){
    	set C =set A ; 
    	for(int i=0;i<B.length;i++){
    		int n=Check(B.element[i],set C);
    	   if(n) 	Delet(set C,n);  
		}
		return C;
	}//差集 

    set inter (set *A,set *B) {	
       set C;
	for(int i=0;i<B.length;i++){
    	int n=Check(B.element[i],set A);
    	if(n) set C.element[C.length++] =n;
	}   return C;}//交集 

    set Complementary (set *A) {
    	set U; set D; 
		U.element[23]={97,98,99,100,101,102,103,104,105,105,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122};
        set D = difference (set *U,set *A)
    	retuen D;
	}//补集 


void showMenu() {
   
    printf("1. 构造集合A\n");
    printf("2. 构造集合B\n");
    printf("3. 求并集 (A ∪ B)\n");
    printf("4. 求交集 (A ∩ B)\n");
    printf("5. 求差集 (A - B)\n");
    printf("6. 求补集 (A的补集和B的补集)\n");
    printf("7. 退出程序\n");
  
    printf("请输入操作编号(1-7)：");
}

int main(){
	set A, B, result;
	
	
	return 0;
} 
  

