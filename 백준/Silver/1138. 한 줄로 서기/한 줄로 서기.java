import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int N = Integer.parseInt(br.readLine());
        int[] arr = new int[N];
        StringTokenizer st = new StringTokenizer(br.readLine());
        for(int i = 0; i < N; i++){
            arr[i] = Integer.parseInt(st.nextToken());
        }
        int[] result = new int[N];
        boolean[] visit = new boolean[N];
        recursive(arr,result,0,N,visit);

        StringBuilder sb = new StringBuilder();
        for(int i = 0; i < N; i++){
            sb.append(result[i] + 1).append(" ");
        }
        System.out.println(sb);
    }
    public static boolean recursive(int[] arr, int[] result, int index, int N, boolean[] visit){
        if(index == N) return true;

        for(int i = 0; i < N; i++){
            if(visit[i]) continue;
            int count = 0;
            for(int j = 0; j < index; j++){
                if(result[j] > i) count++;
            }
            if(count == arr[i]){
                visit[i] = true;
                result[index] = i;
                if(recursive(arr, result, index+1, N, visit)){
                    return true;
                }
                visit[i] = false;
            } 
        }
        return false;
    }
}



