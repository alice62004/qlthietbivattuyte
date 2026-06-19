import { pool } from "./config/db.js";

async function cleanup() {
  try {
    // Ẩn tất cả các phiếu đã trả xong (DA_TRA) bằng cách thêm tag xóa
    const [result] = await pool.query(`
      UPDATE phieu_tra_thiet_bi 
      SET ghi_chu = CONCAT(COALESCE(ghi_chu, ''), ' [DELETED_BY_NVKHO]') 
      WHERE trang_thai = 'DA_TRA' 
      AND (ghi_chu IS NULL OR ghi_chu NOT LIKE '%[DELETED_BY_NVKHO]%')
    `);
    
    console.log(`Đã ẩn ${result.affectedRows} phiếu trả đã hoàn thành.`);
    process.exit(0);
  } catch (err) {
    console.error(err);
    process.exit(1);
  }
}

cleanup();
