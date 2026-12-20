import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());
        int height = Integer.parseInt(st.nextToken());
        int width = Integer.parseInt(st.nextToken());

        int[][] map = new int[height][width];
        int[][] dist = new int[height][width];
        boolean[][] visit = new boolean[height][width];
        int[][] d = {
            {0, 1},
            {1, 0},
            {0, -1},
            {-1, 0},
        };
        int startRow = -1;
        int startCol = -1;
        for(int i = 0; i < map.length; i++){
            st = new StringTokenizer(br.readLine());
            for(int j = 0; j < map[i].length; j++){
                map[i][j] = Integer.parseInt(st.nextToken());
                if(map[i][j] == 2){
                    startRow = i;
                    startCol = j;
                }
            }
        }
        Queue<int[]> queue = new ArrayDeque<>();
        queue.offer(new int[]{startRow, startCol, 0});
        visit[startRow][startCol] = true;

        while(queue.size() > 0){
            int[] now = queue.poll();
            int nowRow = now[0];
            int nowCol = now[1];
            int nowDist = now[2];
            for(int i = 0; i < d.length; i++){
                int nextRow = nowRow + d[i][0];
                if(nextRow < 0 || nextRow >= height) continue;
                int nextCol = nowCol + d[i][1];
                if(nextCol < 0 || nextCol >= width) continue;
                if(visit[nextRow][nextCol] || map[nextRow][nextCol] == 0) continue;
                int nextDist = nowDist+1;
                queue.offer(new int[]{nextRow, nextCol, nextDist});
                dist[nextRow][nextCol] = nextDist;
                visit[nextRow][nextCol] = true;
            }
        }
        StringBuilder sb = new StringBuilder();
        for(int i = 0; i < dist.length; i++){
            for(int j = 0; j < dist[i].length; j++){
                sb.append( ((dist[i][j] == 0) && map[i][j] == 1) ? -1 : dist[i][j]).append(" ");
            }
            sb.append("\n");
        }
        System.out.println(sb);
    }
}



