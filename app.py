from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = 'super_secret_key'  # Để flash messages

# Trang chủ (redirect đến login)
@app.route('/')
def home():
    return redirect(url_for('login'))

# Form Đăng ký / Đăng nhập (tab switch)
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Validation đơn giản (thay bằng backend thực tế)
        email = request.form.get('email')
        password = request.form.get('password')
        if not email or not password:
            flash('Vui lòng nhập đầy đủ thông tin.', 'error')
        elif '@' not in email:
            flash('Email không hợp lệ.', 'error')
        else:
            flash('Đăng nhập thành công!', 'success')
            return redirect(url_for('profile'))
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        phone = request.form.get('phone')
        
        # Quy tắc validation từ data
        if not all([username, email, password, confirm_password, phone]):
            flash('Vui lòng nhập đầy đủ thông tin.', 'error')
        elif password != confirm_password:
            flash('Mật khẩu không khớp.', 'error')
        elif len(password) < 8:
            flash('Mật khẩu phải tối thiểu 8 ký tự.', 'error')
        elif not phone.startswith('0') or len(phone) != 10:
            flash('Số điện thoại Việt Nam không hợp lệ.', 'error')
        elif '@' not in email:
            flash('Email không hợp lệ.', 'error')
        else:
            flash('Đăng ký thành công!', 'success')
            return redirect(url_for('login'))
    return render_template('register.html')

# Form Đặt hàng (Checkout) - Multi-step
@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        name = request.form.get('name')
        phone = request.form.get('phone')
        address = request.form.get('address')
        email = request.form.get('email')
        voucher = request.form.get('voucher')
        
        # Quy tắc: Bắt buộc
        if not all([name, phone, address]):
            flash('Vui lòng nhập họ tên, SĐT, địa chỉ.', 'error')
        else:
            # Tính phí vận chuyển giả định
            shipping = 30000 if 'Hà Nội' in address else 50000
            flash(f'Đặt hàng thành công! Phí vận chuyển: {shipping} VND.', 'success')
    return render_template('checkout.html')

# Form Cập nhật Hồ sơ (Tabbed)
@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if request.method == 'POST':
        name = request.form.get('name')
        gender = request.form.get('gender')
        dob = request.form.get('dob')
        old_password = request.form.get('old_password')
        new_password = request.form.get('new_password')
        
        # Bảo mật: Yêu cầu mật khẩu cũ nếu đổi
        if new_password and not old_password:
            flash('Vui lòng nhập mật khẩu cũ để đổi.', 'error')
        else:
            flash('Cập nhật hồ sơ thành công!', 'success')
    return render_template('profile.html')

# Admin: Thêm sản phẩm
@app.route('/admin/product', methods=['GET', 'POST'])
def admin_product():
    if request.method == 'POST':
        name = request.form.get('name')
        sku = request.form.get('sku')
        price = request.form.get('price')
        
        try:
            price = float(price)
            if price <= 0:
                flash('Giá bán phải > 0.', 'error')
            # Check SKU unique (giả định)
            else:
                flash('Thêm sản phẩm thành công!', 'success')
        except ValueError:
            flash('Giá bán phải là số.', 'error')
    return render_template('admin_product.html')

# Các form admin khác tương tự... (bạn có thể mở rộng)

# Báo cáo mẫu (sử dụng bảng đơn giản)
@app.route('/reports/revenue')
def reports_revenue():
    # Data giả định
    data = [
        {'order_id': '001', 'date': '2023-10-01', 'total': 1000000},
        {'order_id': '002', 'date': '2023-10-02', 'total': 2000000},
    ]
    return render_template('reports_revenue.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)