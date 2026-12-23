import java.io.*;
import java.util.*;

public class Main {
	public static void main(String[] args) throws IOException {
		BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
		String s = br.readLine();
		int[] arr = new int['Z'-'A'+1];
		for(int i = 0; i < s.length(); i++){
			char c = s.charAt(i);
			if(c < 'a'){
				arr[c -'A']++;
			}else{
				arr[c -'a']++;
			}
		}
		int count = 0;
		int c = 0;
		int len = 1;
		for(int i = 0; i < arr.length; i++){
			if(count < arr[i]){
				count = arr[i];
				c = 'A' + i;
				len = 1;
			}else if(count == arr[i]){
				len++;
			}
		}
		if(len > 1){
			System.out.println("?");
		}else{
			System.out.println((char)c);
		}
	}
}
