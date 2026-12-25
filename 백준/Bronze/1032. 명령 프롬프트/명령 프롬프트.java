import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int N = Integer.parseInt(br.readLine());
        String[] arr = new String[N];
        StringBuilder sb = new StringBuilder();
        for(int i = 0; i < N; i++){
            arr[i] = br.readLine();
        }

        for(int i = 0; i < arr[0].length(); i++){
            char c = arr[0].charAt(i);
            boolean check = false;
            for(int j = 0; j < arr.length; j++){
                if(arr[j].charAt(i) != c){
                    check = true;
                    break;
                }
            }
            if(check){
               sb.append("?"); 
            }else{
                sb.append(c);
            }
        }
        System.out.println(sb);
        
    }
}