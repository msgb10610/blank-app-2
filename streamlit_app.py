import streamlit as st

st.title("📦 쇼핑몰 배송 기간 안내")

# 1. 사용자에게 결제 금액을 입력받는 입력창 (input 대신 st.number_input 사용)
a = st.number_input(
    '결제 하신 금액에 따라 배송기간이 달라집니다. 얼마를 결제 하셨나요?', 
    min_value=0.0, 
    value=0.0, 
    step=1000.0
)

# 2. 'list' 대신 예약어가 아닌 'price_list' 변수명을 사용합니다.
price_list = []
price_list.append(a)

# 3. '확인' 버튼을 누르면 배송 기간 결과 출력
if st.button('배송 기간 확인하기'):
    
    # 7번 라인 조건문 에러 해결 및 Streamlit 메시지 출력 처리
    if price_list[0] <= 10000:
        st.info('🚚 배송기간이 1일 소요될 예정입니다. 저희 쇼핑몰을 이용해주셔서 감사합니다.')
        
    elif 10000 < price_list[0] <= 50000:
        st.success('🚚 배송기간이 2일정도 소요될 예정입니다. 저희 쇼핑몰을 이용해주셔서 감사합니다.')
        
    else:
        st.warning('🚚 배송기간이 3일 이상 소요될 예정입니다. 저희 쇼핑몰을 이용해주셔서 감사합니다.')