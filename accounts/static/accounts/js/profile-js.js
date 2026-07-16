
// بارگذاری داده‌ها از لوکال استوریج
document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("fullname").textContent = localStorage.getItem("fullname") || "ناشناس";
    document.getElementById("phone").textContent = localStorage.getItem("phone") || "-";
    document.getElementById("national").textContent = localStorage.getItem("national") || "-";
    document.getElementById("age").textContent = localStorage.getItem("age") || "-";
    document.getElementById("role").textContent = localStorage.getItem("role") || "-";
    document.getElementById("address").textContent = localStorage.getItem("address") || "-";
    document.getElementById("email").textContent = localStorage.getItem("email") || "ثبت نشده";

    let img = localStorage.getItem("profileImage");
    if (img) document.getElementById("avatar").src = img;
});

// رفتن به صفحه ویرایش
function goEdit() {
    window.location.href = "../../../templates/accounts/update.html";
}