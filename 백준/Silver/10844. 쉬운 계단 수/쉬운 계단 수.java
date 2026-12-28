import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int N = Integer.parseInt(br.readLine());
        long[][] arr = new long[N+1][11];
        for(int i = 1; i<= 9; i++){
            arr[1][i] = 1;
        }

        for(int i =2; i<= N; i++){
            arr[i][0] = arr[i-1][1] % 1_000_000_000;
            for(int j = 1; j <= 9; j++){
                arr[i][j] = (arr[i-1][j-1] + arr[i-1][j+1]) % 1_000_000_000;
            }
        }
        long sum = 0;
        for(int i = 0; i <= 9; i++){
            sum = (sum + arr[N][i]) % 1_000_000_000;
        }
        System.out.println(sum) ;
    }
}