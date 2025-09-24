

# Note to self: Learn about dictionaries prior to this assignment, if not, you will spend 7 hours coding for this project....

# My brain is fried.



def main():

    # Defines lists
    lab_info = []
    homework_info = []
    project_info = []
    progress_checks = []
    exam_info = []
    final_list = []
    midterm_list = []
    keyword1 = "Lab"
    keyword2 = "Homework"
    keyword3 = "Project"
    keyword4 = "ProgressCheck"
    keywordsecret = "#"
    keyword5 = "Midterm"


    #asks for input
    input_datafile = input("Please enter the grade data filename: ")

    with open(input_datafile, "r") as grade_file, open("scores.txt", "w"):
        read = grade_file.readlines()

        # secondary lists
        lab_list = []
        homework_list = []
        project_list = []
        progress_list = []
        exam_list = []

        #defines lab points possible
        lab_points_possible = [line.strip() for line in read if keyword1 in line and "#" not in line]
        lab_points_possible.sort()
        if len(lab_points_possible) > 2:
            lab_points_possible.pop(0)
            lab_points_possible.pop(0)


        #defines homework points possible
        homework_points_possible = [line.strip() for line in read if keyword2 in line and "#" not in line]
        homework_points_possible.sort()
        if len(homework_points_possible) > 1:
            homework_points_possible.pop(0)
        # defines the rest of the points possible
        project_points_possible = [line.strip() for line in read if keyword3 in line and "#" not in line]
        project_points_possible.extend([line.strip() for line in read if "FreeCoding" in line])
        progress_points_possible = [line.strip() for line in read if keyword4 in line and "#" not in line]
        midterm_points_possible = [line.strip() for line in read if keyword5 in line and "#" not in line]
        final_points_possible = ([line.strip() for line in read if "Final" in line and "#" not in line])

        #All of the points multiplied with the length of the lists
        LAB_POINTS = 20 * len(lab_points_possible)
        HOMEWORK_POINTS = 50 * len(homework_points_possible)
        PROJECT_POINTS = 100 * len(project_points_possible)
        PROGRESS_POINTS = 100 * len(progress_points_possible)
        MIDTERM_POINTS = 20 * len(midterm_points_possible)
        FINAL_POINTS = 70 * len(final_points_possible)


 
        lab_info = [line.strip() for line in read if keyword1 in line and "#" not in line]

        for i in lab_info:
            piece = i.split(",")
            subject_lab = piece[0].strip()
            lab_score = float(piece[1].strip())
            lab_list.append(lab_score)
            

        #takes out the lowest 2 scores
        lab_list.sort()
        if len(lab_list) > 2:
            lab_list.pop(0)
            lab_list.pop(0)

        #separates the category and the score
        homework_info = [line.strip() for line in read if keyword2 in line and "#" not in line]
        for i in homework_info:
            piece2 = i.split(",")
            subject_homework = piece2[0]
            homework_score = float(piece2[1])
            homework_list.append(homework_score)

        #takes out the lowest homework score
        homework_list.sort()
        if len(homework_list) > 1:
            homework_list.pop(0)
            

                #separates the category and the score
        project_info = [line.strip() for line in read if keyword3 in line and "#" not in line] 
        project_info.extend([line.strip() for line in read if "FreeCoding" in line])
        for i in project_info:
            piece3 = i.split(",")
            subject_project = piece3[0]
            project_score = float(piece3[1])
            project_list.append(project_score)
          
               #separates the category and the score
        progress_checks = [line.strip() for line in read if keyword4 in line and "#" not in line]
        for i in progress_checks:
            piece4 = i.split(",")
            subject_project = piece4[0]
            progress_score = float(piece4[1])
            progress_list.append(progress_score)          
           
              #separates the category and the score
        exam_info = [line.strip() for line in read if keyword5 in line and "#" not in line]
        exam_info.extend([line.strip() for line in read if "Final" in line])
        for i in exam_info:
            piece5 = i.split(",")
            subject_exam = piece5[0]
            exam_score = float(piece5[1])
            exam_list.append(exam_score) 
                    #separates the category and the score
        midterm_info = [line.strip() for line in read if keyword5 in line and "#" not in line]
        for i in midterm_info:
            piece5 = i.split(",")
            midterm_subject = piece5[0]
            midterm_score = float(piece5[1])
            midterm_list.append(midterm_score) 

        seprate_lists = []
        for i in midterm_info:
                piece7 = i.split(",")
                score = float(piece7[1].strip())
                seprate_lists.append(score)


        #makes it so the midterms will not count if they dont exist
        midterm1_score = seprate_lists[0] if len(seprate_lists) > 0 else 0
        midterm2_score = seprate_lists[1] if len(seprate_lists) > 1 else 0
        midterm3_score = seprate_lists[2] if len(seprate_lists) > 2 else 0

        midterm1_weighted = (midterm1_score / 20) * 10
        midterm2_weighted = (midterm2_score / 20) * 10
        midterm3_weighted = (midterm3_score / 20) * 10

        final_score = 0

        final_list = ([line.strip() for line in read if "Final" in line and "#" not in line])
        for i in final_list:
            piece6 = i.split(",")
            subject_list = piece6[0]
            final_score = float(piece6[1])        
            

        #scores weighted
        lab_weighted = ((sum(lab_list) / LAB_POINTS) * 10) if LAB_POINTS > 0 else 0
        homework_weighted = ((sum(homework_list) / HOMEWORK_POINTS) * 10) if HOMEWORK_POINTS > 0 else 0
        progress_weighted = ((sum(progress_list) / PROGRESS_POINTS) * 10) if PROGRESS_POINTS > 0 else 0 
        project_weighted = ((sum(project_list) / PROJECT_POINTS) * 20) if PROJECT_POINTS > 0 else 0

        final_weighted = ((final_score / FINAL_POINTS) * 20) if FINAL_POINTS > 0 else 0
        total = (sum(midterm_list) + sum(exam_list) + sum(progress_list) + sum(project_list) + sum(homework_list) + sum(lab_list))
        final_grade = (homework_weighted + progress_weighted + project_weighted + midterm1_weighted + midterm2_weighted + midterm3_weighted + final_weighted + lab_weighted)   
        points_total_possible = (LAB_POINTS + HOMEWORK_POINTS + PROGRESS_POINTS + PROJECT_POINTS + FINAL_POINTS + MIDTERM_POINTS)


        #calculates the grades
        if final_grade >= 93.00:
            grade = "A"
        elif final_grade >= 90 and final_grade <= 93.00:
            grade = "A-"
        elif final_grade >= 87 and final_grade <= 90.00:
            grade = "B+"
        elif final_grade >= 83 and final_grade <= 86.9:
            grade = "B"
        elif final_grade >= 80 and final_grade <= 83:
            grade = "B-"
        else:
            grade = "B"

        final_scores = []
        for line in final_list:
            parts = line.split(",")  
            if len(parts) > 1:
                try:
                    score = float(parts[1].strip())
                    final_scores.append(score)
                except ValueError:
                    pass



        #prints out the output
        print(project_list)
        print(f"""Here are the student's grades:
        Category            Points     Percentage
        Labs:               {sum(lab_list):.1f}/{LAB_POINTS}  {((sum(lab_list) / LAB_POINTS)* 100) if LAB_POINTS > 0 else 0:.1f}%
        Homeworks:          {sum(homework_list):.1f}/{HOMEWORK_POINTS}  {((sum(homework_list) / HOMEWORK_POINTS)* 100) if HOMEWORK_POINTS > 0 else 0:.1f}%
        Projects:           {sum(project_list):.1f}/{PROJECT_POINTS}  {((sum(project_list) / PROJECT_POINTS)* 100) if PROJECT_POINTS > 0 else 0:.1f}%
        Progress Checks:    {sum(progress_list):.1f}/{PROGRESS_POINTS}  {((sum(progress_list) / PROGRESS_POINTS)* 100) if PROGRESS_POINTS > 0 else 0:.1f}%
        Midterm 1:          {midterm1_score:.1f}/20    {(midterm1_score / 20 * 100):.1f}%
        Midterm 2:          {midterm2_score:.1f}/20    {(midterm2_score / 20 * 100):.1f}%
        Midterm 3:          {midterm3_score:.1f}/20    {(midterm3_score / 20 * 100):.1f}%
        Final:              {sum(final_scores):.1f}/{FINAL_POINTS}  {((sum(final_scores) / FINAL_POINTS)* 100) if FINAL_POINTS > 0 else 0:.1f}%

        The overall grade in the class is: {grade} ({final_grade:.2f}%)""") 




if __name__ == "__main__":
    main()
