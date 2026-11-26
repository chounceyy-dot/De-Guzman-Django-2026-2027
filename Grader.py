names = ["Ana", "Ben", "Cara", "Dan", "Ella"]

quiz_scores = [ [85, 90, 78], [60, 55, 70], [92, 88, 95], [45, 50, 40], [75, 80, 70], ]

exam_scores = [88, 58, 94, 50, 72]

QUIZ_WEIGHT = 0.40
EXAM_WEIGHT = 0.60
PASSING_GRADE = 60

def compute_quiz_average(scores): # TODO pass
    for quizAve in quiz_scores:
        for quiz_scores in quizAve:
            scores + scores 
        else:
            scores = 0
            pass
        if compute_quiz_average = QUIZ_WEIGHT
         pass
        

def compute_final_grades(names, quizzes, exams): # TODO pass
    for names, scores, exams in zip(names, quizzes, exams):
            quizAve = compute_quiz_average(scores)
            finalGrade = round(quizAve * QUIZ_WEIGHT + exams * EXAM_WEIGHT, 2)
            results.append((names, finalGrade))
        return results

def print_rankings(results): # TODO pass
     sorted_results = sorted(results, key=lambda r: r[1], reverse=True)
       for rank, (names, finalGrade) in enumerate(sorted_results, start=1):
          print

def find_at_risk(results, passing): # TODO pass
      return [names for names, finalGrade in results if finalGrade < passing]


def check_class_status(results, passing): # TODO pass
    for names, finalGrade in results:
            if finalGrade < passing:
                print(f"The 1st failed student is: {name}")
                break
        else:
            print("All of you guys are passed!")

def main(): # TODO pass
    print("=== FINAL GRADES ===")
        for names, finalGrade in results:
            print(f"{names}: {finalGrade}")
    
        print("\n=== RANKINGS ===")
        print_rankings(results)
    


if __name__ == "__main__":
    main()