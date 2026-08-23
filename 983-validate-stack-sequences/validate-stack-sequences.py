class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        st=[]
        i,j=0,0
        st.append(pushed[i])
        while True:
            if st and st[-1]==popped[j]:
                st.pop()
                j+=1
            else:
                i+=1
                if i<len(pushed):
                    st.append(pushed[i])
                else:
                    break
        return len(st)==0