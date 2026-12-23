"""Nested Gradebook Auditor — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""


# ## Problem Description

# A training program stores scores by student and subject. Classify each student based on their overall average and the minimum performance in every subject.


# ## Requirements

# 1. Define `evaluate_student(subject_scores)` returning `(overall_average, ready)`.
# 2. Compute the overall average across **every individual score**, not as the average of subject averages.
# 3. A student is `READY` only if overall average is at least `85` and every subject average is at least `75`.
# 4. Use nested `for` loops over the dictionary and score lists; build counts/totals manually.
# 5. Print results for all students, their status, and the total number marked `READY`.
# 6. Keep the original nested dictionary unchanged.

# ## Expected Output for the Provided Input

# ```text
# mona | average=87.00 | READY
# omar | average=85.00 | REVIEW
# sara | average=81.00 | REVIEW
# Ready: 1
# ```

students = {
    "mona": {"python": [88, 92, 90], "sql": [80, 85]},
    "omar": {"python": [70, 75], "sql": [95, 93, 92]},
    "sara": {"python": [96, 98], "sql": [60, 70]},
}

# TODO: Define evaluate_student(subject_scores).
# TODO: Use nested for loops to aggregate scores.
# TODO: Print status and totals without hardcoding calculations.
#sol:
def evaulate_studnet(subjects_scores) :
    overall_total,overall_len=0,0
    state="Ready"
    for subject in subjects_scores:
        sub_total,counter=0,0
        for score in subjects_scores[subject]: #we can use sum() and len()
            sub_total+=score
            counter+=1

        sub_avg=sub_total/counter
        overall_total+=sub_total
        overall_len+=counter

        if sub_avg < 75 :
            state="Review"    
    overall_avg=overall_total/overall_len
    if overall_avg >=85 and state=="Ready":
        pass
    else:
        state="Review"
    return overall_avg,state



for student in students:
    overall_avg,state=evaulate_studnet(students[student])
    print(f"""{student} | average={overall_avg:.2f} | {state.upper()}""")


# ## Requirements

# 1. Define `evaluate_student(subject_scores)` returning `(overall_average, ready)`.
# 2. Compute the overall average across **every individual score**, not as the average of subject averages.
# 3. A student is `READY` only if overall average is at least `85` and every subject average is at least `75`.
# 4. Use nested `for` loops over the dictionary and score lists; build counts/totals manually.
# 5. Print results for all students, their status, and the total number marked `READY`.
# 6. Keep the original nested dictionary unchanged.

# ## Expected Output for the Provided Input

# ```text
# mona | average=87.00 | READY
# omar | average=85.00 | REVIEW
# sara | average=81.00 | REVIEW
# Ready: 1
# ```