import java.io.*;
import java.util.*;

public class Main {
	public static void main(String[] args) throws IOException {
		BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
		int N = Integer.parseInt(br.readLine());
		double[] arr = new double[N];
		StringTokenizer st = new StringTokenizer(br.readLine());
		for(int i = 0; i < N; i++){
			arr[i] = Double.parseDouble(st.nextToken());
		}
		int max = 0;
		boolean[][] connect = new boolean[N][N];
		for(int i = 0; i < N; i++){
			for(int j = i+1; j< N; j++){
				double linear = (arr[i] - arr[j]) / (i-j);
				double b = arr[i] - linear * i;
				boolean check = true;
				for(int k = i+1; k < j; k++){
					double y = linear * k + b;
					if(y <= arr[k]){
						check = false;
						break;
					}
				}
				connect[i][j] = check;
				connect[j][i] = check;
			}
		}
		
		for(int i = 0; i < N; i++){
			int count = 0;
			for(int j = 0; j < N; j++){
				if(i == j) continue;
				if(connect[i][j]) count++;
			}
			max = Math.max(count, max);
		}
		System.out.println(max);
		
		
	}
}
