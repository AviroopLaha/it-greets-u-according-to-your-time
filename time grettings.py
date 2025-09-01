import time
timestamp=time.strftime('%H:%M:%S')
a=int(time.strftime('%H'))
if 4<=a<12:
    print("good morning master its",timestamp)
elif 12<=a<16:
    print("good afternoon master its",timestamp)
elif 16<=a<19:
    print("good evening mastaer its",timestamp)
elif 19<=a<24:
    print("good night master its",timestamp)
else:
    print("its midnight you should go to sleepp master",timestamp)
