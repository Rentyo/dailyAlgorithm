import java.io.*;
import java.util.*;

public class Main {
    static char[][] arr;
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int N = Integer.parseInt(br.readLine());
        arr = new char[N][N];
        for(int i = 0; i < N; i++){
            Arrays.fill(arr[i], '*');
        }

        dfs(0,0,N);

        StringBuilder sb = new StringBuilder();
        for(int i = 0; i < N; i++){
            for(int j = 0; j < N; j++){
                sb.append(arr[i][j]);
            }
            sb.append("\n");
        }
        System.out.print(sb);
    }
    public static void dfs(int startRow, int startCol, int length ){
        if(length == 1) return;
        int size = length / 3;
        int midRow = startRow + size;
        int midCol = startCol + size;

        for(int i = midRow; i < midRow + size; i++){
            for(int j = midCol; j < midCol + size; j++){
                arr[i][j] = ' ';
            }
        }
        dfs(startRow, startCol, size);
        dfs(startRow + size, startCol, size);
        dfs(startRow + size*2, startCol, size);
        dfs(startRow, startCol + size, size);
        dfs(startRow + size*2, startCol + size, size);
        dfs(startRow, startCol + size*2, size);
        dfs(startRow + size, startCol + size*2, size);
        dfs(startRow + size*2, startCol + size*2, size); 
    }
    
}
