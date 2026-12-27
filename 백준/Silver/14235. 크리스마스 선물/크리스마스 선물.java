import java.io.*;
import java.util.*;

public class Main {
	public static void main(String[] args) throws IOException {
		BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
		PriorityQueue<Integer> pq = new PriorityQueue<>(
			(a, b) -> b-a
		);
		int N = Integer.parseInt(br.readLine());
		StringBuilder sb = new StringBuilder();
		for(int i = 0; i < N; i++){
			StringTokenizer st=  new StringTokenizer(br.readLine());
			int K = Integer.parseInt(st.nextToken());
			if(K == 0){
                int k = pq.size() > 0 ? pq.poll() : -1;
				sb.append(k).append("\n");
			}
			else{
				for(int j = 0; j < K; j++){
					pq.offer(Integer.parseInt(st.nextToken()));
				}
			}
		}
		System.out.println(sb);
	}
}
