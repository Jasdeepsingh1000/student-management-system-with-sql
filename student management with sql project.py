import sqlite3;
conn= sqlite3.connect("project2.db")
data=conn.execute("select * from students_data")
for n in data:
    print(n)
while True:
    choice=int(input("1.insert data 2.get students 3. Delete data 4. update the data"))
    if choice==1:
        n=input("enter the name of student")
        cl=input("enter the class of student")
        rno=input("enter the roll number of student")
        hindi=input("enter hindi marks")
        english=input("enter english marks")
        maths=input("enter maths marks")
        sst=input("enter sst marks")
        science=input("enter science marks")
        conn.execute("insert into students_data(name,class,rollno,hindi,english,maths,sst,science)values(?,?,?,?,?,?,?,?)",(n,cl,rno,hindi,english,maths,sst,science))
        conn.commit()
        data=conn.execute("select * from students_data")

        for n in data:
           print(n)
    elif choice==2:
        rno=input("enter the roll number of student")
        data=conn.execute("select * from students_data where rollno=?",(rno,))
        for n in data:
           print(n)
           total=n[4]+n[5]+n[6]+n[7]+n[8]
           print("Total marks",total)
           average=total/500*100
           print("percentage",average)
           if average>90:
               print( "A")
           elif average>80:
               print ("b")
           elif average>70:
               print( "c")
           elif average>60:
               print ("d")
           elif average>45:
               print ("e")
           elif average>33:
               print( "f")
           else:
               print ("fail")


    elif choice==3:
         cl=input("type class which you want to delete")
         rno=input("enter the roll number of student")
         conn.execute("delete from students_data where class=? and rollno=?",(cl,rno))
         conn.commit()
         data=conn.execute("select * from students_data")
         for n in data:
             print(n)

    elif choice==4:
        rno=input("enter student roll no")
        choice=int(input("which data do you want to update 1.name 2.class 3.rollno 4.english marks 5.hindi marks 6.sst marks 7.maths marks 8.science marks"))
        if choice==1:
                     newname=input("enter new name")
                     conn.execute("update students_data set name=? where rollno=? ",(newname,rno))
                     conn.commit()
                     data=conn.execute("select * from students_data")
                     for n in data:
                        print(n)
        elif choice==2:
                     cl=input("enter new class")
                     conn.execute("update students_data set class=? where rollno=? ",(cl,rno))
                     conn.commit()
                     data=conn.execute("select * from students_data")
                     for n in data:
                        print(n)
        elif choice==3:
                     rollno=int(input("enter new roll number"))
                     conn.execute("update students_data set rollno=? where rollno=? ",(rollno,rno))
                     conn.commit()
                     data=conn.execute("select * from students_data")
                     for n in data:
                        print(n)
        
        elif choice==4:
                     eng=int(input("enter new eng marks"))
                     conn.execute("update students_data set english=? where rollno=? ",(eng,rno))
                     conn.commit()
                     data=conn.execute("select * from students_data")
                     for n in data:
                        print(n)
        elif choice==5:
                    hindi=int(input("enter new hindi marks"))
                    conn.execute("update students_data set hindi=? where rollno=? ",(hindi,rno))
                    conn.commit()
                    data=conn.execute("select * from students_data")
                    for n in data:
                        print(n)
        elif choice==6:
                    sst=int(input("enter new sst marks"))
                    conn.execute("update students_data set sst=? where rollno=? ",(sst,rno))
                    conn.commit()
                    data=conn.execute("select * from students_data")
                    for n in data:
                        print(n)
        elif choice==7:
                    maths=int(input("enter new eng maths"))
                    conn.execute("update students_data set maths=? where rollno=? ",(maths,rno))
                    conn.commit()
                    data=conn.execute("select * from students_data")
                    for n in data:
                        print(n)
        elif choice==8:
                    sci=int(input("enter new sci marks"))
                    conn.execute("update students_data set science=? where rollno=? ",(sci,rno))
                    conn.commit()
                    data=conn.execute("select * from students_data")
                    for n in data:
                        print(n)
               
               
conn.close()












