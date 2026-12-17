import java.io.*;
import java.util.*;

public class Main {
    static int[][] d = {
        {10,10,10,10},
        {1,1,1,1},
        {2,4,8,6},
        {3,9,7,1},
        {4,6,4,6},
        {5,5,5,5},
        {6,6,6,6},
        {7,9,3,1},
        {8,4,2,6},
        {9,1,9,1},
    };
    public static void main(String[] args) throws Exception {
        
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int T = Integer.parseInt(br.readLine());
        StringBuilder sb = new StringBuilder();
        for(int i = 0; i < T; i++){
            StringTokenizer st = new StringTokenizer(br.readLine());
            int a = Integer.parseInt(st.nextToken());
            int b = Integer.parseInt(st.nextToken());
            sb.append(d[a%10][(b-1) %4]).append("\n");
        }
        System.out.println(sb);
    }
}
//1 : 1
//2 : 2 4 8 6 
//3 : 3 9 7 1
//4 : 4 6 4
//5 : 5 
//6 : 6 
//7 : 7 9 3 1
//8 : 8 4 2 6 
//9 : 9 1 9