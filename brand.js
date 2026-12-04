// ตั้งค่าลูกค้า: เพิ่มลูกค้าใหม่ = เพิ่ม 1 รายการ แล้วเปลี่ยน ACTIVE
// pattern: ลายพื้นหลังขยับ hex | dots | waves | rings
// ink, line, logo, favicon ใส่หรือไม่ก็ได้
// primary ใส่สีเดียว ระบบคำนวณสีอ่อน สีเข้ม และสีตัวอักษรบนปุ่มให้อ่านออกเอง
window.ACTIVE = 'scg';
window.BRANDS = {
  scg:  { name: 'SCG', program: 'SCG Capability Development 2027', primary: '#DA291C', ink: '#252A36', line: '#D0D0CE', pattern: 'hex', logo: 'brand/scg/logo.svg', favicon: 'brand/scg/favicon.ico' }, // สี โลโก้ favicon จาก scg.com
  // ตัวอย่างสำหรับลองสี ไม่ใช่ลูกค้าจริง
  blue: { name: 'ตัวอย่างน้ำเงิน', program: 'Capability Development 2027', primary: '#1557D6', pattern: 'waves', logo: '' },
  green:{ name: 'ตัวอย่างเขียว', program: 'Capability Development 2027', primary: '#0B7A4B', pattern: 'dots', logo: '' },
  gold: { name: 'ตัวอย่างเหลือง', program: 'Capability Development 2027', primary: '#FFC400', pattern: 'rings', logo: '' }
};
window.SHOW_PICKER = true; // แถบลองสีในเมนู ปิดก่อนส่งลูกค้า
