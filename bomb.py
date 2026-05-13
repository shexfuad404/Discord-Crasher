from PIL import Image
import os

def create_heavy_image():
    # قەبارەیەکی یەکجار گەورە بۆ تاقیکردنەوەی بەرگەی ڕام
    # ئاگاداربە ئەمە ڕامی 16GB تووشی ناڕەحەتی دەکات
    width, height = 100000, 100000
    
    print(f"خەریکە وێنەیەک دروست دەکەم بە قەبارەی {width}x{height}...")
    
    try:
        # دروستکردنی وێنەیەکی ڕەش (قەبارەی کەم دەگرێت لە ناو میمۆری بەڵام پیکسڵی زۆرە)
        img = Image.new('RGB', (width, height), color='black')
        
        # پاشەکەوتکردن
        file_name = "test_crash.png"
        img.save(file_name)
        
        print(f"تەواو! وێنەکە بەناوی {file_name} دروست بوو.")
        print(f"قەبارەی فایلەکە لەسەر میمۆری کەمە، بەڵام لە ناو ڕامدا گەورە دەبێت.")
        
    except Exception as e:
        print(f"هەڵەیەک ڕوویدا: {e}")

if __name__ == "__main__":
    create_heavy_image()
