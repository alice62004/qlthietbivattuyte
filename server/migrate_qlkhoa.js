import mysql from "mysql2/promise";
import dotenv from "dotenv";
dotenv.config();

async function runMigration() {
  const host = process.env.DB_HOST || "localhost";
  const user = process.env.DB_USER || "root";
  const password = process.env.DB_PASSWORD || "Mai12345";
  const database = process.env.DB_NAME || "medequip_db";
  const port = parseInt(process.env.DB_PORT || "3306");

  console.log(`Connecting to database ${database} on ${host}:${port}...`);
  const connection = await mysql.createConnection({ host, user, password, database, port });

  try {
    console.log("1. Modifying nguoi_dung.vai_tro ENUM to include 'QL_KHOA'...");
    await connection.query(
      `ALTER TABLE nguoi_dung MODIFY COLUMN vai_tro ENUM('ADMIN','NV_KHO','TRUONG_KHOA','QL_KHO','QL_KHOA') NOT NULL DEFAULT 'TRUONG_KHOA'`
    );
    console.log("Successfully updated nguoi_dung table schema!");

    console.log("2. Creating dang_ky_tai_khoan table (if not exists)...");
    await connection.query(`
      CREATE TABLE IF NOT EXISTS dang_ky_tai_khoan (
          id INT AUTO_INCREMENT PRIMARY KEY,
          ho_ten VARCHAR(100) NOT NULL,
          email VARCHAR(100) UNIQUE NOT NULL,
          matKhau_temp VARCHAR(255) NULL COMMENT 'Deprecated - use mat_khau',
          mat_khau VARCHAR(255) NOT NULL,
          so_dien_thoai VARCHAR(20),
          vai_tro_mong_muon ENUM('NV_KHO','TRUONG_KHOA','QL_KHO','QL_KHOA') NOT NULL DEFAULT 'TRUONG_KHOA',
          ma_khoa VARCHAR(20) NULL,
          trang_thai ENUM('CHO_DUYET', 'DA_DUYET', 'TU_CHOI') DEFAULT 'CHO_DUYET',
          ngay_dang_ky DATETIME DEFAULT CURRENT_TIMESTAMP,
          ngay_duyet DATETIME NULL,
          nguoi_duyet VARCHAR(20) NULL,
          ly_do_tu_choi TEXT NULL,
          FOREIGN KEY (ma_khoa) REFERENCES khoa(ma_khoa),
          FOREIGN KEY (nguoi_duyet) REFERENCES nguoi_dung(ma_nguoi_dung)
      )
    `);
    console.log("Successfully created dang_ky_tai_khoan table!");

    console.log("3. Inserting QL_KHOA mock user (qlkhoa@benhvien.vn) if not exists...");
    const [existing] = await connection.query("SELECT ma_nguoi_dung FROM nguoi_dung WHERE email = 'qlkhoa@benhvien.vn'");
    if (existing.length === 0) {
      // password is '123456' hashed via bcrypt: $2b$10$z04YEefPoGr2UnW5g.aS9uGaSqO0I.PelKqY0FH4nNVSs9M/W3VP.
      await connection.query(
        "INSERT INTO nguoi_dung (ma_nguoi_dung, ho_ten, email, mat_khau, vai_tro, ma_khoa, trang_thai) VALUES (?, ?, ?, ?, ?, ?, ?)",
        ['ND-007', 'Phạm Thị Quản Lý Khoa', 'qlkhoa@benhvien.vn', '$2b$10$z04YEefPoGr2UnW5g.aS9uGaSqO0I.PelKqY0FH4nNVSs9M/W3VP.', 'QL_KHOA', null, true]
      );
      console.log("Inserted mock user qlkhoa@benhvien.vn successfully!");
    } else {
      console.log("Mock user qlkhoa@benhvien.vn already exists.");
    }

    console.log("Database migration for QL_KHOA completed successfully!");
  } catch (err) {
    console.error("Migration failed:", err);
  } finally {
    await connection.end();
    process.exit(0);
  }
}

runMigration();
