import pymysql

conn=pymysql.connect(
    host='localhost',
    user='root',
    password='goury@12345',
    database='june2026'
)
cur=conn.cursor()
#sql="create table course(id int primary key,name varchar(20))"
#sql="insert into course values(1,'python')"
#sql="insert into course values(2,'java')"
#sql="insert into course values(3,'c++')"
#sql="insert into course values(4,'dbma')"
#sql="insert into course values(5,'sql')"
sql="select * from course"
cur.execute(sql)
row=cur.fetchall() #to get all the vrows
#print(row)

#row=cur.fetchmany(2) #to get first two rows 
for i in row:  #to print each row
   # print(i)  #to print rows in 
   # tbae that is just below the other
     print(i[0],i[1]) #to print in table without tuple
#row=cur.fetchone()
#print(row)
#print(row[0],row[1]) #to remove from tuple

conn.commit()
cur.close()
conn.close()