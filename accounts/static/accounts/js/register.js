
const passInput = document.getElementById("passInput");
const togglePass = document.getElementById("togglePass");

togglePass.onclick = () => {
    if (passInput.type === "password") {
        passInput.type = "text";
        togglePass.textContent = "🙈"; // حالت نمایش
    } else {
        passInput.type = "password";
        togglePass.textContent = "🙉"; // حالت پنهان
    }
};


function showSuccess() {
    alert("✔️ ثبت‌نام شما با موفقیت انجام شد");
  }