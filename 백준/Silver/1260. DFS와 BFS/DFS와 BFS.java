import java.io.*;
import java.util.*;

public class Main {
	public static void main(String[] args) throws IOException {
		BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
		StringTokenizer st = new StringTokenizer(br.readLine());
		int N = Integer.parseInt(st.nextToken());
		int M = Integer.parseInt(st.nextToken());
		int V = Integer.parseInt(st.nextToken());
		List<Integer>[] edges = new ArrayList[N+1];
		for(int i = 0; i <= N; i++){
			edges[i] = new ArrayList<Integer>();
		}
		for(int i = 0; i < M; i++){
			st = new StringTokenizer(br.readLine());
			int a = Integer.parseInt(st.nextToken());
			int b = Integer.parseInt(st.nextToken());
			edges[a].add(b);
			edges[b].add(a);
		}
		for(int i = 0; i <= N; i++){
			Collections.sort(edges[i]);
		}
		StringBuilder sb = new StringBuilder();
		dfs(sb, V, edges, new boolean[N+1]);
		sb.append("\n");
		
		bfs(sb, V, edges, new boolean[N+1]);
		System.out.println(sb);
	}
	public static void dfs(StringBuilder sb, int now, List<Integer>[] edges, boolean[] visit){
		visit[now] = true;
		sb.append(now).append(" ");
		
		for(int i = 0; i < edges[now].size(); i++){
			int next = edges[now].get(i);
			if(visit[next]) continue;
			dfs(sb, next, edges, visit);
		}
		
	}
	public static void bfs(StringBuilder sb, int now, List<Integer>[] edges, boolean[] visit){
		Queue<Integer> queue = new ArrayDeque<>();
		sb.append(now).append(" ");
		queue.offer(now);
		visit[now] = true;
		
		while(queue.size() > 0){
			int num = queue.poll();
			
			for(int i = 0; i < edges[num].size(); i++){
				int next = edges[num].get(i);
				if(visit[next]) continue;
				sb.append(next).append(" ");
				queue.offer(next);
				visit[next] = true;
			}
		}
	}
	

}
