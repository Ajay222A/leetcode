class Solution:
    def isValid(self, s: str) -> bool:
        dict={"(":")","[":"]","{":"}"}
        st=[]
        for c in range(0,len(s)):
            if s[c]=="(" or s[c]=="{" or s[c]=="[":
                st.append(s[c])
            elif not st:
                return False
            else:
                if st[-1]=="(" and s[c]==dict["("]:
                    st.pop()
                elif st[-1]=="[" and s[c]==dict["["]:
                    st.pop()
                elif st[-1]=="{" and s[c]==dict["{"]:
                    st.pop()
                else:
                    return False
        return len(st)==0