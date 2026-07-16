
function login() {
    const phone = document.getElementById("phone").value.trim();
    const password = document.getElementById("password").value.trim();
    const msg = document.getElementById("msg");

    const userPhone = "09123456789";
    const userPassword = "1234";

    if (phone === "" || password === "") {
        msg.textContent = "لطفاً تمام فیلدها را پر کنید.";
        return;
    }

    if (phone === userPhone && password === userPassword) {
        msg.style.color = "#a4ffb0";
        msg.textContent = "ورود موفق! در حال انتقال...";
        setTimeout(() => {
            window.location.href = "dashboard.html";
        }, 1000);
    } else {
        msg.style.color = "#ff9b9b";
        msg.textContent = "ابتدا ثبت‌نام کنید یا اطلاعات اشتباه است.";
    }
}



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
