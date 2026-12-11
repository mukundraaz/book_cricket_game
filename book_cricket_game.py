sum=0
count=0
while(True):
  digit=int(input("enter the digit \n"))
  match(digit):
    case 0:
        print("u r out")
        print("u have scored ",sum,"runs")
        print("u played balls",count+1)
        break
    case 1:
        print("u scored ",digit)
        sum+=digit
        print("runs are",sum)
        count+=1
        print("balls faces",count)
    case 2:
        print("u scored ",digit)
        sum+=digit
        print("runs are",sum)
        count+=1
        print("balls faces",count)
    case 3:
        print("u scored ",digit)
        sum+=digit
        print("runs are",sum)
        count+=1
        print("balls faces",count)
            
    case 4:
        print("u scored ",digit)
        sum+=digit
        print("runs are",sum)
        count+=1
        print("balls faces",count)
                
    case 5:
        print("u scored ",digit)
        sum+=digit
        print("runs are",sum)
        count+=1
        print("balls faces",count)                    
    case 6:
        print("u scored ",digit)
        sum+=digit
        print("runs are",sum)
        count+=1
        print("balls faces",count)
    case _:
        print("u dotted the ball")
        print("runs are",sum)
        count+=1
        print("balls faces",count)
       
        
        
        
                        
    
