import java.io.*;
import java.util.*;

public class Main {
	public static void main(String[] args) throws IOException {
		BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
		StringBuilder sb = new StringBuilder();
		int N = Integer.parseInt(br.readLine());
		int M = Integer.parseInt(br.readLine());
		int sum = 0;
		int a = 1;
		while(M != 0){
			sb.append(N * (M%10) ).append("\n");
			sum +=  N * (M % 10) * a;
			M/=10;
			a*=10;
		}
		sb.append(sum);
		System.out.println(sb);
	}
}
