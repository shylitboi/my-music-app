import streamlit as st
import time
import os

# ---------------------------------------------------------
# 1. 페이지 세팅 및 제목
# ---------------------------------------------------------
st.set_page_config(page_title="Music Player", page_icon="🎵")

st.markdown("### Made by 강다훈 the monster 🧟‍♂️")
st.title("🎵 나의 뮤직 플레이어")
st.markdown("---")

# ---------------------------------------------------------
# 2. 파일 위치 추적
# ---------------------------------------------------------
current_dir = os.path.dirname(os.path.abspath(__file__))

audio_path = os.path.join(current_dir, "mysong.mp3")
lyrics_path = os.path.join(current_dir, "lyrics.txt")

# ---------------------------------------------------------
# 3. 음악 및 가사 로드
# ---------------------------------------------------------
if os.path.exists(audio_path):
    with open(audio_path, "rb") as f:
        audio_bytes = f.read()
    st.audio(audio_bytes, format="audio/mp3")
else:
    st.error("🚨 음악 파일(mysong.mp3)이 없습니다.")

def load_lyrics():
    data = {}
    if os.path.exists(lyrics_path):
        try:
            with open(lyrics_path, "r", encoding="utf-8") as f:
                for line in f:
                    if not line.strip(): 
                        continue
                    parts = line.strip().split(" ", 1)
                    
                    if len(parts) >= 1:
                        # 여기가 핵심 수정 사항! int() 대신 float() 사용
                        # 소수점 시간(예: 1.31)을 숫자로 인식하게 함
                        try:
                            time_sec = float(parts[0])
                            text = parts[1] if len(parts) == 2 else ""
                            data[time_sec] = text
                        except ValueError:
                            continue # 숫자가 아닌 줄은 무시
            
            st.success(f"✅ 가사 로드 완료! (총 {len(data)}줄)")
            return data
        except Exception as e:
            st.error(f"가사 읽기 에러: {e}")
            return None
    else:
        st.error(f"❌ 파일을 찾을 수 없습니다: {lyrics_path}")
        return None

lyrics_data = load_lyrics()
lyric_box = st.empty()

# ---------------------------------------------------------
# 4. 싱크 시작 버튼
# ---------------------------------------------------------
if st.button("▶️ 가사 싱크 시작"):
    if not lyrics_data:
        st.warning("⚠️ 가사를 불러오지 못했습니다.")
    else:
        # 시간 순서대로 정렬 (소수점이라 순서가 중요함)
        sorted_times = sorted(lyrics_data.keys())
        
        start_time = time.time()
        
        while True:
            # 현재 흐른 시간 (소수점까지 정밀하게 계산)
            elapsed = time.time() - start_time
            
            # 노래 끝났는지 체크
            if elapsed > sorted_times[-1] + 5:
                st.success("노래 끝!")
                break
            
            # 현재 시간에 맞는 가사 찾기
            # (현재 흐른 시간보다 작으면서 가장 가까운 시간의 가사를 찾음)
            current_text = ""
            for t in sorted_times:
                if t <= elapsed:
                    current_text = lyrics_data[t]
                else:
                    break # 미래의 가사는 아직 안 보여줌
            
            # 가사 디자인 업데이트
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
                    transition: all 0.3s ease;
                ">
                {current_text}
                </div>
                """, 
                unsafe_allow_html=True
            )
            
            time.sleep(0.1)