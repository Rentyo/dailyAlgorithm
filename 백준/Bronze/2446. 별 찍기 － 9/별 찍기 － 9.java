import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int N= Integer.parseInt(br.readLine());
        StringBuilder sb = new StringBuilder();
        for(int i = N; i >=2; i--){
            for(int j = N-i; j > 0; j--){
                sb.append(" ");
            }
            
            for(int j = 1; j <= 2*(i-1)+1; j++){
                sb.append("*");
            }
            sb.append("\n");
        }
        for(int j = N-1; j > 0; j--){
                sb.append(" ");
            }
            
        sb.append("*");
        sb.append("\n");
        for(int i = 2; i <= N; i++){
            for(int j = N-i; j > 0; j--){
                sb.append(" ");
            }
            
            for(int j = 1; j <= 2*(i-1)+1; j++){
                sb.append("*");
            }
            sb.append("\n");
        }

        
        System.out.println(sb);
    }
}
