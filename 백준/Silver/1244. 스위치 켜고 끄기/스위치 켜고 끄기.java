import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int N = Integer.parseInt(br.readLine());
        boolean[] arr = new boolean[N];
        StringTokenizer st = new StringTokenizer(br.readLine());
        for(int i = 0; i < N; i++){
            arr[i] = Integer.parseInt(st.nextToken()) == 1;
        }

        int K = Integer.parseInt(br.readLine());
        for(int i = 0; i < K; i++){
            st = new StringTokenizer(br.readLine());
            int s = Integer.parseInt(st.nextToken());
            int v = Integer.parseInt(st.nextToken());
            if(s == 1){
                for(int j = 0; j < N; j++){
                    if((j+1) % v == 0){
                        arr[j] = !arr[j];
                    }
                }
            }else{
                int up = v;
                int down = v-2;
                arr[v-1] = !arr[v-1];
                while(up <= N-1 && down >= 0){
                    if(arr[up] == arr[down]){
                        arr[up] = arr[down] = !arr[down];
                        up++;
                        down--;
                    }else{
                        break;
                    }
                }
            }
        }
        StringBuilder sb = new StringBuilder();
        for(int i = 1; i <= N; i++){
            sb.append(arr[i-1] ? 1 : 0).append(" ");
            if(i % 20 == 0){
                sb.append("\n");
            }
        }
        System.out.println(sb);
        
    }
}