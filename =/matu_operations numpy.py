import numpy as np

grades=np.array([[87,96,70],[100,87,90],[94,77,90],[100,81,82]])
print("shape:",grades.shape)
print("dementions:",grades.ndim)
print("size:",grades.size)

Subject_mean=np.mean(grades,axis=0)
print("mean:",Subject_mean)

student_mean=np.mean(grades,axis=1)
print("mean:",student_mean)

highest_grade=grades[grades>90]
print("highest grade:",highest_grade)

Adjusted_grades=np.where(grades<50,grades,0)
print("adjusted grades:",Adjusted_grades)

sorted_means=np.sort(student_mean)
print("sorted means:",sorted_means)

flat_student_grades=grades.flatten()
print("flattened student grades:",flat_student_grades)

identity_matrix=np.eye(3)
print("identity matrix:",identity_matrix)
