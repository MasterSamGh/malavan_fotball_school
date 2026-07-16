// ===== signup basic validation + success toast =====
document.addEventListener('DOMContentLoaded', function () {
  // فرم ثبت
  const signupForm = document.getElementById('signupForm');
  const submitBtn = document.getElementById('submitSignup');
  const clearBtn = document.getElementById('clearSignup');

  function showFieldError(name, msg) {
    const el = document.querySelector('.error[data-for="' + name + '"]');
    if (el) el.textContent = msg || '';
  }

  signupForm.addEventListener('submit', function (e) {
    e.preventDefault();
    // پاک کردن ارورها
    ['fullname', 'phone', 'courseSelect', 'agree'].forEach(n => showFieldError(n, ''));

    // اعتبارسنجی ساده
    const fullname = signupForm.fullname.value.trim();
    const phone = signupForm.phone.value.trim();
    const course = signupForm.course.value;
    const agree = signupForm.agree.checked;

    let valid = true;
    if (!fullname) { showFieldError('fullname', 'لطفاً نام کامل را وارد کنید'); valid = false; }
    if (!phone || phone.length < 6) { showFieldError('phone', 'شماره تماس معتبر وارد کنید'); valid = false; }
    if (!course) { showFieldError('courseSelect', 'لطفاً یک دوره انتخاب کنید'); valid = false; }
    if (!agree) { showFieldError('agree', 'قبل از ارسال موافقت کنید'); valid = false; }

    if (!valid) return;

    // شبیه‌سازی ارسال — نمایش پیام موفقیت
    submitBtn.textContent = 'در حال ارسال...';
    submitBtn.disabled = true;

    setTimeout(() => {
      submitBtn.textContent = 'ارسال و ثبت';
      submitBtn.disabled = false;
      // پیام موفق
      const success = document.createElement('div');
      success.className = 'signup-success';
      success.style.cssText = 'position:fixed;left:50%;top:18px;transform:translateX(-50%);background:linear-gradient(90deg,var(--navy),var(--sky));color:#fff;padding:10px 16px;border-radius:10px;z-index:1500;box-shadow:0 8px 30px rgba(3,19,68,0.12)';
      success.textContent = 'ثبت نام با موفقیت ارسال شد — سپاس! تیم ما به زودی تماس می‌گیرد.';
      document.body.appendChild(success);
      setTimeout(() => success.remove(), 3500);

      // پاک کردن فرم
      signupForm.reset();
    }, 900);
  });

  clearBtn.addEventListener('click', function () {
    signupForm.reset();
    ['fullname', 'phone', 'courseSelect', 'agree'].forEach(n => showFieldError(n, ''));
  });

  // ===== simple cart logic =====
  const cart = {};
  const cartCountEl = document.getElementById('cartCount');
  const cartDrawer = document.getElementById('cartDrawer');
  const cartItemsEl = document.getElementById('cartItems');
  const cartTotalEl = document.getElementById('cartTotal');
  const cartToggle = document.getElementById('cartToggle');
  const closeCart = document.getElementById('closeCart');
  const checkoutBtn = document.getElementById('checkoutBtn');
  const clearCartBtn = document.getElementById('clearCartBtn');

  function formatNumber(x) {
    return x.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  }

  function updateCartUI() {
    // update count
    const qty = Object.values(cart).reduce((s, i) => s + (i.qty || 0), 0);
    cartCountEl.textContent = qty;
    if (qty === 0) cartCountEl.style.display = 'inline-block';
    // list items
    cartItemsEl.innerHTML = '';
    let total = 0;
    Object.keys(cart).forEach(id => {
      const it = cart[id];
      total += it.qty * it.price;
      const itemEl = document.createElement('div');
      itemEl.className = 'cart-item';
      itemEl.innerHTML = `<div class="ci-left"><img src="${it.img}" alt="${it.title}"><div><div style="font-weight:700">${it.title}</div><div style="color:var(--muted);font-size:13px">${formatNumber(it.price)} تومان × ${it.qty}</div></div></div>
        <div><button class="btn btn-outline remove-item" data-id="${id}">حذف</button></div>`;
      cartItemsEl.appendChild(itemEl);
    });
    cartTotalEl.textContent = formatNumber(total);
  }

  // add-to-cart buttons
  document.querySelectorAll('.add-to-cart').forEach(btn => {
    btn.addEventListener('click', function () {
      const card = this.closest('.product-card');
      const id = card.dataset.id;
      const price = parseInt(card.dataset.price, 10) || 0;
      const title = card.querySelector('.product-title').textContent.trim();
      const imgEl = card.querySelector('.product-media img');
      const img = imgEl ? imgEl.src : '';
      const qtySelect = card.querySelector('.product-qty');
      const qty = parseInt(qtySelect.value, 10) || 1;

      if (!cart[id]) {
        cart[id] = { id, price, qty, title, img };
      } else {
        cart[id].qty += qty;
      }
      updateCartUI();
      // show drawer
      cartDrawer.setAttribute('aria-hidden', 'false');

      // small toast
      const t = document.createElement('div');
      t.style.cssText = 'position:fixed;right:18px;bottom:180px;background:var(--navy);color:#fff;padding:8px 12px;border-radius:8px;z-index:1500';
      t.textContent = `${title} به سبد اضافه شد (${qty})`;
      document.body.appendChild(t);
      setTimeout(() => t.remove(), 2200);
    });
  });

  // toggle drawer
  cartToggle.addEventListener('click', function () {
    const hidden = cartDrawer.getAttribute('aria-hidden') === 'true';
    cartDrawer.setAttribute('aria-hidden', hidden ? 'false' : 'true');
  });
  closeCart.addEventListener('click', () => cartDrawer.setAttribute('aria-hidden', 'true'));

  // remove item (event delegation)
  cartItemsEl.addEventListener('click', function (e) {
    if (e.target.matches('.remove-item')) {
      const id = e.target.dataset.id;
      delete cart[id];
      updateCartUI();
    }
  });

  clearCartBtn.addEventListener('click', function () {
    Object.keys(cart).forEach(k => delete cart[k]);
    updateCartUI();
  });

  checkoutBtn.addEventListener('click', function () {
    if (Object.keys(cart).length === 0) {
      alert('سبد خرید خالی است.');
      return;
    }
    // نمونه: فقط نمایش خلاصه
    const total = cartTotalEl.textContent;
    alert('به صفحه پرداخت هدایت نشده‌اید (نمونه).\nجمع نهایی: ' + total + ' تومان');
  });

  // init
  updateCartUI();
});


// ---------- accordion rules ----------
document.addEventListener('DOMContentLoaded', function () {
  // accordion برای قوانین
  document.querySelectorAll('.rule-toggle').forEach(function (btn) {
    btn.addEventListener('click', function () {
      const expanded = this.getAttribute('aria-expanded') === 'true';
      // بستن همه (optional) — اگر می‌خوای چند تا همزمان باز بمونن، این بخش رو حذف کن
      document.querySelectorAll('.rule-toggle').forEach(function (b) {
        b.setAttribute('aria-expanded', 'false');
        const body = b.nextElementSibling;
        if (body) body.hidden = true;
      });

      // باز/بسته کردن آیتم کلیک‌شده
      if (!expanded) {
        this.setAttribute('aria-expanded', 'true');
        const body = this.nextElementSibling;
        if (body) body.hidden = false;
      } else {
        this.setAttribute('aria-expanded', 'false');
        const body = this.nextElementSibling;
        if (body) body.hidden = true;
      }
    });
  });

  // اگر لازم شد: fallback وقتی جاوا غیرفعال است (قابل حذف)
  document.querySelectorAll('.rule-body').forEach(function (b) {
    // hidden by default؛ اگر می‌خوای همه باز باشند، این خط رو بردار
    b.hidden = true;
  });
});
