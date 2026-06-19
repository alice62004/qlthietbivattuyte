import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { motion } from 'framer-motion';
import { Hospital, Lock, Mail, AlertCircle, Loader2, Eye, EyeOff, User, Phone, CheckCircle2 } from 'lucide-react';
import { registerApi, getPublicDepartmentsApi } from '@/services/authService';

export default function RegisterPage() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    hoTen: '',
    email: '',
    soDienThoai: '',
    matKhau: '',
    matKhauXacNhan: '',
    vaiTroMongMuon: 'TRUONG_KHOA',
    maKhoa: ''
  });

  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [loading, setLoading] = useState(false);
  const [showPassword, setShowPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);
  const [departments, setDepartments] = useState<{maKhoa: string, tenKhoa: string}[]>([]);

  useEffect(() => {
    getPublicDepartmentsApi()
      .then(data => {
        if (data.success && data.departments) {
          setDepartments(data.departments);
        }
      })
      .catch(err => console.error("Failed to fetch departments", err));
  }, []);

  const handleChange = (field: string, value: string) => {
    setFormData(prev => ({ ...prev, [field]: value }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setSuccess('');
    
    if (formData.matKhau !== formData.matKhauXacNhan) {
      setError('Mật khẩu và xác nhận mật khẩu không khớp.');
      return;
    }

    setLoading(true);
    try {
      const result = await registerApi({
        hoTen: formData.hoTen,
        email: formData.email,
        matKhau: formData.matKhau,
        soDienThoai: formData.soDienThoai,
        vaiTroMongMuon: formData.vaiTroMongMuon,
        maKhoa: formData.maKhoa
      });

      if (!result.success) {
        setError(result.message || 'Có lỗi xảy ra, vui lòng thử lại.');
      } else {
        setSuccess(result.message || 'Đăng ký thành công!');
        // Clear form
        setFormData({
          hoTen: '',
          email: '',
          soDienThoai: '',
          matKhau: '',
          matKhauXacNhan: '',
          vaiTroMongMuon: 'TRUONG_KHOA',
          maKhoa: ''
        });
      }
    } catch (err: any) {
      setError(err.message || 'Không thể kết nối đến máy chủ. Vui lòng thử lại sau.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-muted p-4">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
        className="w-full max-w-md"
      >
        <div className="text-center mb-6">
          <div className="inline-flex items-center justify-center w-12 h-12 rounded-2xl gradient-primary mb-4">
            <Hospital className="w-6 h-6 text-primary-foreground" />
          </div>
          <h1 className="text-2xl font-bold text-foreground">Đăng ký Tài khoản</h1>
          <p className="text-muted-foreground mt-1">Hệ thống Quản lý Kho Bệnh viện</p>
        </div>

        <Card className="shadow-card">
          <CardHeader className="pb-4">
            <CardTitle className="text-lg">Tạo yêu cầu cấp tài khoản</CardTitle>
            <CardDescription>Nhập thông tin của bạn để đăng ký tài khoản mới</CardDescription>
          </CardHeader>
          <CardContent>
            {success ? (
              <div className="flex flex-col items-center justify-center text-center p-4 space-y-4">
                <CheckCircle2 className="w-12 h-12 text-green-500" />
                <p className="text-green-600 font-medium">{success}</p>
                <Button onClick={() => navigate('/login')} className="w-full mt-4" variant="outline">
                  Quay lại Đăng nhập
                </Button>
              </div>
            ) : (
              <form onSubmit={handleSubmit} className="space-y-4">
                {error && (
                  <div className="flex items-center gap-2 p-3 rounded-lg bg-destructive/10 text-destructive text-sm">
                    <AlertCircle className="w-4 h-4 flex-shrink-0" />
                    <div>
                      <p>{error}</p>
                    </div>
                  </div>
                )}
                
                <div className="space-y-2">
                  <Label htmlFor="hoTen">Họ và tên *</Label>
                  <div className="relative">
                    <User className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
                    <Input
                      id="hoTen"
                      placeholder="Nguyễn Văn A"
                      value={formData.hoTen}
                      onChange={e => handleChange('hoTen', e.target.value)}
                      className="pl-10"
                      required
                      disabled={loading}
                    />
                  </div>
                </div>

                <div className="space-y-2">
                  <Label htmlFor="email">Email *</Label>
                  <div className="relative">
                    <Mail className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
                    <Input
                      id="email"
                      type="email"
                      placeholder="email@benhvien.vn"
                      value={formData.email}
                      onChange={e => handleChange('email', e.target.value)}
                      className="pl-10"
                      required
                      disabled={loading}
                    />
                  </div>
                </div>

                <div className="space-y-2">
                  <Label htmlFor="soDienThoai">Số điện thoại</Label>
                  <div className="relative">
                    <Phone className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
                    <Input
                      id="soDienThoai"
                      placeholder="0912345678"
                      value={formData.soDienThoai}
                      onChange={e => handleChange('soDienThoai', e.target.value)}
                      className="pl-10"
                      disabled={loading}
                    />
                  </div>
                </div>

                <div className="space-y-2">
                  <Label htmlFor="vaiTroMongMuon">Vai trò mong muốn *</Label>
                  <Select 
                    value={formData.vaiTroMongMuon} 
                    onValueChange={v => handleChange('vaiTroMongMuon', v)}
                    disabled={loading}
                  >
                    <SelectTrigger>
                      <SelectValue placeholder="Chọn vai trò" />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="TRUONG_KHOA">Trưởng Khoa</SelectItem>
                      <SelectItem value="NV_KHO">Nhân viên Kho</SelectItem>
                      <SelectItem value="QL_KHO">Quản lý Kho</SelectItem>
                      <SelectItem value="QL_KHOA">Quản lý Khoa</SelectItem>
                    </SelectContent>
                  </Select>
                </div>

                {formData.vaiTroMongMuon === 'TRUONG_KHOA' && (
                  <div className="space-y-2">
                    <Label htmlFor="maKhoa">Khoa phụ trách (Tùy chọn)</Label>
                    <Select 
                      value={formData.maKhoa} 
                      onValueChange={v => handleChange('maKhoa', v)}
                      disabled={loading}
                    >
                      <SelectTrigger>
                        <SelectValue placeholder="Chọn khoa" />
                      </SelectTrigger>
                      <SelectContent>
                        {departments.map(d => (
                          <SelectItem key={d.maKhoa} value={d.maKhoa}>{d.tenKhoa}</SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                  </div>
                )}

                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-2">
                    <Label htmlFor="password">Mật khẩu *</Label>
                    <div className="relative">
                      <Lock className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
                      <Input
                        id="password"
                        type={showPassword ? "text" : "password"}
                        placeholder="••••••••"
                        value={formData.matKhau}
                        onChange={e => handleChange('matKhau', e.target.value)}
                        className="pl-10 pr-10"
                        required
                        disabled={loading}
                      />
                      <button
                        type="button"
                        onClick={() => setShowPassword(!showPassword)}
                        className="absolute right-3 top-1/2 -translate-y-1/2 text-muted-foreground hover:text-foreground"
                      >
                        {showPassword ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                      </button>
                    </div>
                  </div>
                  
                  <div className="space-y-2">
                    <Label htmlFor="confirmPassword">Xác nhận MK *</Label>
                    <div className="relative">
                      <Lock className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
                      <Input
                        id="confirmPassword"
                        type={showConfirmPassword ? "text" : "password"}
                        placeholder="••••••••"
                        value={formData.matKhauXacNhan}
                        onChange={e => handleChange('matKhauXacNhan', e.target.value)}
                        className="pl-10 pr-10"
                        required
                        disabled={loading}
                      />
                      <button
                        type="button"
                        onClick={() => setShowConfirmPassword(!showConfirmPassword)}
                        className="absolute right-3 top-1/2 -translate-y-1/2 text-muted-foreground hover:text-foreground"
                      >
                        {showConfirmPassword ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                      </button>
                    </div>
                  </div>
                </div>

                <div className="pt-2">
                  <Button type="submit" className="w-full gradient-primary text-primary-foreground" disabled={loading}>
                    {loading ? (
                      <>
                        <Loader2 className="w-4 h-4 mr-2 animate-spin" />
                        Đang xử lý...
                      </>
                    ) : (
                      'Đăng ký'
                    )}
                  </Button>
                </div>

                <div className="text-center mt-4">
                  <p className="text-sm text-muted-foreground">
                    Đã có tài khoản?{' '}
                    <button 
                      type="button" 
                      onClick={() => navigate('/login')}
                      className="text-primary hover:underline font-medium"
                      disabled={loading}
                    >
                      Đăng nhập ngay
                    </button>
                  </p>
                </div>
              </form>
            )}
          </CardContent>
        </Card>
      </motion.div>
    </div>
  );
}
