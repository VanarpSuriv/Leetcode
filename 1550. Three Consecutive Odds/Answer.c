int arraySign(int* nums, int numsSize) {
    int i;
    int product=1;
    for (i=0;i<numsSize;i++){
        if(nums[i]<0){
            product*=-1;
            
        }
        else if(nums[i]==0){
            product*=0;
            
        }
        else{
            product*=1;
            
        }
        
    } 
    return product;
}