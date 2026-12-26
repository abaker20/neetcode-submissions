class Solution {
public:

    string encode(vector<string>& strs) {
        string output = "";
        for (const auto & str : strs){
            output += to_string(str.length()) + "#" + str;
        }
        return output;
    }

    vector<string> decode(string s) {
        int char_counter = 0;
        int i = 0;
        vector<string> outputs;
        while (i < s.length()){
            if (s[i] == '#'){
                outputs.push_back(s.substr(i+1, char_counter));
                i += 1 + char_counter;
                char_counter = 0;
            }
            else{
                char_counter *= 10;
                char_counter += (int)(s[i] - '0');
                ++i;
            }
        }
        return outputs;
    }
};
