import java.io.*;
import java.util.*;

public class Main {
	static int zeroCount;
	static int oneCount;
	public static void main(String[] args) throws IOException {
		BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
		int T = Integer.parseInt(br.readLine());
		int[][] fibo = new int[41][2];
		fibo[0][0] = 1;
		fibo[0][1] = 0;
		fibo[1][0] = 0;
		fibo[1][1] = 1;
		
		for(int i = 2; i <= 40; i++){
			fibo[i][0] = fibo[i-1][0] + fibo[i-2][0];
			fibo[i][1] = fibo[i-1][1] + fibo[i-2][1];
		}
		
		StringBuilder sb = new StringBuilder();
		for(int i = 1; i <= T; i++){
			int N = Integer.parseInt(br.readLine());
			sb.append(fibo[N][0]).append(" ").append(fibo[N][1]).append("\n");
		}
		System.out.println(sb);
		
	}
}
