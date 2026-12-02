def xeploai(a):
    c = int(a)
    if(c>=8):print("sep loai gioi")
    if(c>=5):print("sep loai trung binh")
    if(c<5):print("sep loai yeu")




def diemtb(a,b):
    x = int (a)
    y = int (b)
    diemt = (x+y)/2
    return diemt


def main():
    print("Nhap diem sep loai")
    a = float(input("Nhap diem"))
    xeploai(a)
    print("Nhap diem tinh TB")
    b = float(input("Nhap diem1"))
    c = float(input("Nhap diem2"))
    diem=diemtb(b,c)
    print(diem)

if __name__ == "__main__":
    main()