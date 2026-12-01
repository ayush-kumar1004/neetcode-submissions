class Solution {
    public boolean isAnagram(String s, String t) {
        int n = s.length();
        if(s.length()<t.length()){
            return false;
        }
        int arr[] = new int[26];
        for(int i=0;i<n;i++){
            int val = s.charAt(i)-'a';
            arr[val]++;
        }
        for(int i=0;i<t.length();i++){
            int val = t.charAt(i)-'a';
            arr[val]--;
        }
        for(int i=0;i<arr.length;i++){
            if(arr[i]>0){
                return false;
            }
        }
        return true;

    }
}
