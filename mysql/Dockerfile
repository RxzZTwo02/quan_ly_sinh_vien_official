# Image mysql:8.4 gốc kèm 2 công cụ phụ chứa toàn bộ lỗ hổng Critical/High
# (bản thân MySQL Server không có lỗ hổng nào):
#  - mysql-shell (mysqlsh): mang theo Python riêng với certifi, urllib3,
#    cryptography, pyOpenSSL cũ. Dự án không dùng mysqlsh (entrypoint cũng không).
#  - gosu: viết bằng Go 1.24.6 cũ, chỉ dùng để chuyển từ root sang user mysql.
#    Chạy thẳng bằng user mysql thì entrypoint không gọi gosu nữa.

# Bước 1: gỡ hai công cụ trên.
FROM mysql:8.4 AS cleaned
RUN microdnf remove -y mysql-shell \
    && microdnf clean all \
    && rm -f /usr/local/bin/gosu

# Bước 2: chép hệ thống file đã dọn sang image trống. Nếu chỉ xoá ở bước 1,
# file cũ vẫn nằm trong layer của image gốc và trình quét vẫn tìm thấy.
# Vì image trống không kế thừa cấu hình, phải khai báo lại như mysql:8.4.
FROM scratch
COPY --from=cleaned / /

ENV PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin \
    MYSQL_MAJOR=8.4 \
    MYSQL_VERSION=8.4.13.1-1.el9

VOLUME /var/lib/mysql
EXPOSE 3306 33060
USER mysql
ENTRYPOINT ["docker-entrypoint.sh"]
CMD ["mysqld"]
