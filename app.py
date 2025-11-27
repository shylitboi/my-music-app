import streamlit as st
import time
import os

st.markdown("### Made by 강다훈 the monster 🧟‍♂️")
st.title("🎵 나의 뮤직 플레이어")

# 현재 폴더 위치
current_dir = os.path.dirname(os.path.abspath(__file__))

# -----------------------------------------------------------
# 🕵️‍♂️ [디버깅] 현재 폴더에 있는 파일들 다 보여줘! (범인 색출)
# -----------------------------------------------------------
files_in_folder = os.listdir(current_dir)
st.write("📂 **현재 폴더에 있는 파일 목록 (컴퓨터가 보는 실제 이름):**")
st.code(files_in_folder) # 화면에 파일 리스트를 보여줍니다.

# -----------------------------------------------------------

# 경로 설정
audio_path = os.path.join(current_dir, "mysong.mp3")
lyrics_path = os.path.join(current_dir, "lyrics.txt") 

# 음악 파일 로드
if os.path.exists(audio_path):
    with open(audio_path, "rb") as f:
        audio_bytes = f.read()
    st.audio(audio_bytes, format="audio/mp3")
else:
    st.error(f"🚨 음악 파일 없음! 현재 파일 목록을 확인하세요.")

# 가사 로드 및 싱크 기능
def load_lyrics():
    if not os.path.exists(lyrics_path):
        return None  # 파일 없으면 None 반환
    try:
        data = {}
        with open(lyrics_path, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(" ", 1)
                if len(parts) == 2:
                    data[int(parts[0])] = parts[1]
        return data
    except:
        return None

lyrics_data = load_lyrics()

# 가사 파일이 없을 때 화면에 크게 경고 띄우기
if lyrics_data is None:
    st.error(f"🚨 'lyrics.txt' 파일을 못 찾겠어요!")
    st.warning("위쪽의 [파일 목록]을 보세요. 'lyrics.txt.txt' 라고 되어 있거나 'lyrics' (확장자 없음) 로 되어 있지 않나요?")
else:
    lyric_box = st.empty()
    if st.button("▶️ 가사 싱크 시작"):
        start_time = time.time()
        while True:
            elapsed = int(time.time() - start_time)
            max_time = max(lyrics_data.keys()) if lyrics_data else 0
            if elapsed > max_time + 10:
                break
            if elapsed in lyrics_data:
                lyric_box.markdown(
                    f"<div style='text-align:center; font-size:28px; font-weight:bold; color:#1DB954; padding:20px;'>{lyrics_data[elapsed]}</div>", 
                    unsafe_allow_html=True
                )
            time.sleep(0.1)