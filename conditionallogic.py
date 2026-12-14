import utils.transport
import utils.session
# marks = 78
marks = input()
marks = int(marks)

if marks >= 80:
    print("A+")
elif marks >= 70:
    print("A")
elif marks >= 60:
    print("B+")
else:
    print("F")