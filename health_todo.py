# 요일별(분할) 운동 루틴 데이터
weekly_routine = {
    "월": {
        "가슴 운동": {
            "벤치프레스": {"total": 4, "done": 0},
            "인클라인 덤벨 프레스": {"total": 4, "done": 0},
            "체스트 프레스": {"total": 4, "done": 0},
            "케이블 플라이": {"total": 4, "done": 0}

        }
    },
    "화": {
        "등 운동": {
            "풀업": {"total": 4, "done": 0},
            "랫 풀다운": {"total": 4, "done": 0},
            "바벨 로우": {"total": 4, "done": 0},
            "덤벨 로우": {"total": 4, "done": 0}
        }
    },
    "수": {
        "하체 운동": {
            "스쿼트": {"total": 4, "done": 0},
            "레그 프레스": {"total": 4, "done": 0},
            "레그 익스텐션": {"total": 4, "done": 0},
            "런지": {"total": 4, "done": 0}
        }
    },
    "목": {
         "가슴 운동": {
            "벤치프레스": {"total": 4, "done": 0},
            "인클라인 덤벨 프레스": {"total": 4, "done": 0},
            "체스트 프레스": {"total": 4, "done": 0},
            "케이블 플라이": {"total": 4, "done": 0}
        }
    },
    "금": {
        "등 운동": {
            "풀업": {"total": 4, "done": 0},
            "랫 풀다운": {"total": 4, "done": 0},
            "바벨 로우": {"total": 4, "done": 0},
            "덤벨 로우": {"total": 4, "done": 0}
        }
    },
    "토": {
         "하체 운동": {
            "스쿼트": {"total": 4, "done": 0},
            "레그 프레스": {"total": 4, "done": 0},
            "레그 익스텐션": {"total": 4, "done": 0},
            "런지": {"total": 4, "done": 0}
        }
    },
 
    "일": {
        "휴식": {
            "가벼운 스트레칭": {"total": 1, "done": 0}
        }
    }
}

def show_progress(day_routine):
    print("\n===== 오늘 운동 진행률 =====")

    for category, exercises in day_routine.items():
        print(f"\n[{category}]")

        for exercise, info in exercises.items():
            progress = (info["done"] / info["total"]) * 100
            print(f"{exercise} - {progress:.0f}% ({info['done']}/{info['total']}세트)")


def complete_set(day_routine):
    print("\n방금 완료한 운동을 선택하세요.\n")

    exercise_list = []

    for category, exercises in day_routine.items():
        print(f"[{category}]")
        for exercise in exercises:
            exercise_list.append((category, exercise))
            print(f"{len(exercise_list)}. {exercise}")
        print()

    try:
        choice = int(input("번호 선택: "))
        
        if 1 <= choice <= len(exercise_list):
            category, exercise = exercise_list[choice - 1]
            info = day_routine[category][exercise]

            if info["done"] < info["total"]:
                info["done"] += 1
                print(f"\n 오운완! '{exercise}' 1세트가 기록되었습니다.")
            else:
                print("\n 목표 세트를 이미 모두 달성했습니다! 대단해요!")
        else:
            print("\n 목록에 있는 번호를 선택해 주세요.")

    except ValueError:
        print("\n 숫자를 정확히 입력해 주세요.")


def main():
    print("===== 헬스 루틴 Tracker =====")
    
    day = ""
    while day not in weekly_routine:
        day = input("오늘의 요일을 입력하세요 (월/화/수/목/금/토/일): ")
        if day not in weekly_routine:
            print(" '월', '화', '수' 처럼 한 글자로 입력해 주세요.\n")
            
    today_routine = weekly_routine[day]
    print(f"\n 선택하신 [{day}요일] 루틴을 시작합니다!")

    while True:
        print(f"\n===== {day}요일 메뉴 =====")
        print("1. 운동 진행률 보기")
        print("2. 1세트 완료 기록하기")
        print("3. 종료")

        menu = input("메뉴 선택: ")

        if menu == "1":
            show_progress(today_routine)

        elif menu == "2":
            complete_set(today_routine)

        elif menu == "3":
            print("\n오늘도 득근하셨습니다! 프로그램을 종료합니다.\n")
            break

        else:
            print("\n 1~3 사이의 숫자를 입력해 주세요.")

if __name__ == "__main__":
    main()