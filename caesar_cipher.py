#!/usr/bin/env python3

def caesar_decrypt(ciphertext, shift=None):
    """
    シーザー暗号を解読する関数
    
    引数:
        ciphertext (str): 解読する暗号文
        shift (int, optional): シフト量（指定しない場合は全シフトを試す）
    
    戻り値:
        list: (シフト量, 解読結果) のタプルのリスト
    """
    results = []
    
    # シフト量が指定されていない場合は全シフト（0-25）を試す
    shifts = [shift] if shift is not None else range(26)
    
    for s in shifts:
        plaintext = ""
        for char in ciphertext:
            if char.isalpha():
                # アルファベットの場合のみシフトを適用
                ascii_offset = ord('A') if char.isupper() else ord('a')
                # シフト後の文字を計算（26で割った余りを使用）
                decrypted_char = chr((ord(char) - ascii_offset - s) % 26 + ascii_offset)
                plaintext += decrypted_char
            else:
                # 非アルファベット文字はそのまま
                plaintext += char
        
        results.append((s, plaintext))
    
    return results

def main():
    print("シーザー暗号解読ツール")
    print("=" * 30)
    
    # ユーザーから暗号文を入力
    ciphertext = input("解読する暗号文を入力してください: ")
    
    # シフト量の入力（オプション）
    shift_input = input("シフト量を入力してください（空白の場合は全シフトを試します）: ")
    
    if shift_input.strip():
        try:
            shift = int(shift_input)
            results = caesar_decrypt(ciphertext, shift)
        except ValueError:
            print("シフト量は整数で入力してください。全シフトを試します。")
            results = caesar_decrypt(ciphertext)
    else:
        results = caesar_decrypt(ciphertext)
    
    # 結果の表示
    print("\n解読結果:")
    print("-" * 30)
    for shift, plaintext in results:
        print(f"シフト量 {shift}: {plaintext}")

if __name__ == "__main__":
    main()
