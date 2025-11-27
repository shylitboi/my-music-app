import streamlit as st
import time
import os

# ---------------------------------------------------------
# 1. 제목 및 제작자 표시 (요청하신 부분!)
# ---------------------------------------------------------
st.markdown("### Made by 강다훈 the monster 🧟‍♂️")
st.title("🎵 나의 뮤직 플레이어")
st.markdown("---") # 구분선

# ---------------------------------------------------------
# 2. 파일 경로 설정 (절대 경로로 강제 지정)
# ---------------------------------------------------------
# 현재 app.py가 있는 폴더 위치를 자동으로 찾음
current_dir = os.path.dirname(os.path.abspath(__file__))

# 파일 이름이 정확해야 함! (대소문자 구분)
audio_path = os.path.join(current_dir, "mysong.mp3")
lyrics_path = os.path.join(current_dir, "lyrics.txt") 

# ---------------------------------------------------------
# 3. 음악 및 가사 로드
# ---------------------------------------------------------
# 음악 파일 로드
if os.path.exists(audio_path):
    with open(audio_path, "rb") as f:
        audio_bytes = f.read()
    st.audio(audio_bytes, format="audio/mp3")
else:
    st.error(f"🚨 음악 파일 없음! '{audio_path}' 경로를 확인하세요.")

# 가사 파일 로드 함수
def load_lyrics():
    lyrics_dict = {}
    if not os.path.exists(lyrics_path):
        st.error(f"🚨 가사 파일 없음! '{lyrics_path}' 경로를 확인하세요. (혹시 lyrics.txt.txt 아닌가요?)")
        return {}

    try:
        with open(lyrics_path, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(" ", 1)
                if len(parts) == 2:
                    seconds, text = parts
                    lyrics_dict[int(seconds)] = text
    except Exception as e:
        st.error(f"가사 파일 읽기 오류: {e}")
        
    return lyrics_dict

lyrics_data = load_lyrics()
lyric_box = st.empty()

# ---------------------------------------------------------
# 4. 싱크 시작 버튼
# ---------------------------------------------------------
if st.button("▶️ 가사 싱크 시작"):
    if not lyrics_data:
        st.warning("가사 데이터가 없어서 실행할 수 없습니다.")
    else:
        start_time = time.time()
        
        while True:
            elapsed_time = int(time.time() - start_time)
            
            # 노래 끝났는지 체크 (가사 마지막 시간 + 10초)
            max_time = max(lyrics_data.keys()) if lyrics_data else 0
            if elapsed_time > max_time + 10:
                st.success("노래 끝!")
                break
                
            if elapsed_time in lyrics_data:
                current_lyric = lyrics_data[elapsed_time]
                
                # 가사 스타일링
                lyric_box.markdown(
                    f"""
                    <div style="
                        text-align: center;
                        font-size: 28px;
                        font-weight: bold;
                        color: #1DB954;
                        padding: 20px;
                        background-color: #f0f2f6;
                        border-radius: 10px;
                        margin-top: 20px;
                    ">
                    {current_lyric}
                    </div>
                    """, 
                    unsafe_allow_html=True
                )
            
            time.sleep(0.1)