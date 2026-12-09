import java.util.*;
import java.io.*;
public class Main{
    public static void main(String[] args)throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int N = Integer.parseInt(br.readLine());
        StringBuilder sb = new StringBuilder();
        for(int i = 0; i< N; i++){
            for(int j = 1; j <= i; j++){
                sb.append(" ");
            }
            for(int j = N; j>= i+1; j--){
                sb.append("*");
            }
            sb.append("\n");
        }
        System.out.println(sb);
    }
}