#modified main.py and index based on corrections needed and suggested by AI
from pyscript import document, display

def grade_calculate(e):
    firstName = document.getElementById("firstName").value
    lastName = document.getElementById("lastName").value
    sub1 = document.getElementById("sub1").value
    sub2 = document.getElementById("sub2").value
    sub3 = document.getElementById("sub3").value
    sub4 = document.getElementById("sub4").value
    sub5 = document.getElementById("sub5").value
    sub6 = document.getElementById("sub6").value
    
    
    subjects = [sub1, sub2, sub3, sub4, sub5, sub6]
    
    average = ((float(sub1)) + (float(sub2)) + (float(sub3)) + (float(sub4)) + (float(sub5)) + (float(sub6))
    ) / 6
    average = round(average, 2)

    display(f'Hello!, {firstName} {lastName}, these are your grades for 6 subjects {subjects}; your average grade is {average}', target='output')