import streamlit as st

# 1. 타이틀 및 상단 안내 (기존 print 대체)
st.title("🩸 혈액형 수혈 관계 안내")
st.write("---")
st.info("💡 종료하려면 0을 입력하세요.")

# 기존의 blood_types 출력 기능
blood_types = ["A", "B", "AB", "O"]
st.write("**조회 가능한 혈액형:**", ", ".join(blood_types))

# 2. 스트림릿 위젯으로 입력 받기 (input 대체)
# .strip().upper()를 추가하여 소문자 입력이나 공백도 허용하도록 보완했습니다.
my_type = st.text_input("혈액형을 입력하세요.(A,B,AB,O):").strip().upper()

# 3. 핵심 조건문 로직 (print 대신 st.success, st.error 등 사용)
if my_type:  # 사용자가 무언가를 입력했을 때만 실행
    if my_type == "A":
        st.success("A형은 A형과 AB형에게 수혈해줄 수 있습니다.")
    elif my_type == "B":
        st.success("B형은 B형과 AB형에게 수혈해줄 수 있습니다.")
    elif my_type == "AB":
        st.success("AB형은 AB형에게만 수혈해 줄 수 있습니다.")
    elif my_type == "O":
        st.success("O형은 모든 혈액형에게 수혈해 줄 수 있습니다.")
    elif my_type == "0":
        st.warning("프로그램을 종료합니다. (웹 브라우저 탭을 닫으시면 됩니다.)")
    else:
        st.error("잘못된 입력입니다. A, B, AB, O 또는 0을 입력해 주세요.")