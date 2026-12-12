import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        int N = Integer.parseInt(br.readLine());
        StringBuilder sb = new StringBuilder();
        for(int i = 1; i <= N-1; i++){
            for(int j = N-i; j > 0; j--){
                sb.append(" ");
            }
            for(int j = 1; j <= 2*(i-1) + 1; j++){
                sb.append("*");
            }
            sb.append("\n");
        }
        for(int i = 1; i <= 2*(N-1) + 1; i++){
            sb.append("*");
        }
        sb.append("\n");

        for(int i = N-1; i >=1; i--){
            for(int j = N-i; j > 0; j--){
                sb.append(" ");
            }
            for(int j = 1; j <= 2*(i-1) + 1; j++){
                sb.append("*");
            }
            sb.append("\n");
        }
        System.out.println(sb);
    }
}
