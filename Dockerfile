FROM python:3.12-slim

# جلوگیری از نوشتن فایلهای .pyc و نمایش سریع لاگ‌ها
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# مسیر کاری داخل کانتینر
WORKDIR /app

# اول فایل نیازمندی‌ها کپی می‌شود تا از کش داکر استفاده شود
COPY requirements.txt /app/

# نصب پکیج‌ها بدون کش موقت برای کم‌حجم ماندن ایمیج
RUN pip install --no-cache-dir -r requirements.txt

# کپی کردن تمام کدهای پروژه به داخل کانتینر
COPY . /app/

# باز کردن پورت ۸۰۰۰
EXPOSE 8000

# دستور اجرای سرور FastAPI
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
