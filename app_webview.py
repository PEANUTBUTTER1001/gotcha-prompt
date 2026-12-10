import os
import sys
from pathlib import Path
import webview

def set_clipboard(text):
    """
    Windows Native Clipboard integration using Python.NET (System.Windows.Forms.Clipboard).
    Guarantees reliable 100% clipboard write without browser permission blocks.
    """
    try:
        import clr
        clr.AddReference("System.Windows.Forms")
        from System.Windows.Forms import Clipboard
        Clipboard.SetText(text)
        return True
    except Exception as e:
        print("Clipboard error:", e)
        return False

class JSApi:
    def copy_text(self, text):
        return set_clipboard(text)

def get_ui_path():
    """
    ui.html 파일 경로를 찾습니다.
    HTML 문자열이 아닌 파일 주소로 열어야 브라우저 저장소(localStorage)를 쓸 수 있습니다.
    """
    base_dir = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    
    candidates = [
        os.path.join(base_dir, "ui.html"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "ui.html"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pixel_prompt_maker_prototype.html"),
    ]
    
    for path in candidates:
        if os.path.exists(path):
            return os.path.abspath(path)
            
    return None

def get_storage_path():
    """
    테마·마지막 스튜디오 저장값을 실행 사이에 유지할 고정 저장 폴더입니다.
    """
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    return os.path.join(base, "GotchaPrompt", "webview")

def main():
    base_dir = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    
    icon_candidates = [
        os.path.join(base_dir, "app_icon.ico"),
        os.path.join(base_dir, "assets", "app_icon.ico"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "app_icon.ico"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "app_icon.ico"),
    ]
    icon_path = next((p for p in icon_candidates if os.path.exists(p)), None)

    ui_path = get_ui_path()
    api = JSApi()

    window = webview.create_window(
        title="👾 GotchaPrompt - AI 프롬프트 스튜디오 (픽셀 6단계 & 아이콘 7단계 & 사이키델릭 6단계)",
        url=Path(ui_path).as_uri() if ui_path else None,
        html=None if ui_path else "<h1>GotchaPrompt UI Not Found</h1>",
        js_api=api,
        width=1180,
        height=780,
        min_size=(960, 640),
        background_color="#09090b",
        text_select=True,
    )

    webview.start(
        debug=False,
        icon=icon_path if icon_path else None,
        private_mode=False,
        storage_path=get_storage_path(),
    )

if __name__ == "__main__":
    main()
