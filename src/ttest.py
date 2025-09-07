import math
import time

def conversion( val_1, val_2, name):
    if name == "gaussian":
        return math.exp(-(val_1-val_2)**2)
    elif name == "linear":
        return -abs(val_1-val_2)
    elif name == "sqrt-gaussian":
        return math.exp(-(math.sqrt(val_1)-math.sqrt(val_2))**2)
    elif name == "sqrt-linear":
        return -abs(math.sqrt(val_1)-math.sqrt(val_2))
    elif name == "inverse-log":
        abs_val = abs(math.sqrt(val_1) - math.sqrt(val_2))
        if(abs_val == 0):
            abs_val = 0.01
        return 0.1*math.log2(1/abs_val)
    elif name == "separate":
        abs_val = abs(math.sqrt(val_1) - math.sqrt(val_2))
        if(abs_val == 0):
            abs_val = 0.001
        return math.log2(1/abs_val)
    

if __name__ == '__main__':
    #
    print("hello")
    start_time = time.time()

    for i in range(1, 1000000):
        #conversion(i, i+2, "gaussian") #0.27 
       # conversion(i, i+2, "linear") #0.24
      
       #conversion(i, i+2, "sqrt-gaussian") #0.57
       #conversion(i, i+2, "inverse-log") #0.57
       
       #conversion(i, i+2, "separate") #0.58
        conversion(i, i+2, "sqrt-linear") #0.39
        

    elapsed_time = time.time() - start_time

    print(f"程序运行时间: {elapsed_time:.6f} 秒")