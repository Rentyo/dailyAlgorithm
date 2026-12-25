import java.util.*;
import java.io.*;
public class Main{
public static void main(String[] args) throws IOException{
BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
    long N = Long.parseLong(br.readLine());
    int K = Integer.parseInt(br.readLine());
    N -= (N%100);
    for(int i=0; i <=99;i++){
    long a = N + i;
        if(a % K ==0){
if(i < 10){
System.out.println("0"+i);
}else{
System.out.println(i);
}
            break;
}
}
}
}