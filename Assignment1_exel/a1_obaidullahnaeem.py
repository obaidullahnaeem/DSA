#===================================
#===================================
# Name   : Obaidullah Naeem 
# Roll no: 281147487
# Section: 
# Date   : 
#===================================
#===================================

class Spreadsheet:
    def __init__(self):
        '''
        Predefined member variables. 
        
        WARNING:DO NOT MODIFY THE FOLLOWING VARIABLES
        '''
        self.sheet = None   # 2D array of values
        self.rows = 0       
        self.cols = 0
        self.cursor=[0,0]   # cursor's current position
        self.selction = [None, None, None, None]### store the position for select function, later used to run loop 
    ###             startrow, startcol, endrow, endcol
        #======================
        # Insert your Member
        #   variables here (if any):
        self.undodata=[]    ### data is stored like [(val,row,col), next]
        self.redodata=[]
        #----------------------
        
        
        #======================
## Note that if you run any other command before creating a new sheet then it should display an error.        
#======================
    def CreateSheet(self, rows, cols):
        self.rows=rows
        self.cols=cols
        self.sheet=[] 
        for r in range(self.rows):
            self.sheet.append([])    ### num of rows added
            for c in range(self.cols):
                self.sheet[r].append(None)   ### har index par none add kar
        '''
        Creates a new 2 dimensional array assigned
          to the self.sheet member variable.                 done
        Initialize the 2D array with 'None' type.            done
 
        Parameters:                                          done
            rows --> total number of rows in this spreadsheet
            cols --> total number of cols in this spreadsheet
        
        Return value:
            None
        ''' 
##    raise NotImplementedError
#======================
#======================
    def Goto(self, row, col):
        row=row-1
        col=col-1
        if row<0 or row>=self.rows or col<0 or col>=self.cols: ## boundry sa bahir nai honi chaya
            print("Out of bounds")
            return 
        else : 
            self.cursor=[row,col]   ## cursor ki position set 
        '''
        Moves the cursor to the location indicated by the         done
          row and col parameters
       
        Parameters:
            row --> row number to move to                         done
            col --> column number to move to                      done
        
        Return value:
            None
        '''
        
    ##    raise NotImplementedError
#======================

#======================        
    def Insert(self, val):  
        print("Calling Insert function")
        self.sheet[self.cursor[0]][ self.cursor[1]]=val  ## value is added
        self.undodata.append((self.cursor[0], self.cursor[1], val))  ## store the operation
        '''
        Inserts value at the position indicated by the cursor.     done
 
        Parameters:
            val --> value to be inserted at the cursor location     done
        
        Return value:
            None
        '''
        
    ###    raise NotImplementedError
#======================

#======================        
    def Delete(self):
        print("Calling delete function")
        self.undodata.append((self.cursor[0], self.cursor[1], self.sheet[self.cursor[0]][self.cursor[1]]))  ## store the operation
        self.sheet[self.cursor[0]][self.cursor[1]]= None    ### change the value to none
        '''
        Deletes a value from the position indicated by the cursor.    done
 
        Parameters:
            None
        
        Return value:
            None
        '''

        ### raise NotImplementedError
#======================

#======================    
    def ReadVal(self):
        return self.sheet[self.cursor[0]][ self.cursor[1]]   ### read the value on sheet at cursor position
        '''
        Prints the value from the position indicated by the cursor.    done
 
        Parameters:
            None
        
        Return value:
            value stored at the cursor location 

        ''' 
        ### raise NotImplementedError
#======================

#======================    
    def Select(self,row, col): 
            print("Calling Select function, enter the end row and column till you wanna select") 
            print("cursor position= ", self.cursor)
            row=row-1
            col=col-1
            self.selction[0]=self.cursor[0]   ## starting row position
            self.selction[1]=self.cursor[1]   ## starting col position
            if row<0 or row>=self.rows or col<0 or col>=self.cols: ## boundry sa bahir nai honi chaya
                print("Out of bounds")
                return
            self.selction[2]=row              ## ending row of position
            self.selction[3]=col              ## ending col of position
    '''
        Selects values between the position indicated in arguments with row and col and the position indicated by the cursor
                                                                       done
        Parameters:                                                    done
            row --> Row number to be selected 
            col --> Column number to be selected
        
        Return value:
            None
        '''

        ### raise NotImplementedError
#======================

#======================        
    def GetSelection(self):
        print("1:initial row, 2:initial col, 3:ending row, 4:ending col")
        return tuple(self.selction)  ## selection contains position of selected values
        '''
        Returns a tuple with current selecion cooridnates
        Parameters:
            None
        
        Return value:
            Returns a tuple with row and column of the selection:
                position 1 of the tuple indicates the stating row of the selection
                position 2 of the tuple indicates the stating col of the selection
                position 3 of the tuple indicates the ending row of the selection
                position 4 of the tuple indicates the ending col of the selection
            
            Example: (1,1,3,4)
        '''
        
        ### raise NotImplementedError
#======================

#======================        
    def Sum(self,row,col):
        row=row-1
        col=col-1
        self.undodata.append((self.sheet[row][col], row, col))  ## last operation is stored
        ##  stored in tuple like (value, row, col)  
        total=0
        for r in range(self.selction[0], self.selction[2]+1):   ## loop for rows
            for c in range(self.selction[1], self.selction[3]+1):  ## loop for columns
                if self.sheet[r][c] is not None:  
                    total+=self.sheet[r][c]    ### add the values of positions
        self.sheet[row][col]=total 
        
        '''
        Stores the sum of the values in the current selection at the position indicated in arguments  done
        Parameters:                                                                                   done
            row --> Row number to store the sum 
            col --> Column number to store the sum
        
        Return value:
            None
        '''
        
        ###  raise NotImplementedError
#======================

#======================    
    def Mul(self,row,col):
        row=row-1
        col=col-1
        self.undodata.append((self.sheet[row][col], row, col))  ## last operation is stored
        total=1
        for r in range(self.selction[0], self.selction[2]+1):   ## loop for rows
            for c in range(self.selction[1], self.selction[3]+1):  ## loop for columns
                if self.sheet[r][c] is not None:  
                    total*=self.sheet[r][c]    ### multiply the values of positions
        self.sheet[row][col]=total 
        '''
        Stores the product of the values in the current selection at the position indicated in arguments
        Parameters:
            row --> Row number to store the product
            col --> Column number to store the product
        
        Return value:
            None
        '''   
             
        ### raise NotImplementedError
#======================

#======================        
    def Avg(self,row,col):
        row=row-1
        col=col-1
        self.undodata.append((self.sheet[row][col], row, col))  ## last operation is stored
        total=0
        count=0
        for r in range(self.selction[0], self.selction[2]+1):   ## loop for rows
            for c in range(self.selction[1], self.selction[3]+1):  ## loop for columns
                if self.sheet[r][c] is not None:  
                    total+=self.sheet[r][c]    ### add the values of positions
                    count+=1
        if count!=0:
            total=total/count
            self.sheet[row][col]=total 
        else:
            return 0
        '''
        Stores the average of the values in the current selection at the position indicated in arguments
        Parameters:
            row --> Row number to store the average
            col --> Column number to store the average
        
        Return value:
            None
        '''
           
        ### raise NotImplementedError
#======================

#======================
    def Max(self,row, col):
        row=row-1
        col=col-1
        self.undodata.append((self.sheet[row][col], row, col))  ## last operation is stored
        maxi=""
        for r in range(self.selction[0], self.selction[2]+1):   ## loop for rows
            for c in range(self.selction[1], self.selction[3]+1):  ## loop for columns
                    if self.sheet[r][c] is not None:
                        if maxi=="":
                            maxi=self.sheet[r][c]    ### first value set kar
                        elif self.sheet[r][c]>maxi:## check kar max sa bari value then set 
                            maxi=self.sheet[r][c]    
        self.sheet[row][col]=maxi ## set value at the box
        '''
        Stores the maximum of the values in the current selection at the position indicated in arguments
        Parameters:
            row --> Row number to store the maximum
            col --> Column number to store the maximum
        
        Return value:
            None
        '''        
        
        ### raise NotImplementedError
#======================

#======================
    def PrintSheet(self):
        for length in self.sheet:
            print(length)
        '''
        Prints the sheet in a human readable from
        Parameters:
            None
        Return value:
            None    

        Note: This is an example output your values will differ
        PrintSheet()
        row/col:    0   1   2   3   4
            0       
            1   
            2           10               
            3                   12
            4 
        '''
        
        ### raise NotImplementedError
#======================

            
#======================
#======================
#    BONUS
#======================
    def Undo(self):  ### for sum, mul, avg and max functions 
        value=self.undodata[-1][0]  ### (value, row, col)
        row=self.undodata[-1][1]
        col=self.undodata[-1][2]

        self.sheet[row][col]=value  ## set back the data
        old_data=self.undodata.pop()  
        self.redodata.append(old_data)  
        '''
        Undoes the previous action by user.
 
        Parameters:
            None
        
        Return value:
            None 

        '''
        
       ### raise NotImplementedError

#----------------------

    def Redo(self):
        value=self.redodata[-1][0]  ### (value, row, col)
        row=self.redodata[-1][1]
        col=self.redodata[-1][2]
        self.sheet[row][col]=value  ## set back the data
        old_data=self.redodata.pop()  
        self.undodata.append(old_data)
        '''
        Redoes the previous action undone by user.
 
        Parameters:
            None
        
        Return value:
            None 

        '''
        
        ### raise NotImplementedError

#----------------------

    def Save(self, fileName):
        with open(fileName, 'w') as f:
            for row in self.sheet:
                f.write(str(row)+"\n")  
        '''
        Saves the spreadsheet to a file with name given as Parameter
 
        Parameters:
            fileName
        
        Return value:
            None 

        '''
        
        ### raise NotImplementedError

#----------------------

    def Load(self, fileName):
        with open(fileName, 'r') as f:
            f.read(self.PrintSheet())
        '''
        Loads the spreadsheet from a file with name given as Parameter
 
        Parameters:
            fileName
        
        Return value:
            None 

        '''
        
        ### raise NotImplementedError
                
#======================


#======================
#======================
#
#    DRIVER FUNCTION
#
#======================

def main():
    # -----------------------------
    # Implement your own logic here:
    # -----------------------------
    sheet = Spreadsheet()
    rows=int(input("number of rows for sheet>>>"))
    cols=int(input("number of columns for sheet>>>"))
    sheet.CreateSheet(rows, cols)
    sheet.Goto(1,1)
    sheet.PrintSheet()
    # sheet.Insert(4)
    # sheet.PrintSheet()
    # sheet.Delete()
    # sheet.PrintSheet()
    print("enter command:")
    print("0: goto cell")
    print("1: insert")
    print("2: delete")
    print("3: read")
    print("4: select")
    print("5: sum")
    print("6: mul")
    print("7: avg")
    print("8: max")
    print("q: quit")
    while True:
        command=input("enter command:")
        if command=="q":
            print("program is quitting")
            break
        elif command == "s":
            sheet.Save("text_a1_obaid.txt")
        elif command == "l":    
            sheet.Load("text_a1_obaid.txt")
        elif command=="0": 
            row=int(input("enter row to select"))   
            col=int(input("enter column to select"))
            sheet.Goto(row, col)           
        elif command=="1":
                val=int(input("enter value to insert"))
                sheet.Insert(val)
                sheet.PrintSheet()
        elif command=="2":
            sheet.Delete()
            sheet.PrintSheet()
        elif command=="3":
            print("value at cursor is ", sheet.ReadVal())
        elif command=="4":            
            row=int(input("enter row to select"))   
            col=int(input("enter column to select"))
            sheet.Select(row, col)
            print("selection is ", sheet.GetSelection())
        elif command=="5":
            row=int(input("enter row to store sum"))   
            col=int(input("enter column to store sum"))
            sheet.Sum(row, col)
            sheet.PrintSheet()
        elif command=="6":
            row=int(input("enter row to store product"))   
            col=int(input("enter column to store product"))
            sheet.Mul(row, col)
            sheet.PrintSheet()
        elif command=="7":
            row=int(input("enter row to store average"))   
            col=int(input("enter column to store average"))
            sheet.Avg(row, col)
            sheet.PrintSheet()
        elif command=="8":
            row=int(input("enter row to store maximum"))   
            col=int(input("enter column to store maximum"))
            sheet.Max(row, col)
            sheet.PrintSheet()      

        # sheet.Goto(2,2)
        # sheet.Insert(4)
        # sheet.PrintSheet()
            

# if __name__ == '__main__':
#     main()
    
#======================
