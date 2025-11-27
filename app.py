import streamlit as st
import time
import os

# ---------------------------------------------------------
# 1. 페이지 세팅 및 제목 (요청하신 문구 포함)
# ---------------------------------------------------------
st.set_page_config(page_title="Music Player", page_icon="🎵")

st.markdown("### Made by 강다훈 the monster 🧟‍♂️")
st.title("🎵 나의 뮤직 플레이어")
st.markdown("---")

# ---------------------------------------------------------
# 2. 파일 위치 추적 (핵심 해결책!)
# ---------------------------------------------------------
# app.py가 있는 폴더의 '진짜 주소'를 알아냅니다.
current_dir = os.path.dirname(os.path.abspath(__file__))

# 경로를 합쳐서 절대 주소를 만듭니다. (이제 못 찾을 수가 없음)
audio_path = os.path.join(current_dir, "mysong.mp3")
lyrics_path = os.path.join(current_dir, "lyrics.txt")

# 디버깅용: 만약 안 되면 화면에 경로를 보여줌 (성공하면 숨겨짐)
if not os.path.exists(lyrics_path):
    st.error(f"❌ 파일을 찾을 수 없습니다.\n찾는 위치: {lyrics_path}")

# ---------------------------------------------------------
# 3. 음악 및 가사 로드
# ---------------------------------------------------------
# 음악 파일 로드
if os.path.exists(audio_path):
    with open(audio_path, "rb") as f:
        audio_bytes = f.read()
    st.audio(audio_bytes, format="audio/mp3")
else:
    st.error("🚨 음악 파일(mysong.mp3)이 없습니다.")

# 가사 로드 함수
def load_lyrics():
    data = {}
    if os.path.exists(lyrics_path):
        try:
            with open(lyrics_path, "r", encoding="utf-8") as f:
                for line in f:
                    # 빈 줄은 건너뛰기
                    if not line.strip(): 
                        continue
                    parts = line.strip().split(" ", 1)
                    if len(parts) == 2:
                        # "0 가사" 형태
                        data[int(parts[0])] = parts[1]
            # 성공 메시지 (작게 표시)
            st.success(f"✅ 가사 로드 완료! (총 {len(data)}줄)")
            return data
        except Exception as e:
            st.error(f"가사 읽기 에러: {e}")
            return None
    return None

lyrics_data = load_lyrics()
lyric_box = st.empty()

# ---------------------------------------------------------
# 4. 싱크 시작 버튼
# ---------------------------------------------------------
if st.button("▶️ 가사 싱크 시작"):
    if not lyrics_data:
        st.warning("⚠️ 가사 파일은 찾았는데 내용이 비어있거나 형식이 틀렸어요!")
    else:
        start_time = time.time()
        
        while True:
            elapsed = int(time.time() - start_time)
            
            # 노래 끝났는지 체크
            max_time = max(lyrics_data.keys()) if lyrics_data else 0
            if elapsed > max_time + 5:
                st.success("노래 끝!")
                break
                
            if elapsed in lyrics_data:
                current_lyric = lyrics_data[elapsed]
                
                # 가사 디자인
                lyric_box.markdown(
                    f"""
                    <div style="
                        text-align: center;
                        font-size: 28px;
                        font-weight: bold;
                        color: #1DB954;
                        padding: 20px;
                        background-color: #f0f2f6;
                        border-radius: 15px;
                        margin-top: 20px;
                        box-shadow: 0px 4px 6px rgba(0,0,0,0.1);
                    ">
                    {current_lyric}
                    </div>
                    """, 
                    unsafe_allow_html=True
                )
            
            time.sleep(0.1)