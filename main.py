import streamlit as st
import random
import string
import pyperclip


# password generate karne ka function
def generate_password(length, use_symbols=True, use_digits=True):

    chars = string.ascii_letters

    # agar symbols chahiye to add karo
    if use_symbols:
        chars += string.punctuation

    # agar numbers chahiye to add karo
    if use_digits:
        chars += string.digits

    password = ""

    # random characters choose karke password banao
    for _ in range(length):
        password += random.choice(chars)

    return password


def main():

    st.title("🔐 Password Generator")
    st.subheader("Built with Python & Streamlit")

    # password length input
    length = st.number_input(
        "Enter Password Length",
        min_value=4,
        max_value=50,
        value=8
    )

    # extra options
    use_symbols = st.checkbox("Include Symbols", value=True)
    use_digits = st.checkbox("Include Numbers", value=True)

    # button click hone par password generate hoga
    if st.button("Generate Password"):

        password = generate_password(
            length,
            use_symbols,
            use_digits
        )

        # password clipboard me copy hoga
        pyperclip.copy(password)

        st.success("Password Generated Successfully")
        st.code(password)

        st.info("Password copied to clipboard ✅")

if __name__ == "__main__":
    main()