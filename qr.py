import qrcode
import os # os 라이브러리 추가

def create_and_save_qr(url, save_path):
    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    
    # --- 파일 저장 전에 폴더를 확인하고 생성하는 로직 추가 ---
    # 1. 파일 경로에서 폴더 경로만 추출
    save_dir = os.path.dirname(save_path)
    
    # 2. 폴더가 존재하지 않으면 생성 (재귀적으로 상위 폴더까지 모두 생성)
    if save_dir and not os.path.exists(save_dir):
        os.makedirs(save_dir)
    # --------------------------------------------------------

    # Save the QR code image to the specified path
    img.save(save_path)

    return save_path

# Example usage
url = "https://www.notion.so/17bd44fe081580d69eabe8edc0040f35?source=copy_link#2bdd44fe081580e89ce8d1296c3cc067"
save_path = "C:/Users/haneul/Desktop/qr_code/qr_code.png" 

# 함수 호출
create_and_save_qr(url, save_path)