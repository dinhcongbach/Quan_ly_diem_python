import csv 

def diemtb(a,b):
    x = int (a)
    y = int (b)
    diemt = (x+y)/2
    return diemt


def xeploai(a):
    c = int(a)
    if(c>=8):print("sep loai gioi")
    if(c>=5):print("sep loai trung binh")
    if(c<5):print("sep loai yeu")



def docduleu():
    data = []
    with open("../data/sinhvien.csv" , "r" , encoding = " utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            if(len(row)>3):
                b = diemtb(row[2],row[3])
                print(row)
                print(f"Diem tb la:{b}")
                print(f"{xeploai(b)}")


def main():
   a = docduleu()

if __name__ =="__main__":
    main()