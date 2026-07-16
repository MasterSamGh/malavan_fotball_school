// Load data
const user = JSON.parse(localStorage.getItem("userData"));
if (user) {
    document.getElementById("fullname").value = user.fullname || "";
    document.getElementById("phone").value = user.phone || "";
    document.getElementById("national").value = user.national || "";
    document.getElementById("age").value = user.age || "";
    document.getElementById("position").value = user.position || "";
    document.getElementById("address").value = user.address || "";
    document.getElementById("email").value = user.email || "";
}

// Save updated data
document.getElementById("editForm").addEventListener("submit", function (e) {
    e.preventDefault();

    const updated = {
        fullname: fullname.value,
        phone: phone.value,
        national: national.value,
        age: age.value,
        position: position.value,
        address: address.value,
        email: email.value
    };

    localStorage.setItem("userData", JSON.stringify(updated));
    alert("اطلاعات با موفقیت ذخیره شد");
    window.location.href = "index.html";
});
