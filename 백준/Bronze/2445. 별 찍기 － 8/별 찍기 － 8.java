import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        int N = Integer.parseInt(br.readLine());
        StringBuilder sb = new StringBuilder();
        int k = 2 * N;
        for(int i = 1; i <= N-1; i++){
            for(int j = 1; j <= i; j++){
                sb.append("*");
            }
            for(int j = 1; j <= k - 2*i; j++){
                sb.append(" ");
            }
            for(int j = 1; j <= i; j++){
                sb.append("*");
            }
            sb.append("\n");
        }
        for(int i = 1; i <= k; i++){
            sb.append("*");
        }
        sb.append("\n");

        for(int i = N-1; i >=1; i--){
            for(int j = 1; j <= i; j++){
                sb.append("*");
            }
            for(int j = 1; j <= k - 2*i; j++){
                sb.append(" ");
            }
            for(int j = 1; j <= i; j++){
                sb.append("*");
            }
            sb.append("\n");
        }
        
        System.out.println(sb);
    }
}
