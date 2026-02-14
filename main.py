import os

rus_letters = "КАМОНВЕРХСТорухаес"
eng_letters = "KAMOHBEPXCTopyxaec"


def encode_text(source_txt_name, container_txt_name, output_txt_name):
    source_txt = open(source_txt_name, 'r')
    container_txt = open(container_txt_name, 'r')
    output_txt = open(output_txt_name, 'w')

    letter_to_encode = 0
    encoded_bits = 8

    while True:
        symbol_from_text = container_txt.read(1)
        if not symbol_from_text:
            break

        if symbol_from_text in eng_letters:
            if encoded_bits == 8:
                letter_to_encode = source_txt.read(1)
                if not letter_to_encode:
                    output_txt.write(symbol_from_text)

                    source_txt.close()
                    container_txt.close()
                    output_txt.close()

                    return True

                letter_to_encode = ord(letter_to_encode)
                encoded_bits = 0

            bit_from_letter = (letter_to_encode & 0b10000000) >> 7

            if bit_from_letter:
                symbol_from_text = rus_letters[eng_letters.index(symbol_from_text)]

            letter_to_encode <<= 1
            letter_to_encode %= 256
            encoded_bits += 1

        output_txt.write(symbol_from_text)

    output_txt.write(source_txt.read())

    source_txt.close()
    container_txt.close()
    output_txt.close()

    return True


def decode_text(encoded_txt_name, decoded_txt_name, symbols_to_read):
    encoded_txt = open(encoded_txt_name, 'r')
    decoded_txt = open(decoded_txt_name, 'w', encoding='utf-8')

    read = 0
    bits_read = 0
    byte = 0

    while read < symbols_to_read:
        symbol = encoded_txt.read(1)
        if not symbol:
            encoded_txt.close()
            decoded_txt.close()

            return True

        if symbol in eng_letters:
            byte <<= 1
            bits_read += 1
        elif symbol in rus_letters:
            byte <<= 1
            byte |= 1
            bits_read += 1

        if bits_read == 8:
            decoded_txt.write(chr(byte))
            read += 1
            bits_read = byte = 0

            if chr(byte) == '\n' and len(os.linesep) == 2:
                read += 1

    encoded_txt.close()
    decoded_txt.close()

    return True

menu = int(input('1.Зашифровать\n'
                 '2.Изменить исходный текст\n'
                 '3.Расшифровать\n'
                 'Что хотите сделать:'))

if menu == 1:
    wrd = input('Какое слово хотите зашифровать: ')
    with open('to_encode.txt', 'w') as f:
        word = f.write(wrd)
elif menu == 2:
    wrd = input('Введите новый исходный текст: ')
    with open('letters_source.txt', 'w') as f:
        word = f.write(wrd)
elif menu == 3:
    text_file = "to_encode.txt"
    encode_text(text_file, "letters_source.txt", "encoded.txt")

    to_read = os.stat(text_file).st_size
    decode_text("encoded.txt", "decoded.txt", to_read)