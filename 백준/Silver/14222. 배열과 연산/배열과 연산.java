import java.io.*;
import java.util.*;

public class Main {
	public static void main(String[] args) throws IOException {
		BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
		StringTokenizer st = new StringTokenizer(br.readLine());
		int N = Integer.parseInt(st.nextToken());
		int K = Integer.parseInt(st.nextToken());
		int[] arr = new int[51];
		st = new StringTokenizer(br.readLine());
		for(int i = 0; i < N; i++){
			arr[Integer.parseInt(st.nextToken())]++;
		}
		
		for(int i = 1; i <= N; i++){
			if(arr[i] == 1) continue;
			else if(arr[i] ==0){
				System.out.println(0);
				return;
			}
			for(int j = i+1; j<= N; j++){
				if((j - i)%K == 0){
					arr[j]++;
					arr[i]--;
					if(arr[i] == 1) break;
				}
			}
		}
		
		for(int i = 1; i <= N; i++){
			if(arr[i] == 0){
				System.out.println(0);
				return;
			}
		}
		System.out.println(1);
		
	}
}
