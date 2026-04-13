signatures = {
    b'MZ': 'exe',                          # Windows executable

    b'\x89PNG\r\n\x1a\n': 'png',           # PNG (full signature)
    b'\xFF\xD8\xFF': 'jpg',                # JPEG
    b'GIF87a': 'gif',                      # GIF (old)
    b'GIF89a': 'gif',                      # GIF (new)

    b'%PDF': 'pdf',                        # PDF

    b'PK\x03\x04': 'zip',                  # ZIP / docx / xlsx / apk
    b'PK\x05\x06': 'zip',                  # empty zip
    b'PK\x07\x08': 'zip',                  # spanned zip

    b'Rar!\x1A\x07\x00': 'rar',            # RAR v1.5
    b'Rar!\x1A\x07\x01\x00': 'rar',        # RAR v5

    b'\x7FELF': 'elf',                     # Linux executable

    b'BM': 'bmp',                          # Bitmap image

    b'ID3': 'mp3',                         # MP3 with ID3
    b'\xFF\xFB': 'mp3',                    # MP3 without ID3

    b'\x00\x00\x00\x18ftyp': 'mp4',        # MP4
    b'\x00\x00\x00\x14ftyp': 'mp4',

    b'RIFF': 'avi/wav',                    # AVI or WAV (needs deeper check)

    b'OggS': 'ogg',                        # OGG audio

    b'\x25\x21PS': 'ps',                   # PostScript

    b'\xD0\xCF\x11\xE0': 'doc/xls/ppt',    # Old Microsoft Office

    b'\x1F\x8B': 'gz',                     # GZIP

    b'BZh': 'bz2',                         # BZIP2

    b'7z\xBC\xAF\x27\x1C': '7z',           # 7-Zip
}

path = input('Enter File Path: ')

def read_type(path):

    with open(f'{path}', 'rb') as file:
        chunk1 = file.read(32)

    for sig, file_type in signatures.items():
        if chunk1.startswith(sig):
            return file_type
        

print(read_type(path))