import { pool } from "../server/config/db.js";

async function check() {
  try {
    const [rows] = await pool.query("SELECT * FROM dang_ky_tai_khoan ORDER BY id DESC LIMIT 15");
    console.log("LAST 15 REGISTER REQUESTS:");
    console.log(JSON.stringify(rows, null, 2));
  } catch (err) {
    console.error("Database query failed:", err.message);
  } finally {
    process.exit(0);
  }
}

check();
